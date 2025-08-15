from dataclasses import dataclass

@dataclass
class MemberProfile:
    user_id: int
    warnings: int = 0
