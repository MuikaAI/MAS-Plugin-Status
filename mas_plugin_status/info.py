import asyncio
import os
import platform
import time
from datetime import datetime, timedelta
from typing import Optional

import cpuinfo
import psutil
from muika.core.loop import Muika
from muika.database.crud import Usage, UsageORM
from muika.utils.utils import get_version
from sqlalchemy.ext.asyncio import AsyncSession

from .config import plugin_config

START_TIME = time.time()


def get_run_time() -> str:
    """
    获取 Muicebot 运行时间
    """
    now = time.time()
    return str(timedelta(seconds=int(now - START_TIME)))


def get_system_info() -> str:
    """
    获取系统版本信息，如: `Windows 11` `Ubuntu 24.04.1 LTS`
    """
    system = platform.system()

    if system == "Windows":
        release = platform.release()
        version = platform.version().split(".")[-1]
        # Windows 11
        if int(version) > 22000:
            release = "11"
        return f"Windows {release}"

    elif system == "Linux":
        try:
            # 读取标准的 os-release 文件
            with open("/etc/os-release", "r") as f:
                lines = f.readlines()
            info = {}
            for line in lines:
                if "=" in line:
                    k, v = line.strip().split("=", 1)
                    info[k] = v.strip('"')
            name = info.get("PRETTY_NAME") or (
                info.get("NAME", "Linux") + " " + info.get("VERSION", "")
            )
            return name
        except Exception:
            return "Linux"

    elif system == "Darwin":
        mac_ver = platform.mac_ver()[0]
        return f"macOS {mac_ver}"

    else:
        return system


def get_cpu_info() -> str:
    """
    获得 CPU 品牌，如 `AMD Ryzen 9 7940HX with Radeon Graphics`
    """
    info = cpuinfo.get_cpu_info()
    return info.get("brand_raw", "Unknown CPU")


def get_cpu_percent() -> str:
    """
    获得 CPU 使用百分比信息
    """
    cpu_usage = psutil.cpu_percent() / 100
    return f"{cpu_usage:.0%}"


def get_memory_info() -> str:
    mem = psutil.virtual_memory()
    used = mem.total - mem.available
    used_gb = used / (1024**3)
    total_gb = mem.total / (1024**3)
    return f"{used_gb:.1f}/{total_gb:.1f} GB"


def get_memory_percent() -> str:
    mem = psutil.virtual_memory()
    mem_used = mem.total - mem.available
    mem_percent = mem_used / mem.total
    return f"{mem_percent:.0%}"


def get_disk_usage():
    target_disk = os.path.abspath(os.getcwd())
    usage = psutil.disk_usage(target_disk)
    used = usage.used / (1024**3)
    total = usage.total / (1024**3)
    return f"{used:.1f}/{total:.0f} GB"


def _calc_usage(usages: list[Usage], model_name: Optional[str] = None) -> Usage:
    total_usage = Usage()

    total_usage.input_tokens = 0
    total_usage.cached_tokens = 0
    total_usage.output_tokens = 0

    for u in usages:
        if not model_name or (model_name and u.model == model_name):
            total_usage.input_tokens += u.input_tokens
            total_usage.cached_tokens += u.cached_tokens
            total_usage.output_tokens += u.output_tokens

    return total_usage


async def get_token_usage(
    session: AsyncSession, model_name: Optional[str] = None
) -> str:
    """
    获取 token 用量信息
    """
    today_counts = await UsageORM.get_usage_records(session, days=1)
    today_count = _calc_usage(today_counts, model_name)
    return (
        f"↑ {today_count.input_tokens:,} ↓ {today_count.output_tokens:,}"
        f" 缓存命中: {today_count.cached_tokens / today_count.input_tokens:.1%}"
    )


def _format_speed(bps):
    if bps >= 1024**2:
        return f"{bps / 1024 ** 2:.2f} M/s"
    elif bps >= 1024:
        return f"{bps / 1024:.2f} K/s"
    else:
        return f"{bps:.0f} B/s"


async def get_network_send() -> str:
    """
    获取网络上传信息
    """
    net1 = psutil.net_io_counters()
    await asyncio.sleep(0.5)
    net2 = psutil.net_io_counters()

    upload_speed = (net2.bytes_sent - net1.bytes_sent) / 0.5

    return _format_speed(upload_speed)


async def get_network_recv() -> str:
    """
    获取网络下行信息
    """
    net1 = psutil.net_io_counters()
    await asyncio.sleep(0.5)
    net2 = psutil.net_io_counters()

    download_speed = (net2.bytes_recv - net1.bytes_recv) / 0.5

    return _format_speed(download_speed)


async def get_info(session: AsyncSession, muika: Muika) -> dict:
    model_config = muika.brain.model.config
    return {
        "avatar": plugin_config.avatar_url,
        "background": plugin_config.background_url,
        "nickname": plugin_config.nickname,
        "run_time": get_run_time(),
        "model_name": model_config.model_name,
        "model": f"{model_config.model_name} {'(多模态)' if model_config.multimodal else ''}",
        "loader": model_config.provider,
        "session": f"{len(muika.memory.recent_turns)} / {muika.memory.recent_turns.maxlen}",
        "tokens": await get_token_usage(session),
        "system": get_system_info(),
        "cpu": get_cpu_info(),
        "memory": get_memory_info(),
        "disk": get_disk_usage(),
        "cpu_percent": get_cpu_percent(),
        "memory_usage": get_memory_percent(),
        "network_send": await get_network_send(),
        "network_recv": await get_network_recv(),
        "version": get_version()[:10],
        "time": datetime.strftime(datetime.now(), "%Y.%m.%d %H:%M:%S"),
    }
