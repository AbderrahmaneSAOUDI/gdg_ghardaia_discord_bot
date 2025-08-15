import os
from pathlib import Path

def load_dotenv(path: str = ".env", override: bool = False) -> None:
    """
    Load key=value pairs from a .env file into os.environ.
    - Ignores comments (# ...) and blank lines.
    - Strips surrounding single/double quotes.
    - Does not override existing os.environ values unless override=True.
    """
    env_path = Path(path)
    if not env_path.exists() or not env_path.is_file():
        return

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip("'").strip('"')
        if not key:
            continue
        if key in os.environ and not override:
            continue
        os.environ[key] = value
