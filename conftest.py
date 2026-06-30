"""
conftest.py  (project root)

Loaded by pytest FIRST, before any test collection or module imports.
Ensures environment variables from .env are available for all test modules.
"""
from dotenv import load_dotenv

load_dotenv()
