import pytest
import os
from unittest.mock import patch
from config import Config

def test_config_initialization(monkeypatch):
    """Test that Config loads correctly when environment variables are present."""
    monkeypatch.setenv("GOOGLE_API_KEY", "test_google_key")
    monkeypatch.setenv("SERPAPI_API_KEY", "test_serpapi_key")
    
    test_config = Config()
    assert test_config.google_api_key == "test_google_key"
    assert test_config.serpapi_api_key == "test_serpapi_key"

def test_config_missing_keys(monkeypatch):
    """Test that Config raises EnvironmentError when required keys are missing."""
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)
    monkeypatch.delenv("SERPAPI_API_KEY", raising=False)
    
    with pytest.raises(EnvironmentError):
        Config()
