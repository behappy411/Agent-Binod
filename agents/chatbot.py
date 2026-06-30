"""
chatbot.py

Assembles the components (LLM, Memory, Tools, Prompts) into the final LangGraph ReAct Agent.
"""

from langgraph.prebuilt import create_react_agent
from langchain_core.messages import SystemMessage

from llms import get_gemini_llm
from memory import get_memory_saver
from tools import GET_ALL_TOOLS
from prompts import SYSTEM_PROMPT
from logger import setup_logger

logger = setup_logger(__name__)

def create_agent():
    """
    Constructs the conversational agent by linking the LLM, Tools, Memory, and System Prompts.
    
    Returns:
        CompiledGraph: The executable LangGraph ReAct agent.
    """
    logger.info("Assembling AgentBinod components...")
    
    llm = get_gemini_llm()
    memory = get_memory_saver()
    
    try:
        agent = create_react_agent(
            model=llm,
            tools=GET_ALL_TOOLS,
            checkpointer=memory,
            prompt=SYSTEM_PROMPT
        )
        logger.info("Agent created successfully.")
        return agent
    except Exception as e:
        logger.error(f"Failed to compile agent: {e}")
        raise
