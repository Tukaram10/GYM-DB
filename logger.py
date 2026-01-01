import logging
from datetime import datetime

logging.basicConfig(
    filename="gym_app.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%d-%m-%Y %H:%M:%S"
)

def log_info(message, query=""):
    logging.info(f"{message.upper()} | QUERY: {query}")

def log_error(message, query=""):
    logging.error(f"{message.upper()} | QUERY: {query}")
