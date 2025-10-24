"""
Logging Configuration
Provides structured logging for development and production environments
"""
import logging
import logging.handlers
import os
import sys
import uuid
from datetime import datetime
from pathlib import Path
from typing import Optional

# Create logs directory if it doesn't exist
LOGS_DIR = Path(__file__).parent.parent / "logs"
LOGS_DIR.mkdir(exist_ok=True)


class RequestIDFilter(logging.Filter):
    """Add request ID to log records"""
    
    def filter(self, record):
        if not hasattr(record, 'request_id'):
            record.request_id = 'system'
        return True


class ColoredFormatter(logging.Formatter):
    """Colored formatter for console output"""
    
    COLORS = {
        'DEBUG': '\033[36m',      # Cyan
        'INFO': '\033[32m',       # Green
        'WARNING': '\033[33m',    # Yellow
        'ERROR': '\033[31m',      # Red
        'CRITICAL': '\033[35m',   # Magenta
        'RESET': '\033[0m'        # Reset
    }
    
    def format(self, record):
        log_color = self.COLORS.get(record.levelname, self.COLORS['RESET'])
        reset = self.COLORS['RESET']
        
        # Format message with color
        record.levelname = f"{log_color}{record.levelname}{reset}"
        
        return super().format(record)


def setup_logging(
    environment: str = "development",
    log_level: str = "INFO",
    log_file: Optional[str] = None
) -> logging.Logger:
    """
    Configure application logging
    
    Args:
        environment: 'development' or 'production'
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Optional log file path
        
    Returns:
        Configured logger instance
    """
    # Get root logger
    logger = logging.getLogger()
    logger.setLevel(getattr(logging, log_level.upper()))
    
    # Remove existing handlers
    logger.handlers.clear()
    
    # Add request ID filter
    request_id_filter = RequestIDFilter()
    
    # Console Handler (Development)
    if environment == "development":
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.DEBUG)
        
        console_format = ColoredFormatter(
            fmt='%(asctime)s | %(levelname)s | %(name)s | [%(request_id)s] | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        console_handler.setFormatter(console_format)
        console_handler.addFilter(request_id_filter)
        logger.addHandler(console_handler)
    
    # File Handler (Production)
    if environment == "production" or log_file:
        if not log_file:
            log_file = LOGS_DIR / f"geo_scanner_{datetime.now().strftime('%Y%m%d')}.log"
        
        # Rotating file handler (10MB max, keep 10 backups)
        file_handler = logging.handlers.RotatingFileHandler(
            log_file,
            maxBytes=10 * 1024 * 1024,  # 10MB
            backupCount=10,
            encoding='utf-8'
        )
        file_handler.setLevel(logging.INFO)
        
        file_format = logging.Formatter(
            fmt='%(asctime)s | %(levelname)-8s | %(name)-30s | [%(request_id)s] | %(message)s | %(pathname)s:%(lineno)d',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        file_handler.setFormatter(file_format)
        file_handler.addFilter(request_id_filter)
        logger.addHandler(file_handler)
    
    # Error File Handler (Always log errors to file)
    error_file = LOGS_DIR / f"errors_{datetime.now().strftime('%Y%m%d')}.log"
    error_handler = logging.handlers.RotatingFileHandler(
        error_file,
        maxBytes=10 * 1024 * 1024,  # 10MB
        backupCount=10,
        encoding='utf-8'
    )
    error_handler.setLevel(logging.ERROR)
    
    error_format = logging.Formatter(
        fmt='%(asctime)s | %(levelname)-8s | %(name)-30s | [%(request_id)s] | %(message)s\n'
            'File: %(pathname)s:%(lineno)d\n'
            'Function: %(funcName)s\n'
            '%(exc_info)s\n',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    error_handler.setFormatter(error_format)
    error_handler.addFilter(request_id_filter)
    logger.addHandler(error_handler)
    
    logger.info(f"Logging configured for {environment} environment at level {log_level}")
    
    return logger


def get_request_id() -> str:
    """Generate a unique request ID"""
    return str(uuid.uuid4())


class LoggerAdapter(logging.LoggerAdapter):
    """Logger adapter that adds request ID to all log messages"""
    
    def process(self, msg, kwargs):
        return f"[{self.extra.get('request_id', 'unknown')}] {msg}", kwargs


def get_logger(name: str, request_id: Optional[str] = None) -> logging.Logger:
    """
    Get a logger instance with optional request ID
    
    Args:
        name: Logger name (usually __name__)
        request_id: Optional request ID for tracing
        
    Returns:
        Logger instance
    """
    logger = logging.getLogger(name)
    
    if request_id:
        return LoggerAdapter(logger, {'request_id': request_id})
    
    return logger


# Initialize logging on import
environment = os.getenv("ENVIRONMENT", "development")
log_level = os.getenv("LOG_LEVEL", "INFO")
setup_logging(environment=environment, log_level=log_level)


