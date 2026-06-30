"""
constants.py

Contains all constant values used across the application to prevent hardcoding
and improve maintainability.
"""

# Agent Configuration
DEFAULT_MODEL = "gemini-2.5-flash"
MAX_TOKENS = 2048
TEMPERATURE = 0.7

# Search Configuration
DEFAULT_LOCATION = "India"

# Logging Configuration
LOG_FILE_PATH = "logs/agent.log"

# Tool Names
TOOL_SEARCH = "Search"
TOOL_WIKIPEDIA = "Wikipedia"
TOOL_CALCULATOR = "Calculator"
TOOL_PYTHON_REPL = "Python_REPL"
