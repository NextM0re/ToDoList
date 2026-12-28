from app.infrastructure.database.base import Base


def register_mappings() -> None:
    from . import user, auth

    Base.registry.configure()