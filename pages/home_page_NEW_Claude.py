"""
HomePage (SauceDemo) - Page Object Model
=========================================
URL: https://www.saucedemo.com  (the landing / login redirect page)

On SauceDemo, the "home page" that users land on BEFORE login is the
login page itself. After login they land on inventory.html.

This page object covers the pre-login landing experience:
- The public-facing page users see before they log in
- Acts as entry point for the test suite
- Navigation to login

For post-login interactions use: InventoryPage

Pattern:
1. Locators defined in __init__
2. Methods only for multi-step or complex actions
3. Direct locator access for simple single clicks
4. Getters return processed data
5. Validations return bool

Author: Your testing framework
Last updated: 2025
"""

from playwright.sync_api import Page, expect, Locator
from pages.base_page import BasePage
from config.config import Config
import logging

logger = logging.getLogger(__name__)


class HomePage(BasePage):
    """
    Page Object for SauceDemo Home / Landing Page.

    On SauceDemo the root URL shows the login form, so this page object
    wraps the pre-authentication landing experience and acts as the
    navigation entry-point for the full test suite.

    Usage:
        home_page = HomePage(page)
        home_page.navigate_to(home_page.base_page_url)
        home_page.go_to_login()
    """

    def __init__(self, page: Page):
        """
        Initialize HomePage with all locators.

        Args:
            page: Playwright Page instance
        """
        super().__init__(page)

        # ==================== PAGE LOCATORS ====================

        # Branding
        self.app_logo = page.locator(".login_logo")         # "Swag Labs"

        # Login form (visible on root URL)
        self.username_input   = page.locator('[data-test="username"]')
        self.password_input   = page.locator('[data-test="password"]')
        self.login_button     = page.locator('[data-test="login-button"]')
        self.error_message    = page.locator('[data-test="error"]')

        # Accepted usernames hint panel (bottom of login page)
        self.accepted_usernames_header = page.locator(".login_credentials_wrap")

        # ==================== PAGE STRUCTURE ====================
        self.login_container  = page.locator("div.login_container")
        self.login_wrapper    = page.locator("div#root")


    # ==================== PAGE URL ====================

    @property
    def home_page_url(self) -> str:
        """Return home page URL from config."""
        return Config.HOME_URL


    # ==================== NAVIGATION ACTIONS ====================

    def navigate_to_home(self):
        """Navigate to the home / landing page."""
        self.navigate_to(self.home_page_url)

    def go_to_login(self):
        """
        Navigate directly to the login page.
        On SauceDemo, home and login are the same URL.
        """
        self.navigate_to(Config.LOGIN_URL)


    # ==================== GETTERS ====================

    def get_logo_text(self) -> str:
        """Return logo text (should be 'Swag Labs')."""
        return self.get_text_safe(self.app_logo)

    def get_page_title(self) -> str:
        """Return browser tab title."""
        return self.page.title()


    # ==================== VALIDATIONS ====================

    def is_on_home_page(self) -> bool:
        """
        Check we are on the home / login page.

        Returns:
            True if login container is visible
        """
        return self.is_visible(self.login_container)

    def is_login_form_visible(self) -> bool:
        """
        Check all login form elements are visible.

        Returns:
            True if username, password and login button are all visible
        """
        return (
            self.is_visible(self.username_input) and
            self.is_visible(self.password_input) and
            self.is_visible(self.login_button)
        )

    def is_logo_displayed(self) -> bool:
        """Check the Swag Labs logo is displayed."""
        return self.is_visible(self.app_logo)


# ==================== USAGE EXAMPLES ====================
"""
# In tests/conftest.py
@pytest.fixture
def home_page_obj(page: Page) -> HomePage:
    home = HomePage(page)
    home.navigate_to_home()
    return home


# In test_home.py

def test_home_page_loads(home_page_obj: HomePage):
    assert home_page_obj.is_on_home_page(), "Home page not loaded"

def test_logo_displayed(home_page_obj: HomePage):
    assert home_page_obj.is_logo_displayed()
    assert home_page_obj.get_logo_text() == "Swag Labs"

def test_login_form_visible(home_page_obj: HomePage):
    assert home_page_obj.is_login_form_visible()

def test_navigate_to_login(home_page_obj: HomePage):
    home_page_obj.go_to_login()
    assert "saucedemo.com" in home_page_obj.get_current_url()
"""
