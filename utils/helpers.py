"""
helpers.py

Contains utility functions for CLI parsing and output formatting.
"""

import argparse
from typing import Any, Dict

def parse_arguments() -> argparse.Namespace:
    """
    Parses command-line arguments.
    
    Returns:
        argparse.Namespace: The parsed arguments.
    """
    parser = argparse.ArgumentParser(description="AgentBinod: A Professional AI Assistant powered by Gemini and LangGraph")
    parser.add_argument(
        "--query", 
        type=str, 
        help="The question or task you want to ask the agent.",
        default="What is 250 * 14 + 10?"
    )
    parser.add_argument(
        "-i", "--interactive", 
        action="store_true", 
        help="Run the agent in interactive chat mode."
    )
    return parser.parse_args()

def extract_text_from_response(final_content: Any) -> str:
    """
    Safely extracts the text string from the LangChain message content.
    Handles differences between list-based blocks and string blocks.
    
    Args:
        final_content (Any): The raw content output from the LangChain agent.
        
    Returns:
        str: The extracted plain text string.
    """
    if isinstance(final_content, list) and len(final_content) > 0 and "text" in final_content[0]:
        return final_content[0]["text"]
    elif isinstance(final_content, str):
        return final_content
    else:
        return str(final_content)
