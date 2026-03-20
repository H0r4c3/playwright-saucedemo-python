"""
config.py  —  Project Configuration
=====================================
Location: config/config.py

Copy this to every new project and update the .env file.
Never hardcode credentials here — use .env instead.

Works with:
- conftest.py (root)      → infrastructure only, no imports from here
- tests/conftest.py       → fixtures use Config.VALID_USER, VALID_PASSWORD, etc.
- pages/base_page.py      → uses Config.BASE_URL
- pages/login_page.py     → uses Config.LOGIN_URL, Config.AFTER_LOGIN_URL,
                            Config.get_valid_credentials()

IMPORTANT:
- Required variables (URLs, credentials) → use require_env()
  → Fails immediately with a clear error if .env is not configured
  → Prevents silent test runs against wrong environments

- Optional variables (browser settings, timeouts) → use os.getenv() with defaults
  → These control behavior, not which server you test against
  → Safe to have sensible defaults
"""

import os
from dotenv import load_dotenv

# Load .env from project root
load_dotenv()


def require_env(name: str) -> str:
    """
    Get a required environment variable.

    Raises ValueError if the variable is not set in .env,
    preventing silent test runs against wrong environments.

    Args:
        name: The environment variable name

    Returns:
        The environment variable value as a string

    Raises:
        ValueError: If the variable is not set in .env

    Usage:
        BASE_URL = require_env("BASE_URL")
        VALID_USER = require_env("VALID_USER")
    """
    value = os.getenv(name)
    if value is None:
        raise ValueError(
            f"\n\n❌ Required environment variable '{name}' is not set.\n"
            f"   → Copy .env.example to .env and fill in the values.\n"
            f"   → Then run your tests again.\n"
        )
    return value


class Config:
    """
    Central configuration for all tests.

    Required variables are loaded with require_env() — tests fail immediately
    with a clear error if .env is missing or incomplete.

    Optional variables (browser behavior) use os.getenv() with safe defaults.

    Usage:
        from config.config import Config

        page.goto(Config.BASE_URL)
        login_page.login(Config.VALID_USER, Config.VALID_PASSWORD)
        creds = Config.get_valid_credentials()
    """

    # =========================================================
    # REQUIRED — URLs
    # Must be set in .env. No silent defaults.
    # =========================================================
    BASE_URL:        str = require_env("BASE_URL")
    HOME_URL:        str = BASE_URL
    LOGIN_URL:       str = BASE_URL                             # login IS the root on SauceDemo
    AFTER_LOGIN_URL: str = f"{BASE_URL}/inventory.html"
    INVENTORY_URL:   str = f"{BASE_URL}/inventory.html"
    CART_URL:        str = f"{BASE_URL}/cart.html"
    CHECKOUT_URL:    str = f"{BASE_URL}/checkout-step-one.html"

    # =========================================================
    # REQUIRED — User accounts
    # Must be set in .env. No silent defaults.
    # =========================================================
    VALID_USER:              str = require_env("VALID_USER")
    VALID_PASSWORD:          str = require_env("VALID_PASSWORD")

    LOCKED_OUT_USER:         str = require_env("LOCKED_OUT_USER")
    PROBLEM_USER:            str = require_env("PROBLEM_USER")
    PERFORMANCE_GLITCH_USER: str = require_env("PERFORMANCE_GLITCH_USER")
    ERROR_USER:              str = require_env("ERROR_USER")
    VISUAL_USER:             str = require_env("VISUAL_USER")
    INVALID_USER:            str = require_env("INVALID_USER")

    # =========================================================
    # OPTIONAL — Browser & execution settings
    # Safe to have defaults — these control behavior, not target server.
    # =========================================================
    HEADLESS: bool = os.getenv("HEADLESS", "false").lower() == "true"
    SLOW_MO:  int  = int(os.getenv("SLOW_MO", "0"))

    # =========================================================
    # OPTIONAL — Timeouts (milliseconds)
    # Safe to have defaults — tuning values, not environment config.
    # =========================================================
    DEFAULT_TIMEOUT:   int = int(os.getenv("DEFAULT_TIMEOUT",   "30000"))
    PAGE_LOAD_TIMEOUT: int = int(os.getenv("PAGE_LOAD_TIMEOUT", "60000"))
    ELEMENT_TIMEOUT:   int = int(os.getenv("ELEMENT_TIMEOUT",   "10000"))

    # =========================================================
    # OPTIONAL — Environment name
    # =========================================================
    ENV: str = os.getenv("ENV", "dev").lower()

    # =========================================================
    # HELPER METHODS
    # =========================================================

    @classmethod
    def get_valid_credentials(cls) -> dict:
        """
        Return standard user credentials as a dict.

        Returns both "email" and "username" keys for compatibility:
        - "email"    → used by login_page.login_with_valid_credentials()
        - "username" → used by authenticated_page fixture
        - "password" → used everywhere

        Usage:
            creds = Config.get_valid_credentials()
            login_page.login(creds["email"], creds["password"])
        """
        return {
            "email":    cls.VALID_USER,
            "username": cls.VALID_USER,
            "password": cls.VALID_PASSWORD,
        }

    @classmethod
    def is_ci(cls) -> bool:
        """True when running inside a CI/CD pipeline."""
        return os.getenv("CI", "false").lower() == "true"