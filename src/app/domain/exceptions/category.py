from .base import BusinessValidationError, ConflictError


class EmptyCategoryNameError(BusinessValidationError):
    public_message = "Category name cannot be empty."


class CategoryAlreadyExistsError(ConflictError):
    public_message = "A category with this name already exists"
