"""
HomePage - Universal Template for ALL E-commerce Projects
==========================================================

Copy this structure to every new e-commerce project.
Update ONLY the locators, keep the pattern.

Pattern:
1. Store Locator objects (not strings)
2. Group locators by section (Header, Search, Products, etc.)
3. Create methods ONLY for multi-step or complex actions
4. Use direct locator access for simple clicks

Author: Your testing framework
Last updated: 2025
"""

from playwright.sync_api import Page, expect, Locator
from pages.base_page import BasePage
from typing import Optional
import logging
import re

logger = logging.getLogger(__name__)


class HomePage(BasePage):
    """
    HomePage object for e-commerce sites.
    
    Inherits common functionality from BasePage.
    Defines locators and actions specific to home page.
    
    Usage:
        home_page = HomePage(page)
        home_page.search_for_product("hammer")
        home_page.signin_link.click()
    """
    
    def __init__(self, page: Page):
        """
        Initialize HomePage.
        
        Args:
            page: Playwright Page instance
        """
        super().__init__(page)
        
        # ========================================
        # HEADER / NAVIGATION LOCATORS
        # ========================================
        
        self.logo = page.locator('[data-test="nav-logo"]')
        self.signin_link = page.locator('[data-test="nav-sign-in"]')
        #self.register_link = page.locator('[data-test="nav-register"]')
        self.register_link = page.locator('[data-test=\"register-link\"]')
        self.cart_icon = page.locator('[data-test="nav-cart"]')
        #self.add_to_cart = page.locator("[data-test=\"add-to-cart\"]")
        self.cart_count_badge = page.locator('[data-test="cart-quantity"]')
        self.user_menu = page.locator('[data-test="nav-user-menu"]')
        self.active_page_number = page.locator("li.page-item.active a[role='button']")
        
        # ========================================
        # SORTING & PAGINATION LOCATORS
        # ========================================
        
        self.sort_dropdown = page.locator('[data-test="sort"]')
        self.pagination = page.locator(".pagination")
        self.next_page_button = page.locator('[aria-label="Next"]')
        self.prev_page_button = page.locator('[aria-label="Previous"]')
        
        # ========================================
        # PRICE RANGE LOCATORS
        # ========================================
        
        self.slider_min = page.get_by_role("slider", name="ngx-slider") # both sliders!?!?!?!
        self.slider_max = page.get_by_role("slider", name="ngx-slider-max")
        self.slider_text_1 = page.locator("#filters").get_by_text("1")
        self.slider_text_200 = page.get_by_text("200").nth(1)
        
        # ========================================
        # SEARCH BAR LOCATORS
        # ========================================
        
        self.search_input = page.locator('[data-test="search-query"]')
        self.search_submit_button = page.locator('[data-test="search-submit"]')
        self.search_reset_button = page.locator('[data-test="search-reset"]')
        self.search_suggestions = page.locator('[data-test="search-suggestions"]')
        self.search_term = page.locator("[data-test=\"search-term\"]")
        
        # ========================================
        # FILTER SIDEBAR LOCATORS
        # ========================================
        
        self.category_checkboxes = page.locator("input[name='category_id']")
        self.brand_checkboxes = page.locator("input[name='brand_id']")
        self.price_min_input = page.locator('[data-test="price-min"]')
        self.price_max_input = page.locator('[data-test="price-max"]')
        self.price_apply_button = page.locator('[data-test="price-apply"]')
        self.reset_filters_button = page.locator('[data-test="reset-filters"]')
        
        # ========================================
        # PRODUCT GRID LOCATORS
        # ========================================
        
        self.products_container = page.locator("div.col-md-9")
        self.product_cards = page.locator("a.card[href^='/product/']")
        self.first_product = page.locator("a.card[href^='/product/']").first
        self.product_names = page.locator('[data-test="product-name"]')
        self.product_prices = page.locator('[data-test="product-price"]')
        self.product_images = page.locator('[data-test="product-image"]')
        self.no_results_message = page.locator('[data-test="no-results"]')
        self.add_to_cart_button = page.locator('[data-test="add-to-cart"]')
        self.product_in_cart = page.locator("span[data-test='product-title']")
        
        
        # ========================================
        # FOOTER LOCATORS
        # ========================================
        
        self.footer = page.locator("app-footer")
        self.footer_privacy_link = page.locator("footer a[href*='privacy']")
        self.footer_terms_link = page.locator("footer a[href*='terms']")
        self.footer_contact_link = page.locator("footer a[href*='contact']")
        
        # ========================================
        # PAGE STRUCTURE LOCATORS
        # ========================================
        
        self.navbar = page.locator("nav.navbar")
        self.hero_section = page.locator(".hero-section")
    
    
    # METHODS:
    
    
    # ========================================
    # SORTING METHODS
    # ========================================
    
    def sort_by_option(self, option_value: str):
        """
        Sort products by value.
        
        Args:
            option_value: Sort option value (e.g., "price,asc")
        """
        self.sort_dropdown.select_option(option_value)
        
        # WAIT
        self.wait_for_content_loaded()
    
    def sort_by_label(self, label: str):
        """
        Sort products by label text.
        
        Args:
            label: Sort option label (e.g., "Price (High - Low)")
        """
        self.sort_dropdown.select_option(label=label)
        logger.info(f"Sort product by label <{label}>")
        
        # WAIT
        self.wait_for_content_loaded()
    
    # ========================================
    # PRICE RANGE METHOD
    # ========================================
    
    #def drag_the_slider(self, slider_min: int, slider_max: int):
    #    pass
    
    def set_price_range(self, min_price, max_price):
        """Set price range filter."""
        if min_price is not None:
            self.slider_min = min_price
        if max_price is not None:
            self.slider_max = max_price
    
    # ========================================
    # SEARCH METHODS
    # Create methods for multi-step actions
    # ========================================
    
    def search_for_product(self, product_name: str):
        """
        Search for a product.
        
        Multi-step action: fill input + click button.
        Worth creating a method.
        
        Args:
            product_name: Name of product to search for
        """
        self.search_input.fill(product_name)
        self.search_submit_button.click()
        logger.info(f"Searching for product: {product_name}")
        
        # WAIT
        self.wait_for_content_loaded()
    
    def reset_search(self):
        """
        Reset/clear search filters.
        
        Semantic action - worth having a method.
        """
        self.search_reset_button.click()
        logger.info(f"Reset/clear searching")
        
        # WAIT
        self.wait_for_content_loaded()
    
    def search_and_wait(self, product_name: str):
        """
        Search and wait for results to load.
        
        Adds waiting logic - worth having a method.
        
        Args:
            product_name: Name of product to search for
        """
        self.search_for_product(product_name)
        self.wait_for_page_load()
    
    # ========================================
    # FILTER METHODS
    # Dynamic methods that take parameters
    # ========================================
    
    def filter_by_category(self, category_name: str):
        """
        Apply category filter by name.
        
        Args:
            category_name: Category name (e.g., "Hand Tools")
        """
        self.page.get_by_role("checkbox", name=category_name).check()
        logger.info(f"Filter by category <{category_name}> checkbox checked")
        
        # WAIT
        self.wait_for_content_loaded()
    
    def unfilter_by_category(self, category_name: str):
        """
        Remove category filter by name.
        
        Args:
            category_name: Category name (e.g., "Hand Tools")
        """
        self.page.get_by_role("checkbox", name=category_name).uncheck()
        logger.info(f"Filter by category <{category_name}> checkbox unchecked")
        
        # WAIT
        self.wait_for_content_loaded()
    
    def is_category_filtered(self, category_name: str) -> bool:
        """
        Check if category is currently filtered.
        
        Args:
            category_name: Category name to check
            
        Returns:
            True if filtered, False otherwise
        """
        return self.page.get_by_role("checkbox", name=category_name).is_checked()
    
    def filter_by_brand_index(self, brand_index: int):
        """
        Apply brand filter by position.
        
        Use when you don't know brand names.
        
        Args:
            brand_index: Position of brand (0-based)
        """
        self.brand_checkboxes.nth(brand_index).check()
        
        # WAIT
        self.wait_for_content_loaded()
    
    def filter_by_price_range(self, min_price: Optional[float] = None, max_price: Optional[float] = None):
        """
        Filter products by price range.
        
        Multi-step action - worth having a method.
        
        Args:
            min_price: Minimum price (optional)
            max_price: Maximum price (optional)
        """
        if min_price is not None:
            self.price_min_input.fill(str(min_price))
        if max_price is not None:
            self.price_max_input.fill(str(max_price))
        self.price_apply_button.click()
        
        # WAIT
        self.wait_for_content_loaded()
    
    def reset_all_filters(self):
        """
        Reset all filters to default.
        
        Click reset button if available.
        """
        self.reset_filters_button.click()
        
        # WAIT
        self.wait_for_content_loaded()
    
    
    # ========================================
    # PAGINATION METHODS
    # ========================================
    
    def go_to_page(self, page_number: int):
        """
        Navigate to specific page number.
        
        Args:
            page_number: Page number to navigate to
        """
        self.page.locator(f'[aria-label="Page-{page_number}"]').click()
        
        # WAIT
        self.wait_for_content_loaded()
    
    def go_to_next_page(self):
        """Go to next page of results."""
        self.next_page_button.click()
        
        # WAIT
        self.wait_for_content_loaded()
    
    def go_to_previous_page(self):
        """Go to previous page of results."""
        self.prev_page_button.click()
        
        # WAIT
        self.wait_for_content_loaded()
    
    # ========================================
    # GETTER METHODS
    # Return processed data
    # ========================================
    
    def click_first_product(self):
        """Click the first product."""
        self.product_cards.first.click()
    
    def get_product_count(self) -> int:
        """
        Get number of visible products.
        
        Returns:
            Number of product cards on page
        """
        return self.get_element_count(self.product_cards)
    
    def get_all_product_names(self) -> list[str]:
        """
        Get all visible product names.
        
        Returns:
            List of product names
        """
        all_product_names = self.product_names.all_inner_texts()
        logger.info(f"Get all visible product names: {all_product_names}")
        return all_product_names
    
    def get_all_product_prices(self) -> list[float]:
        """
        Get all visible product prices as floats.
        
        Processes price strings to remove currency symbols.
        
        Returns:
            List of prices as floats
        """
        price_texts = self.product_prices.all_inner_texts()
        list_of_product_prices = [float(p.replace("$", "").replace(",", "").strip()) for p in price_texts]
        logger.info(f"This is the list_of_product_prices: {list_of_product_prices}")
        return list_of_product_prices
    
    def get_cart_count(self) -> int:
        """
        Get number of items in cart from badge.
        
        Returns:
            Number of items in cart
        """
        count_text = self.cart_count_badge.inner_text()
        return int(count_text) if count_text else 0
    
    def wait_for_products_to_load(self, expected_count: int = 9):
        """
        Wait for products to load.
        
        PRO approach: Uses Playwright's smart waiting.
        
        Args:
            expected_count: Expected number of products (default: 9)
        """
        expect(self.product_cards).to_have_count(expected_count, timeout=10000)
    
    # ========================================
    # VERIFICATION METHODS
    # Complex checks
    # ========================================
    
    def is_products_sorted_by_price_ascending(self) -> bool:
        """
        Verify products are sorted by price (low to high).
        
        Returns:
            True if sorted correctly, False otherwise
        """
        prices = self.get_all_product_prices()
        return prices == sorted(prices)
    
    def is_products_sorted_by_price_descending(self) -> bool:
        """
        Verify products are sorted by price (high to low).
        
        Returns:
            True if sorted correctly, False otherwise
        """
        prices = self.get_all_product_prices()
        return prices == sorted(prices, reverse=True)
    
    def is_products_sorted_by_name_ascending(self) -> bool:
        """
        Verify products are sorted by name (A-Z).
        
        Returns:
            True if sorted correctly, False otherwise
        """
        names = self.get_all_product_names()
        return names == sorted(names)


