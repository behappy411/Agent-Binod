"""
search.py

Integrates Google Search via SerpAPI.
Used for answering questions about current events and real-time facts.
"""

from langchain_core.tools import tool
from langchain_community.utilities import SerpAPIWrapper
from constants import DEFAULT_LOCATION
from logger import setup_logger

logger = setup_logger(__name__)

@tool
def search_tool(query: str) -> str:
    """
    Useful for when you need to answer questions about current events or highly specific real-time facts.
    You should ask targeted search queries.

    Args:
        query (str): The search query to execute.

    Returns:
        str: The search results as a string.
    """
    logger.info(f"Executing search_tool with query: '{query}'")
    try:
        # Lazy initialization: SerpAPIWrapper reads SERPAPI_API_KEY from env at call time.
        search = SerpAPIWrapper(params={"location": DEFAULT_LOCATION})
        result = search.run(query)
        return result
    except Exception as e:
        logger.error(f"Search tool failed: {e}")
        return f"Error executing search: {e}"
