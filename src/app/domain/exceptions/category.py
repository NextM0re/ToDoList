from .base import ConflictError


class CategoryAlreadyExistsError(ConflictError):
    public_message = "A category with this name already exists"
