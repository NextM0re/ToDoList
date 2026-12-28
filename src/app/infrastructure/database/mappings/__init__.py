from app.infrastructure.database.base import Base


def register_mappings() -> None:
    from . import user, auth, category, task

    Base.registry.configure()