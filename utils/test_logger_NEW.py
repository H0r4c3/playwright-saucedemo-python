"""
Test Logger - Professional Logging Utility
===========================================

🎯 PURPOSE:
Structured, readable logging for test automation with context and colors.

📋 FEATURES:
✅ Color-coded log levels
✅ Contextual logging (knows which page/test)
✅ Structured output
✅ Separates action, verification, error logs
✅ Easy to read in CI logs

Author: Professional QA Framework
Version: 2.0
"""

import logging
from typing import Optional
from datetime import datetime


# ANSI color codes for terminal output
class Colors:
    """Terminal color codes for log formatting"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


class TestLogger:
    """
    Professional logging class for test automation.
    
    Provides structured, color-coded logging with context.
    Each page object gets its own logger instance.
    
    Usage:
        class HomePage(BasePage):
            def __init__(self, page: Page):
                super().__init__(page)
                self.log = TestLogger("HomePage")
            
            def search(self, term):
                self.log.action(f"Searching for: {term}")
                # ... perform search
                self.log.verify("Search completed")
    """
    
    def __init__(self, context: str = "Test"):
        """
        Initialize logger with context.
        
        Args:
            context: Context name (usually page or class name)
        """
        self.context = context
        self.logger = logging.getLogger(context)
        
        # Set log level from environment or default to INFO
        import os
        log_level = os.getenv("LOG_LEVEL", "INFO").upper()
        self.logger.setLevel(getattr(logging, log_level, logging.INFO))
    
    def _format_message(self, emoji: str, level: str, message: str, 
                       color: str = Colors.END) -> str:
        """
        Format log message with emoji, level, context, and color.
        
        Args:
            emoji: Emoji for log type
            level: Log level name
            message: Log message
            color: ANSI color code
            
        Returns:
            Formatted log message
        """
        timestamp = datetime.now().strftime("%H:%M:%S")
        return (
            f"{color}{emoji} [{timestamp}] [{level:8}] "
            f"[{self.context:15}] {message}{Colors.END}"
        )
    
    def action(self, message: str):
        """
        Log an action being performed.
        
        Use for: clicks, fills, navigations, user actions
        
        Args:
            message: Action description
            
        Example:
            self.log.action("Clicking login button")
            self.log.action("Entering username: test_user")
        """
        formatted = self._format_message("🎬", "ACTION", message, Colors.CYAN)
        self.logger.info(formatted)
    
    def verify(self, message: str):
        """
        Log a verification/assertion.
        
        Use for: successful checks, validations
        
        Args:
            message: Verification description
            
        Example:
            self.log.verify("Login successful")
            self.log.verify("Product added to cart")
        """
        formatted = self._format_message("✅", "VERIFY", message, Colors.GREEN)
        self.logger.info(formatted)
    
    def step(self, message: str):
        """
        Log a test step.
        
        Use for: major steps in test flow
        
        Args:
            message: Step description
            
        Example:
            self.log.step("Step 1: Navigate to login page")
            self.log.step("Step 2: Enter credentials")
        """
        formatted = self._format_message("📍", "STEP", message, Colors.BLUE)
        self.logger.info(formatted)
    
    def debug(self, message: str):
        """
        Log debug information.
        
        Use for: detailed debugging info, variable values
        
        Args:
            message: Debug message
            
        Example:
            self.log.debug(f"Product count: {count}")
            self.log.debug(f"URL: {current_url}")
        """
        formatted = self._format_message("🔍", "DEBUG", message, Colors.END)
        self.logger.debug(formatted)
    
    def info(self, message: str):
        """
        Log general information.
        
        Use for: general information, status updates
        
        Args:
            message: Info message
            
        Example:
            self.log.info("Starting checkout process")
            self.log.info("Test data loaded")
        """
        formatted = self._format_message("ℹ️ ", "INFO", message, Colors.END)
        self.logger.info(formatted)
    
    def warning(self, message: str):
        """
        Log a warning.
        
        Use for: unexpected but non-critical situations
        
        Args:
            message: Warning message
            
        Example:
            self.log.warning("Using hard wait - should be avoided")
            self.log.warning("Element not found, retrying")
        """
        formatted = self._format_message("⚠️ ", "WARNING", message, Colors.YELLOW)
        self.logger.warning(formatted)
    
    def error(self, message: str):
        """
        Log an error.
        
        Use for: errors, failures, exceptions
        
        Args:
            message: Error message
            
        Example:
            self.log.error("Login failed")
            self.log.error(f"Element not found: {locator}")
        """
        formatted = self._format_message("❌", "ERROR", message, Colors.RED)
        self.logger.error(formatted)
    
    def critical(self, message: str):
        """
        Log a critical error.
        
        Use for: critical failures, test-stopping errors
        
        Args:
            message: Critical error message
            
        Example:
            self.log.critical("Database connection failed")
            self.log.critical("Configuration file missing")
        """
        formatted = self._format_message("🚨", "CRITICAL", message, Colors.RED + Colors.BOLD)
        self.logger.critical(formatted)
    
    def separator(self, char: str = "=", length: int = 60):
        """
        Log a visual separator line.
        
        Use for: separating test sections
        
        Args:
            char: Character to use for separator
            length: Length of separator line
            
        Example:
            self.log.separator()
            self.log.separator("─")
        """
        line = char * length
        self.logger.info(line)
    
    def test_start(self, test_name: str):
        """
        Log test start.
        
        Args:
            test_name: Name of the test
            
        Example:
            self.log.test_start("test_login_valid_credentials")
        """
        self.separator()
        formatted = self._format_message(
            "🚀", "TEST START", test_name, Colors.BLUE + Colors.BOLD
        )
        self.logger.info(formatted)
        self.separator()
    
    def test_end(self, test_name: str, status: str = "PASS"):
        """
        Log test end.
        
        Args:
            test_name: Name of the test
            status: Test status (PASS/FAIL)
            
        Example:
            self.log.test_end("test_login_valid_credentials", "PASS")
        """
        color = Colors.GREEN if status == "PASS" else Colors.RED
        emoji = "✅" if status == "PASS" else "❌"
        
        self.separator()
        formatted = self._format_message(
            emoji, "TEST END", f"{test_name} - {status}", color + Colors.BOLD
        )
        self.logger.info(formatted)
        self.separator()


# ═══════════════════════════════════════════════════════════
# 🔧 LOGGING CONFIGURATION
# ═══════════════════════════════════════════════════════════

def configure_logging(log_file: str = "test_automation.log", 
                     console_level: str = "INFO",
                     file_level: str = "DEBUG"):
    """
    Configure logging for entire test suite.
    
    Call this once in conftest.py to set up logging.
    
    Args:
        log_file: Path to log file
        console_level: Log level for console output
        file_level: Log level for file output
        
    Example:
        # In conftest.py
        configure_logging(
            log_file="test-results/test.log",
            console_level="INFO",
            file_level="DEBUG"
        )
    """
    import os
    
    # Create logs directory if it doesn't exist
    os.makedirs(os.path.dirname(log_file) if os.path.dirname(log_file) else ".", exist_ok=True)
    
    # Root logger configuration
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.DEBUG)
    
    # Clear any existing handlers
    root_logger.handlers.clear()
    
    # Console handler (colored output)
    console_handler = logging.StreamHandler()
    console_handler.setLevel(getattr(logging, console_level))
    console_handler.setFormatter(logging.Formatter('%(message)s'))
    root_logger.addHandler(console_handler)
    
    # File handler (detailed output)
    file_handler = logging.FileHandler(log_file, mode='a')
    file_handler.setLevel(getattr(logging, file_level))
    file_formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    file_handler.setFormatter(file_formatter)
    root_logger.addHandler(file_handler)


# ═══════════════════════════════════════════════════════════
# 📚 USAGE EXAMPLES
# ═══════════════════════════════════════════════════════════

"""
EXAMPLE 1: Using in Page Objects
---------------------------------

