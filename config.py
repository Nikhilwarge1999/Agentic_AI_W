import os
import logging
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
TEMPERATURE = float(os.getenv("GROQ_TEMPERATURE", 0))
VERBOSE = True  # Enable verbose logging

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env")

# Configure logging
def setup_logging():
    """Configure logging to display all logs in terminal"""
    logging.basicConfig(
        level=logging.DEBUG,
        format='[%(asctime)s] [%(name)s] [%(levelname)s] %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S',
        handlers=[
            logging.StreamHandler()  # Print to console
        ]
    )
    return logging.getLogger(__name__)

logger = setup_logging()