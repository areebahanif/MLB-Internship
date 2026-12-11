import logging
from pathlib import Path
from logging.handlers import RotatingFileHandler


# Project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Create logs directory
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

LOG_FILE = LOG_DIR / "app.log"


# Configure application logging
def setup_logging():

    logger = logging.getLogger("app")
    logger.setLevel(logging.INFO)
    logger.propagate = False

    # Prevent duplicate handlers
    if logger.handlers:
        return logger

    # Structured log format
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | "
        "request_id=%(request_id)s | job_id=%(job_id)s | %(message)s",
        defaults={"request_id": "-", "job_id": "-"}
    )

    # Save logs to file
    file_handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=5 * 1024 * 1024,
        backupCount=3,
        encoding="utf-8"
    )

    file_handler.setFormatter(formatter)

    # Display logs in terminal
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger