from .base import BusinessValidationError


class EmptyTaskNameError(BusinessValidationError):
    public_message = "Task name cannot be empty."
