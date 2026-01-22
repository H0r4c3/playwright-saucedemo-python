from playwright.sync_api import Page, Locator
from pages.base_page import BasePage
from config.config import Config


class LoginPage(BasePage):
    """
    LoginPage – reusable for any project with authentication.
    """

    def __init__(self, page: Page):
        super().__init__(page)

        # ===== Locators =====
        self.username_input: Locator = page.locator('[data-test="username"]')
        self.password_input: Locator = page.locator('[data-test="password"]')
        self.login_button: Locator = page.locator('[data-test="login-button"]')
        self.error_message: Locator = page.locator('[data-test="error"]')

    # ===== Navigation =====

    def open(self):
        """Open login page."""
        self.navigate_to(Config.LOGIN_URL)

    # ===== Actions =====

    def login(self, username: str, password: str):
        """
        Perform login with provided credentials.
        """
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def login_with_valid_user(self):
        """
        Login using valid credentials from .env
        """
        creds = Config.get_valid_credentials()
        self.login(creds["email"], creds["password"])

    # ===== State checks (NO assertions here) =====

    def is_error_displayed(self) -> bool:
        return self.error_message.is_visible()

    def get_error_text(self) -> str:
        return self.error_message.inner_text()

    def is_login_button_enabled(self) -> bool:
        return self.login_button.is_enabled()
