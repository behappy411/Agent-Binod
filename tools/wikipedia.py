"""
wikipedia.py

Integrates Wikipedia search.
Used for deep-dives into historical figures, places, concepts, and established facts.
"""

from langchain_core.tools import tool
import wikipedia
from logger import setup_logger

logger = setup_logger(__name__)

@tool
def wikipedia_tool(query: str) -> str:
    """
    Useful for when you need to answer questions about historical events, famous people, 
    places, or general established concepts. Provides summaries from Wikipedia.
    
    Args:
        query (str): The topic to search on Wikipedia.
        
    Returns:
        str: A summary of the Wikipedia page.
    """
    logger.info(f"Executing wikipedia_tool with query: '{query}'")
    try:
        # Search for the most relevant page
        search_results = wikipedia.search(query)
        if not search_results:
            return f"No Wikipedia page found for query: '{query}'"
            
        # Get the summary of the first result
        # We fetch up to 4 sentences to keep it concise but informative
        summary = wikipedia.summary(search_results[0], sentences=4)
        return summary
    except wikipedia.exceptions.DisambiguationError as e:
        logger.warning(f"Wikipedia disambiguation error for query '{query}': {e}")
        # If ambiguous, try to get the summary of the first option
        try:
            return wikipedia.summary(e.options[0], sentences=4)
        except Exception:
            return f"The search term '{query}' is ambiguous. Options include: {', '.join(e.options[:5])}"
    except wikipedia.exceptions.PageError:
        logger.warning(f"Wikipedia page not found for query '{query}'")
        return f"Wikipedia page not found for query: '{query}'"
    except Exception as e:
        logger.error(f"Wikipedia tool failed: {e}")
        return f"Error executing Wikipedia search: {e}"
