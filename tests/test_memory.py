from memory import get_memory_saver
from langgraph.checkpoint.memory import MemorySaver

def test_get_memory_saver():
    """Test that the memory saver initializes correctly and returns a MemorySaver instance."""
    memory = get_memory_saver()
    assert isinstance(memory, MemorySaver)
