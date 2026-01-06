import logging
import sys
from logging.handlers import TimedRotatingFileHandler

def get_logger(name: str):
    # Create a logger
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Create handlers
    stdout_handler = logging.StreamHandler(sys.stdout)

    # Create formatters and add it to handlers
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    stdout_handler.setFormatter(formatter)

    # Add handlers to the logger
    logger.addHandler(stdout_handler)

    return logger
