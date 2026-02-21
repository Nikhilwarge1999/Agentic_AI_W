import logging
from langchain_groq import ChatGroq
from core.config import GROQ_API_KEY, MODEL_NAME, TEMPERATURE, VERBOSE

logger = logging.getLogger(__name__)

llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model=MODEL_NAME,
    temperature=TEMPERATURE,
    max_tokens=1200,
    verbose=VERBOSE
)