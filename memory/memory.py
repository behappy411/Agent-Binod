"""
memory.py

Provides conversation memory for the agent.
Allows the agent to recall previous messages in the same thread.
"""

from langgraph.checkpoint.memory import MemorySaver
from logger import setup_logger

logger = setup_logger(__name__)

def get_memory_saver() -> MemorySaver:
    """
    Initializes and returns a MemorySaver instance for tracking conversation state.
    In a production distributed environment, this could be replaced with a Redis
    or PostgreSQL checkpoint saver.
    
    Returns:
        MemorySaver: The instantiated memory tracker.
    """
    logger.info("Initializing conversation memory (MemorySaver).")
    return MemorySaver()
