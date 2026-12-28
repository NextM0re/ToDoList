from .base import ConflictError


class UserAlreadyExistsError(ConflictError):
    public_message = "A user with this email address already exists"
