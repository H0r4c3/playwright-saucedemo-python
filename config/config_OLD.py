import os
from dotenv import load_dotenv
from typing import Final

load_dotenv()  # Load .env

def require_env(name: str) -> str: 
    '''
    This method is helping avoid the error with str or None
    '''
    value = os.getenv(name) 
    if value is None: raise ValueError(f"{name} is not set in .env") 
    
    return value

class Config:
    # Base URL from .env
    #BASE_URL = os.getenv("BASE_URL")
    BASE_URL = require_env("BASE_URL")
    
    if not BASE_URL:
        raise RuntimeError("BASE_URL is not set in .env")

    # Explicit URLs from .env
    LOGIN_URL = require_env("LOGIN_URL")
    AFTER_LOGIN_URL = require_env("AFTER_LOGIN_URL")

    # Credentials
    @staticmethod
    def get_valid_credentials():
        return {
            "email": require_env("LOGIN_USER"),
            "password": require_env("LOGIN_PASS")
        }

    # Timeouts
    DEFAULT_TIMEOUT = int(os.getenv("TIMEOUT", 10000))
    
    #ADMIN_USERNAME = require_env("ADMIN_USERNAME")
    #ADMIN_PASSWORD = require_env("ADMIN_PASSWORD")

    #API_URL = require_env("API_URL")