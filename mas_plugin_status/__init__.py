from arclet.alconna import Alconna
from muika.core.loop import Muika
from muika.database.db import get_session
from muika.models import Resource
from muika.plugin.command import on_alconna
from muika.plugin.models import PluginMetadata

from .config import StatusConfig, plugin_config
from .info import get_info
from .render import render_status

__meta__ = PluginMetadata(
    name="Muika 状态",
    description="查看 Muika 核心、模型和系统状态",
    usage=".status",
    config=StatusConfig,
)

COMMAND_PREFIXES = [".", "/"]

status_cmd = on_alconna(Alconna("status"), priority=plugin_config.priority)


@status_cmd.handle()
async def status(muika: Muika) -> None:
    async with get_session() as session:
        info = await get_info(session, muika)
    await status_cmd.finish(
        Resource(
            type="image",
            raw=await render_status(info),
            mimetype="image/png",
            extension=".png",
        )
    )
