"""Logging Configuration"""
import logging
import logging.config
from pythonjsonlogger import jsonlogger
from app.config.settings import settings


def setup_logging():
    """Configure JSON logging"""
    logging_config = {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "json": {
                "()": jsonlogger.JsonFormatter
            },
            "standard": {
                "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
            }
        },
        "handlers": {
            "console": {
                "class": "logging.StreamHandler",
                "formatter": "json",
                "stream": "ext://sys.stdout"
            },
            "file": {
                "class": "logging.FileHandler",
                "formatter": "json",
                "filename": "logs/app.log"
            }
        },
        "root": {
            "level": settings.LOG_LEVEL,
            "handlers": ["console", "file"]
        }
    }
    
    logging.config.dictConfig(logging_config)
    return logging.getLogger(__name__)


logger = setup_logging()
