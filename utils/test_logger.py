# utils/test_logger.py

import logging

class TestLogger:
    """
    Custom logger for test automation with emojis
    
    Usage:
        log = TestLogger(__name__)
        log.step("Starting test")
        log.action("Click button")
        log.verify("Button clicked successfully")
    """
    
    def __init__(self, name: str = __name__):
        self.logger = logging.getLogger(name)
    
    def step(self, message: str):
        """Log a test step"""
        self.logger.info(f"🔹 STEP: {message}")
    
    def action(self, message: str):
        """Log a user action"""
        self.logger.info(f"👉 ACTION: {message}")
    
    def verify(self, message: str):
        """Log a verification/assertion"""
        self.logger.info(f"✓ VERIFY: {message}")
    
    def error(self, message: str):
        """Log an error"""
        self.logger.error(f"❌ ERROR: {message}")
    
    def warning(self, message: str):
        """Log a warning"""
        self.logger.warning(f"⚠️  WARNING: {message}")
    
    def debug(self, message: str):
        """Log debug information"""
        self.logger.debug(f"🐛 DEBUG: {message}")
    
    def info(self, message: str):
        """Log general information"""
        self.logger.info(f"ℹ️  INFO: {message}")
        
        
'''
Example of using these log methods:

# pages/base_page.py

from playwright.sync_api import Page, Locator, expect
from utils.test_logger import TestLogger

class BasePage:
    """Base class for all page objects"""
    
    def __init__(self, page: Page):
        self.page = page
        self.timeout = 30000
        self.log = TestLogger(self.__class__.__name__)  # ✅ Logger with class name
    
    def navigate_to(self, url: str):
        """Navigate to a specific URL"""
        self.log.action(f"Navigating to: {url}")
        self.page.goto(url)
        self.wait_for_page_load()
        self.log.verify("Page loaded successfully")
    
    def wait_for_element(self, locator: Locator, timeout: Optional[int] = None):
        """Wait for element to be visible"""
        timeout = timeout or self.timeout
        self.log.step("Waiting for element to be visible")
        expect(locator).to_be_visible(timeout=timeout)
        self.log.verify("Element is visible")
    
    def get_text_safe(self, locator: Locator) -> str:
        """Safely get text content from locator"""
        self.log.action("Getting text from element")
        text = (locator.text_content() or "").strip()
        self.log.debug(f"Retrieved text: '{text}'")
        return text
'''