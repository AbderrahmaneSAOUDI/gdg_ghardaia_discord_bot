from dataclasses import dataclass
from dataclasses import dataclass

@dataclass
class GuildSettings:
    guild_id: int
    prefix: str | None = None
    moderation_enabled: bool = True
@dataclass
class GuildSettings:
    guild_id: int
    prefix: str | None = None
    moderation_enabled: bool = True
