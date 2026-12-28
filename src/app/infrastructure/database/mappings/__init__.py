from app.infrastructure.database.base import Base


def register_mappings() -> None:
    from . import user  # noqa: F401

    Base.registry.configure()
