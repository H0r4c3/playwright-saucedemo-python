# ========================================
# COMPONENT 5: Header
# ========================================

from playwright.sync_api import Page, expect

class Header:
    """
    Universal header/navigation component.
    
    Works for ANY site with header navigation.
    Just update locators, keep all methods.
    
    METHODS (keep these for every project):
    - click_logo()
    - navigate_to_category(name)
    - open_cart()
    - open_user_menu()
    - get_cart_count()
    - is_user_logged_in()
    - logout()
    """
    
    def __init__(self, page: Page):
        self.page = page
        
        # ===== UPDATE THESE LOCATORS PER PROJECT =====
        self.logo = page.locator('[data-test="nav-logo"]')
        self.cart_icon = page.locator('[data-test="nav-cart"]')
        self.cart_count_badge = page.locator('[data-test="cart-quantity"]')
        self.user_menu = page.locator('[data-test="nav-user-menu"]')
        self.login_link = page.locator('[data-test="nav-sign-in"]')
        self.logout_button = page.locator('[data-test="nav-sign-out"]')
        self.category_links = page.locator("nav a[href*='category']")
        # ============================================
    
    def click_logo(self):
        """Click logo to return home."""
        self.logo.click()
    
    def navigate_to_category(self, category_name: str):
        """Navigate to category by name."""
        self.page.get_by_role("link", name=category_name).click()
    
    def open_cart(self):
        """Click cart icon."""
        self.cart_icon.click()
    
    def open_user_menu(self):
        """Open user dropdown menu."""
        self.user_menu.click()
    
    def get_cart_count(self) -> int:
        """Get number of items in cart from badge."""
        count_text = self.cart_count_badge.inner_text()
        return int(count_text) if count_text else 0
    
    def is_user_logged_in(self) -> bool:
        """Check if user is logged in."""
        return self.logout_button.is_visible()
    
    def click_login(self):
        """Click login/sign in link."""
        self.login_link.click()
    
    def logout(self):
        """Click logout button."""
        self.open_user_menu()
        self.logout_button.click()
    
    def get_all_category_names(self) -> list[str]:
        """Get all category names from navigation."""
        return self.category_links.all_inner_texts()