# ========================================
# USAGE EXAMPLES
# ========================================

"""
Example tests using HomePage:

from playwright.sync_api import Page, expect
from pages.home_page import HomePage
import pytest


@pytest.fixture
def home_page_obj(page: Page) -> HomePage:
    page.goto("https://your-site.com")
    return HomePage(page)


def test_search_for_product(home_page_obj: HomePage):
    # Multi-step action - use method
    home_page_obj.search_for_product("hammer")
    
    # Assertion - use BasePage method
    home_page_obj.assert_url_contains("q=hammer")
    
    # Getter - use method
    assert home_page_obj.get_product_count() > 0


def test_navigate_to_signin(home_page_obj: HomePage):
    # Simple click - use locator directly
    home_page_obj.signin_link.click()
    
    # Assertion - use BasePage method
    home_page_obj.assert_url_contains("/auth/login")


def test_filter_and_sort(home_page_obj: HomePage):
    # Complex actions - use methods
    home_page_obj.filter_by_category("Hand Tools")
    home_page_obj.filter_by_price_range(min_price=10, max_price=50)
    home_page_obj.sort_by_label("Price (Low - High)")
    
    # Verification - use method
    assert home_page_obj.is_products_sorted_by_price_ascending()


def test_add_to_cart(home_page_obj: HomePage):
    # Simple clicks - use locators directly
    home_page_obj.first_product.click()
    
    # On product detail page
    home_page_obj.page.locator('[data-test="add-to-cart"]').click()
    
    # Go back and verify cart
    home_page_obj.go_back()
    assert home_page_obj.get_cart_count() == 1
"""