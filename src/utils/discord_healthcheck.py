import json
import sys
import urllib.request
import urllib.error

from src.config.settings import Settings

API_BASE = "https://discord.com/api/v10"

def check_discord_token(token: str) -> tuple[bool, str]:
    """
    Calls GET /users/@me with the provided token.
    Returns (ok, message).
    """
    req = urllib.request.Request(
        f"{API_BASE}/users/@me",
        headers={
            "Authorization": f"Bot {token}",
            "User-Agent": "GDG-Ghardaia-Bot/1.0 (+https://discord.gg)",
            "Content-Type": "application/json",
        },
        method="GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = resp.read()
            obj = json.loads(data.decode("utf-8"))
            username = obj.get("username", "unknown")
            user_id = obj.get("id", "unknown")
            return True, f"Token OK. Bot user: {username} ({user_id})"
    except urllib.error.HTTPError as e:
        if e.code == 401:
            return False, "Unauthorized: token is invalid."
        return False, f"HTTP error {e.code}: {e.reason}"
    except Exception as e:
        return False, f"Error: {e}"

def main() -> int:
    try:
        settings = Settings.from_env(sys.modules["os"].environ)  # loads .env internally
    except Exception as e:
        print(f"Config error: {e}")
        return 2
    ok, msg = check_discord_token(settings.discord_token)
    print(msg)
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
