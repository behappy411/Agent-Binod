"""
calculator.py

Provides mathematical evaluation capabilities.
LLMs are notoriously bad at math. This tool enforces strict mathematical precision.
"""

from langchain_core.tools import tool
import numexpr as ne
from logger import setup_logger

logger = setup_logger(__name__)

@tool
def calculator_tool(expression: str) -> str:
    """
    Useful for when you need to answer questions about math or perform calculations.
    Pass the expression as a valid mathematical string (e.g., '2 + 2' or '34 * 12').
    
    Args:
        expression (str): The mathematical expression to evaluate.
        
    Returns:
        str: The calculated result.
    """
    logger.info(f"Executing calculator_tool with expression: '{expression}'")
    try:
        # numexpr evaluates mathematical strings safely and efficiently
        result = ne.evaluate(expression).item()
        return str(result)
    except Exception as e:
        logger.error(f"Calculator tool failed to evaluate '{expression}': {e}")
        return f"Error evaluating mathematical expression: {e}"
