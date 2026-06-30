from tools import GET_ALL_TOOLS

def test_tools_exported():
    """Test that the tools list is exported and contains the expected number of tools."""
    assert isinstance(GET_ALL_TOOLS, list)
    assert len(GET_ALL_TOOLS) == 4

def test_tools_have_names():
    """Test that all exported tools have a designated name attribute."""
    for tool in GET_ALL_TOOLS:
        assert hasattr(tool, "name")
        assert tool.name != ""
