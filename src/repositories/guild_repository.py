from typing import Dict, Optional
from src.models.guild import GuildSettings

class GuildRepository:
    def get(self, guild_id: int) -> Optional[GuildSettings]:
        raise NotImplementedError

    def upsert(self, settings: GuildSettings) -> None:
        raise NotImplementedError

class InMemoryGuildRepository(GuildRepository):
    def __init__(self) -> None:
        self._data: Dict[int, GuildSettings] = {}

    def get(self, guild_id: int) -> Optional[GuildSettings]:
        return self._data.get(guild_id)
from typing import Dict, Optional
from src.models.guild import GuildSettings

class GuildRepository:
    def get(self, guild_id: int) -> Optional[GuildSettings]:
        raise NotImplementedError

    def upsert(self, settings: GuildSettings) -> None:
        raise NotImplementedError

class InMemoryGuildRepository(GuildRepository):
    def __init__(self) -> None:
        self._data: Dict[int, GuildSettings] = {}

    def get(self, guild_id: int) -> Optional[GuildSettings]:
        return self._data.get(guild_id)

    def upsert(self, settings: GuildSettings) -> None:
        self._data[settings.guild_id] = settings
    def upsert(self, settings: GuildSettings) -> None:
        self._data[settings.guild_id] = settings
