from pydantic_settings import BaseSettings, SettingsConfigDict


class StatusConfig(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="STATUS_", extra="ignore")

    avatar_url: str = "https://s2.loli.net/2025/04/20/oK6pncNCeWfIyE3.jpg"
    background_url: str = "https://s2.loli.net/2025/04/20/nYN2kbs38Xc6zBj.jpg"
    nickname: str = "Muika-After-Story"
    """Bot昵称"""

    priority: int = 5
    """指令优先级"""


plugin_config = StatusConfig()
