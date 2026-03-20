import os
from dotenv import load_dotenv
from typing import Final

load_dotenv()  # Load .env

def require_env(name: str) -> str: 
    '''
    This method is helping avoid the error with str or None
    '''
    value = os.getenv(name) 
    if value is None: 
        raise ValueError(f"{name} is not set in .env") 
    
    return value

class Config:
    # Base URL from .env
    #BASE_URL = os.getenv("BASE_URL")
    BASE_URL = require_env("BASE_URL")
    if not BASE_URL:
        raise RuntimeError("BASE_URL is not set in .env")
    
    API_BASE_URL = require_env("API_BASE_URL")
    API_URL = require_env("API_URL")

    # Explicit URLs from .env
    LOGIN_URL = require_env("LOGIN_URL")
    AFTER_LOGIN_URL = require_env("AFTER_LOGIN_URL")

    # Credentials
    @staticmethod
    def get_valid_credentials():
        return {
            "email": require_env("VALID_USER"),
            "password": require_env("VALID_PASSWORD")
        }

    # Other users
    VALID_USER = require_env("VALID_USER")
    INVALID_USER = require_env("INVALID_USER")
    LOCKED_OUT_USER = require_env("LOCKED_OUT_USER")
    PROBLEM_USER = require_env("PROBLEM_USER")
    PERFORMANCE_GLITCH_USER = require_env("PERFORMANCE_GLITCH_USER")
    ERROR_USER = require_env("ERROR_USER")
    VISUAL_USER = require_env("VISUAL_USER")
    
    # Password (same for all users)
    VALID_PASSWORD = require_env("VALID_PASSWORD")
    INVALID_PASSWORD = require_env("INVALID_PASSWORD")
    
    # Admin
    ADMIN_USERNAME = require_env("ADMIN_USERNAME")
    ADMIN_PASSWORD = require_env("ADMIN_PASSWORD")
    
    # API
    API_USERNAME = require_env("API_USERNAME")
    API_PASSWORD = require_env("API_PASSWORD")
    
    # Timeouts
    DEFAULT_TIMEOUT = int(os.getenv("TIMEOUT", 10000))
    
    HEADLESS: bool = os.getenv("HEADLESS", "false").lower() == "true"
    # Slow motion (milliseconds between actions - for debugging)
    SLOW_MO:  int  = int(os.getenv("SLOW_MO", "500"))  # ← Change default to 500
    
    '''
    Here's the order of precedence (highest to lowest):
    1. conftest.py browser fixture        ← HIGHEST (overrides everything)
    Who uses this: YOUR tests use this custom browser fixture instead of the default one from pytest-playwright.
    What happens:
    ✅ This OVERRIDES the pytest.ini settings completely
    Your tests get: headless=False, slow_mo=500 (from the fixture)
    pytest.ini --headed --slowmo=500 is IGNORED because you're not using the default browser fixture
    
    2. pytest.ini --headed --slowmo=500   ← MIDDLE (only if no fixture)
    Who uses this: The pytest-playwright plugin uses these when creating the default page fixture.
    When it works:
    ✅ When you use page fixture directly in tests
    ❌ NOT when you have a custom browser fixture (see up, conftest.py)
    
    3. config.py SLOW_MO                  ← LOWEST (never used by Playwright)
    
    '''
    
    '''
    @classmethod
    def get_api_headers(cls, include_auth=True):
        """Get default API headers"""
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
        
        if include_auth and cls.API_TOKEN:
            headers["Authorization"] = f"Bearer {cls.API_TOKEN}"
        
        return headers
    '''