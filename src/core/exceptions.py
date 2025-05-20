from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError

from src.exceptions.validation import validation_exception_handler


def add_exception_handlers(app: FastAPI) -> None:
    """
    Add custom exception handlers to the FastAPI app.

    Args:
        app (FastAPI): The FastAPI application instance.
    """
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
