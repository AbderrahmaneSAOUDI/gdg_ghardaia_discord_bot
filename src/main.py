import os
import os

from src.config.settings import Settings
from src.services.logging_service import get_logger
from src.repositories.guild_repository import InMemoryGuildRepository
from src.services.storage_service import StorageService
from src.viewmodels.general_viewmodel import GeneralViewModel
from src.viewmodels.moderation_viewmodel import ModerationViewModel
from src.views.bot_view import create_bot

logger = get_logger(__name__)

def build_container(settings: Settings):
    guild_repo = InMemoryGuildRepository()
    storage = StorageService()
    general_vm = GeneralViewModel(guild_repo=guild_repo, storage=storage)
    moderation_vm = ModerationViewModel(guild_repo=guild_repo, storage=storage)
    return {
        "general_vm": general_vm,
        "moderation_vm": moderation_vm,
        "settings": settings,
    }

def main():
    settings = Settings.from_env(os.environ)
    container = build_container(settings)
    bot = create_bot(
        command_prefix=settings.command_prefix,
        general_vm=container["general_vm"],
        moderation_vm=container["moderation_vm"],
    )

    logger.info("Starting bot...")
    bot.run(settings.discord_token)

if __name__ == "__main__":
    main()
from src.config.settings import Settings
from src.services.logging_service import get_logger
from src.repositories.guild_repository import InMemoryGuildRepository
from src.services.storage_service import StorageService
from src.viewmodels.general_viewmodel import GeneralViewModel
from src.viewmodels.moderation_viewmodel import ModerationViewModel
from src.views.bot_view import create_bot

logger = get_logger(__name__)

def build_container(settings: Settings):
    guild_repo = InMemoryGuildRepository()
    storage = StorageService()
    general_vm = GeneralViewModel(guild_repo=guild_repo, storage=storage)
    moderation_vm = ModerationViewModel(guild_repo=guild_repo, storage=storage)
    return {
        "general_vm": general_vm,
        "moderation_vm": moderation_vm,
        "settings": settings,
    }

def main():
    settings = Settings.from_env(os.environ)
    container = build_container(settings)
    bot = create_bot(
        command_prefix=settings.command_prefix,
        general_vm=container["general_vm"],
        moderation_vm=container["moderation_vm"],
    )

    logger.info("Starting bot...")
    bot.run(settings.discord_token)

if __name__ == "__main__":
    main()
