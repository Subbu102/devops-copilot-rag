"""Logging Configuration"""
import logging
from logging.config import dictConfig
from app.config.settings import settings


def configure_logging():
    """Configure application logging"""
    
    logging_config = {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "default": {
                "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            },
            "access": {
                "format": '%(asctime)s - %(client_addr)s - "%(request_line)s" %(status_code)s',
            },
        },
        "handlers": {
            "default": {
                "formatter": "default",
                "class": "logging.StreamHandler",
                "stream": "ext://sys.stdout",
            },
            "access": {
                "formatter": "access",
                "class": "logging.StreamHandler",
                "stream": "ext://sys.stdout",
            },
        },
        "loggers": {
            "uvicorn": {"handlers": ["default"], "level": settings.LOG_LEVEL},
            "uvicorn.access": {"handlers": ["access"], "level": settings.LOG_LEVEL, "propagate": False},
        },
    }
    
    dictConfig(logging_config)
    return logging.getLogger(__name__)
