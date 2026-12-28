from app.infrastructure.database.base import Base


def register_mappings() -> None:
    """Loads mappings before SQLAlchemy resolves references."""
    # Import each mapping after the tables it refers to.
    from . import user, auth, category, task  # noqa: F401, I001

    Base.registry.configure()
