from dataclasses import dataclass, field
from datetime import datetime
from uuid import UUID


@dataclass
class RefreshToken:
    session_id: UUID
    token_hash: str = field(repr=False)
    used_at: datetime | None = None
