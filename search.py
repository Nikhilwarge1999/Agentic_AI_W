import os
import logging
from dotenv import load_dotenv
from langchain_community.utilities import GoogleSerperAPIWrapper

load_dotenv()

logger = logging.getLogger(__name__)

SERPER_API_KEY = os.getenv("SERPER_API_KEY")

# Check if search is available
SEARCH_AVAILABLE = bool(SERPER_API_KEY)

if not SEARCH_AVAILABLE:
    logger.warning("SERPER_API_KEY not found - web search will be disabled")
    search = None
else:
    try:
        search = GoogleSerperAPIWrapper(serper_api_key=SERPER_API_KEY)
        logger.info("Web search tool initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize web search: {str(e)}")
        search = None
        SEARCH_AVAILABLE = False

def web_search(query: str) -> str:
    """
    Perform a Google search using Serper API via LangChain wrapper.
    Returns summarized top results as text.
    
    Args:
        query: Search query string
        
    Returns:
        Search results or error message
    """
    if not SEARCH_AVAILABLE or search is None:
        logger.warning("Web search is disabled (SERPER_API_KEY not configured)")
        return "[WEB SEARCH DISABLED - No SERPER_API_KEY configured]"
    
    try:
        logger.info(f"[SEARCH TOOL USED] Searching for: {query[:100]}")
        results = search.run(query)
        logger.info(f"[SEARCH TOOL SUCCESS] Retrieved results for query")
        return results
        
    except Exception as e:
        error_msg = f"Search error: {str(e)}"
        logger.error(f"[SEARCH TOOL FAILED] {error_msg}")
        return error_msg

def is_search_enabled() -> bool:
    """Check if web search is enabled"""
    return SEARCH_AVAILABLE and search is not None