from utils.test_logger import TestLogger
from pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.log = TestLogger("LoginPage")
    
    def login(self, username: str, password: str):
        self.log.action(f"Logging in as: {username}")
        
        self.log.step("Entering username")
        self.username_input.fill(username)
        
        self.log.step("Entering password")
        self.password_input.fill(password)
        
        self.log.step("Clicking login button")
        self.login_button.click()
        
        self.log.verify("Login completed")


EXAMPLE 2: Using in Tests
--------------------------

from utils.test_logger import TestLogger


def test_search_returns_results(home_page):
    log = TestLogger("TestSearch")
    
    log.test_start("test_search_returns_results")
    
    log.step("Performing search")
    home_page.search_for("laptop")
    
    log.step("Verifying results")
    count = home_page.get_product_count()
    log.debug(f"Found {count} products")
    
    assert count > 0
    log.verify("Search returned results")
    
    log.test_end("test_search_returns_results", "PASS")


EXAMPLE 3: Configure in conftest.py
------------------------------------

# conftest.py
import pytest
from utils.test_logger import configure_logging


@pytest.fixture(scope="session", autouse=True)
def setup_logging():
    '''Configure logging for all tests'''
    configure_logging(
        log_file="test-results/test_execution.log",
        console_level="INFO",  # INFO for tests, DEBUG for dev
        file_level="DEBUG"     # Keep detailed logs in file
    )


EXAMPLE OUTPUT (Console):
-------------------------

🎬 [14:32:15] [ACTION  ] [HomePage       ] Searching for: laptop
🔍 [14:32:15] [DEBUG   ] [HomePage       ] Search term: laptop
✅ [14:32:16] [VERIFY  ] [HomePage       ] Search completed
📍 [14:32:16] [STEP    ] [TestSearch    ] Verifying results
🔍 [14:32:16] [DEBUG   ] [TestSearch    ] Found 24 products
✅ [14:32:16] [VERIFY  ] [TestSearch    ] Search returned results


EXAMPLE OUTPUT (File):
----------------------

2025-02-16 14:32:15 - HomePage - INFO - ACTION: Searching for: laptop
2025-02-16 14:32:15 - HomePage - DEBUG - DEBUG: Search term: laptop
2025-02-16 14:32:16 - HomePage - INFO - VERIFY: Search completed
2025-02-16 14:32:16 - TestSearch - INFO - STEP: Verifying results
2025-02-16 14:32:16 - TestSearch - DEBUG - DEBUG: Found 24 products
2025-02-16 14:32:16 - TestSearch - INFO - VERIFY: Search returned results


LOG LEVEL GUIDE:
----------------

DEBUG    - Detailed debugging info (variable values, intermediate states)
INFO     - General information (test progress, status updates)
WARNING  - Unexpected situations (using workarounds, retries)
ERROR    - Errors that don't stop test (handled exceptions)
CRITICAL - Fatal errors (test-stopping issues)

ACTION   - User actions (clicks, fills, navigations)
VERIFY   - Assertions and verifications
STEP     - Major test steps
"""