"""
Login Page Object Model
Handles all interactions with the login page

Run specific groups:
pytest -m smoke                  # Run only smoke tests
pytest -m validation             # Run only validation tests
pytest -m "not edge_case"        # Skip edge cases
"""

from playwright.sync_api import Page, expect, Locator
from pages.base_page import BasePage
from config.config import Config
from typing import Optional
import logging
import re

logger = logging.getLogger(__name__)

class LoginPage(BasePage):
    """
    Page Object for Login Page
    URL: Retrieved from Config.LOGIN_URL
    """
    
    def __init__(self, page: Page):
        """Initialize LoginPage with locators."""
        super().__init__(page)
        
        # ==================== LOCATORS ====================
        # Input fields
        self.username_input = page.locator("[data-test=\"username\"]")
        self.password_input = page.locator("[data-test=\"password\"]")
        
        # Buttons
        self.login_button = page.locator("[data-test=\"login-button\"]")
        
        # Messages
        self.error_message = page.locator("[data-test=\"error\"]")
        self.error_close_button = page.locator("[data-test=\"error-button\"]")
        
        # Page elements for validation
        self.login_logo = page.get_by_text("Swag Labs")
        self.login_container = page.locator("div.login_container")
    
    
    # ==================== PAGE URL ====================
    @property
    def login_page_url(self) -> str:
        """Return the login page URL from config"""
        return Config.LOGIN_URL
    
    
    
    # ==================== ACTIONS - METHODS ====================
    
    def enter_username(self, username: str):
        """Enter username in the username field"""
        self.username_input.fill(username)
    
    def enter_password(self, password: str):
        """Enter password in the password field"""
        self.password_input.fill(password)
    
    def click_login_button(self):
        """Click the login button"""
        self.login_button.click()
    
    def login(self, username: str, password: str):
        """
        Complete login action with username and password
        This is the main method used in most tests
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
    
    def login_with_valid_credentials(self):
        """
        Login using credentials from .env file (Config)
        Useful for quick authenticated access in tests
        """
        credentials = Config.get_valid_credentials()
        self.login(credentials["email"], credentials["password"])
    
    def navigate_to_login_page(self):
        """Navigate to the login page using URL from Config"""
        self.navigate_to(self.login_page_url)
    
    def clear_username(self):
        """Clear the username field"""
        self.username_input.clear()
    
    def clear_password(self):
        """Clear the password field"""
        self.password_input.clear()
    
    def close_error_message(self):
        """Click the X button to close error message"""
        self.error_close_button.click()
    
    
    # ==================== GETTERS ====================
    
    def get_error_message_text(self) -> str:
        """Get the text of the error message"""
        logger.info(f"Error message: {self.get_text(self.error_message)}")
        return self.get_text(self.error_message)
    
    def get_username_value(self) -> str:
        """Get the current value in username field"""
        return self.get_attribute(self.username_input, "value") or ""
    
    def get_password_value(self) -> str:
        """Get the current value in password field"""
        return self.get_attribute(self.password_input, "value") or ""
    
    
    # ==================== VALIDATIONS ====================
    
    def is_error_message_displayed(self) -> bool:
        """Check if error message is visible"""
        return self.is_visible(self.error_message)
    
    def is_login_button_enabled(self) -> bool:
        """Check if login button is enabled"""
        return self.is_enabled(self.login_button)
    
    def is_on_login_page(self) -> bool:
        """
        Verify we are on the login page
        Useful for assertions in tests
        """
        return self.is_visible(self.login_logo) and self.is_visible(self.login_container)
    
    def is_successfully_logged_in(self) -> bool:
        """
        Check if login was successful by verifying URL changed to inventory page
        Uses AFTER_LOGIN_URL from Config
        """
        return self.get_current_url() == Config.AFTER_LOGIN_URL
    
    def is_username_field_empty(self) -> bool:
        """Check if username field is empty"""
        return self.get_username_value() == ""
    
    def is_password_field_empty(self) -> bool:
        """Check if password field is empty"""
        return self.get_password_value() == ""


# ==================== USAGE EXAMPLES ====================
"""
Example usage in tests:

# Method 1: Using credentials from Config (.env file)
def test_valid_login_from_config(page):
    login_page = LoginPage(page)
    login_page.navigate_to_login_page()
    login_page.login_with_valid_credentials()
    assert login_page.is_successfully_logged_in()

# Method 2: Using custom credentials (for testing different users)
def test_locked_out_user(page):
    login_page = LoginPage(page)
    login_page.navigate_to_login_page()
    login_page.login("locked_out_user", "secret_sauce")
    assert login_page.is_error_message_displayed()
    assert "locked out" in login_page.get_error_message_text().lower()

# Method 3: Granular control for complex scenarios
def test_empty_fields(page):
    login_page = LoginPage(page)
    login_page.navigate_to_login_page()
    login_page.click_login_button()  # Click without entering credentials
    assert login_page.is_error_message_displayed()

# Using in conftest.py for authenticated fixture:
@pytest.fixture
def authenticated_page(page):
    login_page = LoginPage(page)
    login_page.navigate_to_login_page()
    login_page.login_with_valid_credentials()
    return page
"""