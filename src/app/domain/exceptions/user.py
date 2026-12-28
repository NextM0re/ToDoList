from .base import BusinessValidationError, ConflictError


class UserAlreadyExistsError(ConflictError):
    public_message = "A user with this email address already exists"


class InvalidCurrentPasswordError(BusinessValidationError):
    public_message = "Current password is incorrect"


class PasswordUnchangedError(BusinessValidationError):
    public_message = "New password must differ from the current password"
