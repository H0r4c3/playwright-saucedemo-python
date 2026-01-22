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

    # Other users
    INVALID_USER = require_env("INVALID_USER")
    LOCKED_OUT_USER = require_env("LOCKED_OUT_USER")
    PROBLEM_USER = require_env("PROBLEM_USER")
    PERFORMANCE_GLITCH_USER = require_env("PERFORMANCE_GLITCH_USER")
    ERROR_USER = require_env("ERROR_USER")
    VISUAL_USER = require_env("VISUAL_USER")
    
    # Password (same for all users)
    PASSWORD = require_env("LOGIN_PASS")
    INVALID_PASSWORD = require_env("INVALID_PASSWORD")
    
    # Admin
    ADMIN_USERNAME = require_env("ADMIN_USERNAME")
    ADMIN_PASSWORD = require_env("ADMIN_PASSWORD")
    
    # Timeouts
    DEFAULT_TIMEOUT = int(os.getenv("TIMEOUT", 10000))

    #API_URL = require_env("API_URL")