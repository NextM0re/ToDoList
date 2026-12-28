class DomainError(Exception):
    """Only public_message is exposed to the client."""

    public_message: str


class NotFoundError(DomainError):
    public_message = "Resource not found"


class ConflictError(DomainError):
    public_message = "Data conflict"


class ForbiddenError(DomainError):
    public_message = "Access denied"


class BusinessValidationError(DomainError):
    public_message = "Business rule violation"
    
    
class UnauthorizedError(DomainError):
    public_message = "Invalid email or password"


class InvalidAccessTokenError(UnauthorizedError):
    public_message = "Invalid or expired access token"


class InvalidRefreshTokenError(UnauthorizedError):
    public_message = "Invalid or expired refresh token"
