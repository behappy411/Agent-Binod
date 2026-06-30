"""
app.py

Main entry point for the AgentBinod application.
Orchestrates configuration loading, agent initialization, and the interactive loop.
"""

# Load environment variables FIRST, before any other imports that may need them.
from dotenv import load_dotenv
load_dotenv()

import sys
import warnings

# Suppress deprecation warnings to keep the terminal output neat and clean
warnings.filterwarnings("ignore")
import logging
logging.getLogger("langchain").setLevel(logging.ERROR)

from agents import create_agent
from utils import parse_arguments, extract_text_from_response
from logger import setup_logger

logger = setup_logger("app")

def run_interactive_mode(agent) -> None:
    """
    Runs the agent in an interactive CLI loop, maintaining conversation context via thread_id.
    
    Args:
        agent: The compiled LangGraph agent.
    """
    print("\n" + "="*50)
    print("Interactive Mode Started")
    print("Type 'exit' or 'quit' to stop.")
    print("="*50)
    # We use a fixed thread_id for the session to maintain memory
    config = {"configurable": {"thread_id": "session_1"}}
    
    while True:
        try:
            user_input = input("\n[You]: ")
            if user_input.lower() in ["exit", "quit"]:
                print("\nGoodbye!")
                logger.info("User exited interactive mode.")
                break
            
            if not user_input.strip():
                continue
                
            print("[Thinking...]")
            res = agent.invoke({"messages": [("human", user_input)]}, config)
            
            final_content = res["messages"][-1].content
            final_message = extract_text_from_response(final_content)
            print(f"\n[Agent Binod]:\n{final_message}")
            print("-" * 50)
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            logger.info("User interrupted the process.")
            break
        except Exception as e:
            logger.error(f"Error during interactive mode execution: {e}")
            print("\n[Error] The agent encountered an unexpected issue. Please check logs.")

def run_single_query(agent, query: str) -> None:
    """
    Runs the agent for a single query.
    
    Args:
        agent: The compiled LangGraph agent.
        query (str): The user's query.
    """
    print("\n" + "="*50)
    print(f"Query: {query}")
    print("-" * 50)
    print("[Thinking...]")
    config = {"configurable": {"thread_id": "single_query_1"}}
    
    try:
        res = agent.invoke({"messages": [("human", query)]}, config)
        final_content = res["messages"][-1].content
        final_message = extract_text_from_response(final_content)
        print(f"\n[Final Output]:\n{final_message}")
        print("="*50 + "\n")
    except Exception as e:
        logger.error(f"Error during single query execution: {e}")
        print("\n[Error] The agent encountered an unexpected issue. Please check logs.")

def main() -> None:
    """Main execution function."""
    logger.info("Starting AgentBinod Application...")
    args = parse_arguments()
    
    try:
        print("\nInitializing Agent Binod...")
        agent = create_agent()
        
        if args.interactive:
            run_interactive_mode(agent)
        else:
            run_single_query(agent, args.query)
            
    except Exception as e:
        logger.critical(f"Application crashed during startup: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
