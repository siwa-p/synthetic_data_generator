import logging
from pathlib import Path
from logging.handlers import TimedRotatingFileHandler

PROJECT_ROOT = Path(__file__).parent.parent.parent
LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

def get_logger(name:str = "daily_rotate_logger") -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    if not logger.hasHandlers():
        # Handlers
        daily_handler = TimedRotatingFileHandler(
            LOG_DIR / "daily_rotate.log", when="midnight", interval=1, backupCount=7, encoding='utf-8'
        )
        daily_handler.setLevel(logging.INFO)
        
        formatter = logging.Formatter(
            "{'time': '%(asctime)s', 'name': '%(name)s', 'level': '%(levelname)s', 'message': '%(message)s'}"
        )
        daily_handler.setFormatter(formatter)
        logger.addHandler(daily_handler)
    return logger