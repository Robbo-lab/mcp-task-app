from fastapi import HTTPException


class ValidationError(Exception):
    """Shared Validation exception for core business logic.

    Raised by core logic when input validation fails.
    Fast API routes are responsible for catching this and
    converting it to an appropriate HTTP response.
    """

    def __init__(self, message: str = "Validation error"):
        self.message = message
        super().__init__(message)


class APIException(HTTPException):
    """Shared HTTP exception for API error handling."""

    def __init__(self, status_code: int, detail: str):
        super().__init__(status_code=status_code, detail=detail)
