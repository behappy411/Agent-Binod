"""
gemini.py

Handles initialization and configuration of the Gemini LLM.
"""

from langchain_google_genai import ChatGoogleGenerativeAI
from config import config
from constants import DEFAULT_MODEL, MAX_TOKENS, TEMPERATURE
from logger import setup_logger

logger = setup_logger(__name__)

def get_gemini_llm() -> ChatGoogleGenerativeAI:
    """
    Initializes the Gemini LLM using parameters from constants.py and secrets from config.py.
    
    Returns:
        ChatGoogleGenerativeAI: The configured language model instance ready for the agent.
    """
    logger.info(f"Initializing Gemini LLM with model: {DEFAULT_MODEL}")
    try:
        llm = ChatGoogleGenerativeAI(
            model=DEFAULT_MODEL,
            max_output_tokens=MAX_TOKENS,
            temperature=TEMPERATURE,
            google_api_key=config.google_api_key,
        )
        return llm
    except Exception as e:
        logger.error(f"Failed to initialize Gemini LLM: {e}")
        raise
