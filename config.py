"""
config.py

Handles environment variable loading and validation.
Separating configuration from business logic adheres to the Single Responsibility Principle.
Note: load_dotenv() must be called BEFORE instantiating Config (done in app.py).
"""

import os
from typing import Optional

class Config:
    """Configuration class to hold and validate environment variables."""
    
    def __init__(self) -> None:
        """Reads and validates required environment variables from os.environ."""
        self.google_api_key = self._get_env("GOOGLE_API_KEY", required=True)
        self.serpapi_api_key = self._get_env("SERPAPI_API_KEY", required=True)
        
    def _get_env(self, key: str, required: bool = False) -> Optional[str]:
        """
        Retrieves an environment variable.
        
        Args:
            key (str): The environment variable key.
            required (bool): Whether the application should fail if not present.
            
        Returns:
            Optional[str]: The value of the environment variable.
            
        Raises:
            EnvironmentError: If a required variable is missing.
        """
        value = os.getenv(key)
        if required and not value:
            raise EnvironmentError(f"Missing required environment variable: {key}. Please check your .env file.")
        return value

# Global configuration instance
config = Config()
