"""
python_repl.py

Provides a Python REPL environment for the agent to write and execute code.
Useful for data processing, complex logic, and algorithmic questions.
"""

from langchain_core.tools import tool
from langchain_experimental.utilities import PythonREPL
from logger import setup_logger

logger = setup_logger(__name__)

@tool
def python_repl_tool(code: str) -> str:
    """
    A Python shell. Use this to execute python commands. 
    Input should be a valid python command. If you want to see the output of a value,
    you should print it out with `print(...)`.
    
    Args:
        code (str): The python code to execute.
        
    Returns:
        str: Standard output of the executed python code.
    """
    logger.info(f"Executing python_repl_tool. Code length: {len(code)}")
    try:
        repl = PythonREPL()
        result = repl.run(code)
        return result
    except Exception as e:
        logger.error(f"Python REPL tool failed: {e}")
        return f"Error executing Python code: {e}"
