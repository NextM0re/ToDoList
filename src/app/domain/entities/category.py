from dataclasses import dataclass, field
from uuid import UUID


@dataclass
class Category:
    name: str
    user_id: UUID
    is_default: bool = False
    id: int | None = field(default=None, init=False)

    def __post_init__(self) -> None:
        self.name = self.name.strip()
        if not self.name:
            raise ValueError("Category name cannot be empty.")
