import os
from dataclasses import dataclass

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
