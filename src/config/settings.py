import os
from dataclasses import dataclass
import os
from dataclasses import dataclass
from typing import Optional

from src.config.dotenv_loader import load_dotenv

@dataclass(frozen=True)
class Settings:
    discord_token: str
    command_prefix: str = "!"

    @staticmethod
    def from_env(env: os._Environ) -> "Settings":
        # Auto-load .env into environment (non-destructive)
        load_dotenv()

        token: Optional[str] = env.get("DISCORD_TOKEN") or env.get("BOT_TOKEN")
        if not token:
            raise RuntimeError("DISCORD_TOKEN (or BOT_TOKEN) is not set in environment or .env")
        prefix = env.get("COMMAND_PREFIX", "!")
        return Settings(discord_token=token, command_prefix=prefix)
@dataclass(frozen=True)
class Settings:
    discord_token: str
    command_prefix: str = "!"

    @staticmethod
    def from_env(env: os._Environ) -> "Settings":
        token = env.get("DISCORD_TOKEN")
        if not token:
            raise RuntimeError("DISCORD_TOKEN is not set in environment")
        prefix = env.get("COMMAND_PREFIX", "!")
        return Settings(discord_token=token, command_prefix=prefix)
