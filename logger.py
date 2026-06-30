"""
logger.py

Centralized logging configuration for the application.
Replaces standard print() statements to ensure production-quality tracing.
"""

import logging
import os
from constants import LOG_FILE_PATH

def setup_logger(name: str) -> logging.Logger:
    """
    Sets up a logger that outputs to both the console and a centralized log file.
    
    Args:
        name (str): The name of the logger (typically the module name).
        
    Returns:
        logging.Logger: The configured logger instance.
    """
    # Ensure logs directory exists
    log_dir = os.path.dirname(LOG_FILE_PATH)
    if log_dir and not os.path.exists(log_dir):
        os.makedirs(log_dir, exist_ok=True)

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Prevent adding handlers multiple times if instantiated multiple times
    if not logger.handlers:
        formatter = logging.Formatter(
            '%(asctime)s | %(levelname)-8s | %(name)s | %(message)s'
        )

        # File Handler
        file_handler = logging.FileHandler(LOG_FILE_PATH, encoding='utf-8')
        file_handler.setFormatter(formatter)
        file_handler.setLevel(logging.INFO)

        # Console Handler
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        console_handler.setLevel(logging.INFO)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger
