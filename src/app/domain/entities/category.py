from dataclasses import dataclass, field
from uuid import UUID

from app.domain.exceptions.category import EmptyCategoryNameError


@dataclass
class Category:
    name: str
    user_id: UUID
    is_default: bool = False
    id: int | None = field(default=None, init=False)

    def __post_init__(self) -> None:
        """Trims the category name and rejects blank names."""
        self.name = self.name.strip()
        if not self.name:
            raise EmptyCategoryNameError()
