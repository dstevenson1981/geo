"""
Custom Exception Classes and Error Handlers
Provides standardized error handling across the application
"""
import logging
import traceback
from typing import Dict, Any, Optional
from datetime import datetime
from fastapi import HTTPException, Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from pydantic import ValidationError

# Configure logger
logger = logging.getLogger(__name__)


# ============================================================================
# Custom Exception Classes
# ============================================================================

class GEOScannerException(Exception):
    """Base exception for GEO Scanner application"""
    def __init__(self, message: str, status_code: int = 500, details: Optional[Dict] = None):
        self.message = message
        self.status_code = status_code
        self.details = details or {}
        super().__init__(self.message)


class ScanNotFoundError(GEOScannerException):
    """Raised when a scan is not found in the database"""
    def __init__(self, scan_id: str):
        super().__init__(
            message=f"Scan not found: {scan_id}",
            status_code=404,
            details={"scan_id": scan_id}
        )


class InvalidURLError(GEOScannerException):
    """Raised when a URL is invalid or unreachable"""
    def __init__(self, url: str, reason: str = "Invalid URL format"):
        super().__init__(
            message=f"Invalid URL: {url}",
            status_code=400,
            details={"url": url, "reason": reason}
        )


class APIRateLimitError(GEOScannerException):
    """Raised when an external API rate limit is hit"""
    def __init__(self, api_name: str, retry_after: Optional[int] = None):
        super().__init__(
            message=f"Rate limit exceeded for {api_name}",
            status_code=429,
            details={"api": api_name, "retry_after": retry_after}
        )


class EmailSendError(GEOScannerException):
    """Raised when email sending fails"""
    def __init__(self, recipient: str, reason: str):
        super().__init__(
            message=f"Failed to send email to {recipient}",
            status_code=500,
            details={"recipient": recipient, "reason": reason}
        )


class DatabaseError(GEOScannerException):
    """Raised when database operations fail"""
    def __init__(self, operation: str, reason: str):
        super().__init__(
            message=f"Database operation failed: {operation}",
            status_code=500,
            details={"operation": operation, "reason": reason}
        )


class ExternalAPIError(GEOScannerException):
    """Raised when external API calls fail"""
    def __init__(self, api_name: str, reason: str):
        super().__init__(
            message=f"External API error: {api_name}",
            status_code=502,
            details={"api": api_name, "reason": reason}
        )


class ValidationError(GEOScannerException):
    """Raised when input validation fails"""
    def __init__(self, field: str, reason: str):
        super().__init__(
            message=f"Validation error: {field}",
            status_code=422,
            details={"field": field, "reason": reason}
        )


# ============================================================================
# Error Response Formatters
# ============================================================================

def format_error_response(
    error: Exception,
    request_id: Optional[str] = None,
    include_trace: bool = False
) -> Dict[str, Any]:
    """
    Format error into a standardized response
    
    Args:
        error: The exception that occurred
        request_id: Optional request ID for tracing
        include_trace: Whether to include stack trace (development only)
        
    Returns:
        Formatted error response dictionary
    """
    response = {
        "error": True,
        "message": str(error),
        "type": type(error).__name__,
        "timestamp": datetime.utcnow().isoformat(),
    }
    
    if request_id:
        response["request_id"] = request_id
    
    # Add details for custom exceptions
    if isinstance(error, GEOScannerException):
        response["status_code"] = error.status_code
        response["details"] = error.details
    
    # Add stack trace in development
    if include_trace:
        response["trace"] = traceback.format_exc()
    
    return response


# ============================================================================
# FastAPI Exception Handlers
# ============================================================================

async def geo_scanner_exception_handler(
    request: Request,
    exc: GEOScannerException
) -> JSONResponse:
    """Handle custom GEO Scanner exceptions"""
    logger.error(
        f"GEO Scanner Exception: {exc.message}",
        extra={
            "status_code": exc.status_code,
            "details": exc.details,
            "path": request.url.path,
        }
    )
    
    return JSONResponse(
        status_code=exc.status_code,
        content=format_error_response(
            exc,
            request_id=request.state.request_id if hasattr(request.state, "request_id") else None
        )
    )


