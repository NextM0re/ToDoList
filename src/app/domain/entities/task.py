from dataclasses import dataclass, field

from app.domain.enums.task_status import TaskStatus
from app.domain.exceptions.task import EmptyTaskNameError


@dataclass
class Task:
    name: str
    category_id: int
    description: str | None = None
    status: TaskStatus = field(init=False)
    id: int | None = field(default=None, init=False)

    def __post_init__(self) -> None:
        self.status = TaskStatus.NEW
        self.name = self.name.strip()
        if not self.name:
            raise EmptyTaskNameError()
