from src.viewmodels.base_viewmodel import BaseViewModel
from src.repositories.guild_repository import GuildRepository
from src.services.storage_service import StorageService
from src.viewmodels.base_viewmodel import BaseViewModel
from src.repositories.guild_repository import GuildRepository
from src.services.storage_service import StorageService

class ModerationViewModel(BaseViewModel):
    def __init__(self, guild_repo: GuildRepository, storage: StorageService) -> None:
        self._guild_repo = guild_repo
        self._storage = storage

    async def warn_member(self, user_id: int) -> str:
        # Placeholder logic
        return f"User <@{user_id}> has been warned."
class ModerationViewModel(BaseViewModel):
    def __init__(self, guild_repo: GuildRepository, storage: StorageService) -> None:
        self._guild_repo = guild_repo
        self._storage = storage

    async def warn_member(self, user_id: int) -> str:
        # Placeholder logic
        return f"User <@{user_id}> has been warned."
