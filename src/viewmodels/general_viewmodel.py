from src.viewmodels.base_viewmodel import BaseViewModel
from src.repositories.guild_repository import GuildRepository
from src.services.storage_service import StorageService
from src.viewmodels.base_viewmodel import BaseViewModel
from src.repositories.guild_repository import GuildRepository
from src.services.storage_service import StorageService

class GeneralViewModel(BaseViewModel):
    def __init__(self, guild_repo: GuildRepository, storage: StorageService) -> None:
        self._guild_repo = guild_repo
        self._storage = storage

    async def on_ready_message(self) -> str:
        return "GDG Ghardaia bot is online! 🚀"

    async def ping(self) -> str:
        # Example business logic call
        return self._storage.ping()
class GeneralViewModel(BaseViewModel):
    def __init__(self, guild_repo: GuildRepository, storage: StorageService) -> None:
        self._guild_repo = guild_repo
        self._storage = storage

    async def on_ready_message(self) -> str:
        return "GDG Ghardaia bot is online! 🚀"

    async def ping(self) -> str:
        # Example business logic call
        return self._storage.ping()
