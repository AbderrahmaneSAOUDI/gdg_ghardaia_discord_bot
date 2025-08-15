from typing import TypedDict, NotRequired

class Result(TypedDict):
    ok: bool
    message: NotRequired[str]
