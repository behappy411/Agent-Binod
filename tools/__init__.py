"""
Tools Module
Exports all available tools for the agent.
"""

from .search import search_tool
from .wikipedia import wikipedia_tool
from .calculator import calculator_tool
from .python_repl import python_repl_tool

# Export a list of all tools for easy ingestion by the agent
GET_ALL_TOOLS = [
    search_tool,
    wikipedia_tool,
    calculator_tool,
    python_repl_tool
]