async def http_exception_handler(
    request: Request,
    exc: HTTPException
) -> JSONResponse:
    """Handle FastAPI HTTP exceptions"""
    logger.warning(
        f"HTTP Exception: {exc.detail}",
        extra={
            "status_code": exc.status_code,
            "path": request.url.path,
        }
    )
    
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": True,
            "message": exc.detail,
            "type": "HTTPException",
            "status_code": exc.status_code,
            "timestamp": datetime.utcnow().isoformat(),
        }
    )


async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
) -> JSONResponse:
    """Handle Pydantic validation errors"""
    errors = []
    for error in exc.errors():
        errors.append({
            "field": " -> ".join(str(loc) for loc in error["loc"]),
            "message": error["msg"],
            "type": error["type"],
        })
    
    logger.warning(
        f"Validation Error: {errors}",
        extra={"path": request.url.path}
    )
    
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "error": True,
            "message": "Validation failed",
            "type": "ValidationError",
            "errors": errors,
            "timestamp": datetime.utcnow().isoformat(),
        }
    )


async def generic_exception_handler(
    request: Request,
    exc: Exception
) -> JSONResponse:
    """Handle all other exceptions"""
    logger.error(
        f"Unhandled Exception: {str(exc)}",
        exc_info=True,
        extra={"path": request.url.path}
    )
    
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": True,
            "message": "An unexpected error occurred",
            "type": "InternalServerError",
            "timestamp": datetime.utcnow().isoformat(),
        }
    )


# ============================================================================
# Retry Logic Decorator
# ============================================================================

import asyncio
from functools import wraps
from typing import Callable, Type, Tuple

def retry_on_error(
    max_attempts: int = 3,
    delay: float = 1.0,
    backoff: float = 2.0,
    exceptions: Tuple[Type[Exception], ...] = (Exception,)
):
    """
    Decorator to retry function on error with exponential backoff
    
    Args:
        max_attempts: Maximum number of retry attempts
        delay: Initial delay between retries (seconds)
        backoff: Multiplier for delay after each attempt
        exceptions: Tuple of exception types to catch
    """
    def decorator(func: Callable):
        @wraps(func)
        async def async_wrapper(*args, **kwargs):
            current_delay = delay
            last_exception = None
            
            for attempt in range(max_attempts):
                try:
                    return await func(*args, **kwargs)
                except exceptions as e:
                    last_exception = e
                    if attempt < max_attempts - 1:
                        logger.warning(
                            f"Attempt {attempt + 1}/{max_attempts} failed for {func.__name__}: {str(e)}. "
                            f"Retrying in {current_delay}s..."
                        )
                        await asyncio.sleep(current_delay)
                        current_delay *= backoff
                    else:
                        logger.error(
                            f"All {max_attempts} attempts failed for {func.__name__}: {str(e)}"
                        )
            
            raise last_exception
        
        @wraps(func)
        def sync_wrapper(*args, **kwargs):
            import time
            current_delay = delay
            last_exception = None
            
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_exception = e
                    if attempt < max_attempts - 1:
                        logger.warning(
                            f"Attempt {attempt + 1}/{max_attempts} failed for {func.__name__}: {str(e)}. "
                            f"Retrying in {current_delay}s..."
                        )
                        time.sleep(current_delay)
                        current_delay *= backoff
                    else:
                        logger.error(
                            f"All {max_attempts} attempts failed for {func.__name__}: {str(e)}"
                        )
            
            raise last_exception
        
        return async_wrapper if asyncio.iscoroutinefunction(func) else sync_wrapper
    
    return decorator


# ============================================================================
# Timeout Handler
# ============================================================================

async def with_timeout(coro, timeout: float, error_message: str = "Operation timed out"):
    """
    Execute coroutine with timeout
    
    Args:
        coro: Coroutine to execute
        timeout: Timeout in seconds
        error_message: Error message if timeout occurs
        
    Raises:
        GEOScannerException: If operation times out
    """
    try:
        return await asyncio.wait_for(coro, timeout=timeout)
    except asyncio.TimeoutError:
        raise GEOScannerException(
            message=error_message,
            status_code=408,
            details={"timeout": timeout}
        )


