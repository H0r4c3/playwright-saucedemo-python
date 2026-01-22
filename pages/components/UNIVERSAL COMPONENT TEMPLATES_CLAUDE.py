"""
UNIVERSAL COMPONENT TEMPLATES
=============================
Copy these to ANY e-commerce project.
Just update the locators, keep the methods.

Each component is a COMPLETE template with ALL common functionality.

✅ 5 Universal Component Templates

SearchBar - 10 methods (search_for, reset, clear_search, etc.)
ProductGrid - 17 methods (sort, filter, get prices, verify sorting, etc.)
Filters - 12 methods (filter by category/brand, price range, reset, etc.)
Pagination - 8 methods (navigate pages, check position, etc.)
Header - 9 methods (navigation, cart, login/logout, etc.)

📋 How to Use These Templates
For EVERY new e-commerce project:

Copy the entire component file
Update ONLY the locators (the lines marked # ===== UPDATE THESE =====)
Keep ALL the methods - they work universally
Start testing immediately
"""

from playwright.sync_api import Page, Locator
from typing import Optional


# ========================================
# COMPONENT 1: SearchBar
# ========================================

class SearchBar:
    """
    Universal search bar component.
    
    Works for ANY site with search functionality.
    Just update locators, keep all methods.
    
    METHODS (keep these for every project):
    - search_for(term)
    - clear_search()
    - reset()
    - get_search_term()
    - is_search_empty()
    - search_and_wait()
    """
    
    def __init__(self, page: Page):
        self.page = page
        
        # ===== UPDATE THESE LOCATORS PER PROJECT =====
        self.search_input = page.locator('[data-test="search-query"]')
        self.search_button = page.locator('[data-test="search-submit"]')
        self.search_reset = page.locator('[data-test="search-reset"]')
        self.search_suggestions = page.locator('[data-test="search-suggestions"]')
        # ============================================
    
    def search_for(self, term: str):
        """Perform a search."""
        self.search_input.fill(term)
        self.search_button.click()
    
    def clear_search(self):
        """Clear the search input field."""
        self.search_input.clear()
    
    def reset(self):
        """Click reset/clear button to restore default results."""
        self.search_reset.click()
    
    def get_search_term(self) -> str:
        """Get current value in search input."""
        return self.search_input.input_value()
    
    def is_search_empty(self) -> bool:
        """Check if search input is empty."""
        return self.get_search_term() == ""
    
    def search_and_wait(self, term: str, timeout: int = 5000):
        """Search and wait for results to load."""
        self.search_for(term)
        self.page.wait_for_load_state("networkidle", timeout=timeout)
    
    def type_search_term(self, term: str):
        """Type in search box WITHOUT submitting (for autocomplete testing)."""
        self.search_input.fill(term)
    
    def has_suggestions(self) -> bool:
        """Check if search suggestions are visible."""
        return self.search_suggestions.is_visible()
    
    def click_first_suggestion(self):
        """Click first search suggestion."""
        self.search_suggestions.first.click()


# ========================================
# COMPONENT 2: ProductGrid
# ========================================

class ProductGrid:
    """
    Universal product grid component.
    
    Works for ANY site displaying products in a grid/list.
    Just update locators, keep all methods.
    
    METHODS (keep these for every project):
    - get_product_count()
    - click_product(index)
    - click_first_product()
    - get_all_product_names()
    - get_all_product_prices()
    - is_product_visible(index)
    - wait_for_products()
    - has_products()
    - sort_by(option)
    - get_current_sort_option()
    """
    
    def __init__(self, page: Page):
        self.page = page
        
        # ===== UPDATE THESE LOCATORS PER PROJECT =====
        self.product_cards = page.locator("a.card[href^='/product/']")
        self.product_names = page.locator('[data-test="product-name"]')
        self.product_prices = page.locator('[data-test="product-price"]')
        self.product_images = page.locator('[data-test="product-image"]')
        self.sort_dropdown = page.locator('[data-test="sort"]')
        self.no_results_message = page.locator('[data-test="no-results"]')
        # ============================================
    
    def get_product_count(self) -> int:
        """Get number of visible products."""
        return self.product_cards.count()
    
    def click_product(self, index: int = 0):
        """Click a product by index (0-based)."""
        self.product_cards.nth(index).click()
    
    def click_first_product(self):
        """Click the first product."""
        self.product_cards.first.click()
    
    def click_last_product(self):
        """Click the last product."""
        self.product_cards.last.click()
    
    def get_all_product_names(self) -> list[str]:
        """Get all visible product names."""
        return self.product_names.all_inner_texts()
    
    def get_all_product_prices(self) -> list[float]:
        """Get all visible product prices as floats."""
        price_texts = self.product_prices.all_inner_texts()
        return [float(p.replace("$", "").replace(",", "").strip()) for p in price_texts]
    
    def get_product_name(self, index: int = 0) -> str:
        """Get name of specific product."""
        return self.product_names.nth(index).inner_text()
    
    def get_product_price(self, index: int = 0) -> float:
        """Get price of specific product."""
        price_text = self.product_prices.nth(index).inner_text()
        return float(price_text.replace("$", "").replace(",", "").strip())
    
    def is_product_visible(self, index: int = 0) -> bool:
        """Check if product at index is visible."""
        return self.product_cards.nth(index).is_visible()
    
    def wait_for_products(self, timeout: int = 5000):
        """Wait for products to load."""
        self.product_cards.first.wait_for(state="visible", timeout=timeout)
    
    def has_products(self) -> bool:
        """Check if any products are displayed."""
        return self.get_product_count() > 0
    
    def has_no_results_message(self) -> bool:
        """Check if 'no results' message is visible."""
        return self.no_results_message.is_visible()
    
    def sort_by(self, option: str):
        """Sort products by option (e.g., 'Price (High - Low)')."""
        self.sort_dropdown.select_option(label=option)
    
    def get_current_sort_option(self) -> str:
        """Get currently selected sort option."""
        return self.sort_dropdown.input_value()
    
    def is_sorted_by_price_ascending(self) -> bool:
        """Verify products are sorted by price (low to high)."""
        prices = self.get_all_product_prices()
        return prices == sorted(prices)
    
    def is_sorted_by_price_descending(self) -> bool:
        """Verify products are sorted by price (high to low)."""
        prices = self.get_all_product_prices()
        return prices == sorted(prices, reverse=True)
    
    def is_sorted_by_name_ascending(self) -> bool:
        """Verify products are sorted by name (A-Z)."""
        names = self.get_all_product_names()
        return names == sorted(names)


# ========================================
# COMPONENT 3: Filters
# ========================================

class Filters:
    """
    Universal filter sidebar component.
    
    Works for ANY site with filtering (category, brand, price, etc).
    Just update locators, keep all methods.
    
    METHODS (keep these for every project):
    - filter_by_category(name)
    - unfilter_by_category(name)
    - filter_by_brand(name or index)
    - unfilter_by_brand(name or index)
    - set_price_range(min, max)
    - reset_all_filters()
    - get_active_filters_count()
    - is_filter_applied(name)
    """
    
    def __init__(self, page: Page):
        self.page = page
        
        # ===== UPDATE THESE LOCATORS PER PROJECT =====
        self.category_checkboxes = page.locator("input[name='category_id']")
        self.brand_checkboxes = page.locator("input[name='brand_id']")
        self.price_min_input = page.locator('[data-test="price-min"]')
        self.price_max_input = page.locator('[data-test="price-max"]')
        self.price_apply_button = page.locator('[data-test="price-apply"]')
        self.reset_filters_button = page.locator('[data-test="reset-filters"]')
        self.active_filters = page.locator('[data-test="active-filter"]')
        # ============================================
    
    def filter_by_category(self, category_name: str):
        """Check category filter checkbox."""
        self.page.get_by_label(category_name).check()
    
    def unfilter_by_category(self, category_name: str):
        """Uncheck category filter checkbox."""
        self.page.get_by_label(category_name).uncheck()
    
    def filter_by_brand(self, brand_identifier):
        """
        Filter by brand.
        
        Args:
            brand_identifier: Brand name (str) or index (int)
        """
        if isinstance(brand_identifier, str):
            self.page.get_by_label(brand_identifier).check()
        elif isinstance(brand_identifier, int):
            self.brand_checkboxes.nth(brand_identifier).check()
    
    def unfilter_by_brand(self, brand_identifier):
        """
        Remove brand filter.
        
        Args:
            brand_identifier: Brand name (str) or index (int)
        """
        if isinstance(brand_identifier, str):
            self.page.get_by_label(brand_identifier).uncheck()
        elif isinstance(brand_identifier, int):
            self.brand_checkboxes.nth(brand_identifier).uncheck()
    
    def set_price_range(self, min_price: Optional[float] = None, max_price: Optional[float] = None):
        """Set price range filter."""
        if min_price is not None:
            self.price_min_input.fill(str(min_price))
        if max_price is not None:
            self.price_max_input.fill(str(max_price))
        self.price_apply_button.click()
    
    def reset_all_filters(self):
        """Click reset button to clear all filters."""
        self.reset_filters_button.click()
    
    def reset_all_categories(self):
        """Manually uncheck all category filters."""
        count = self.category_checkboxes.count()
        for i in range(count):
            if self.category_checkboxes.nth(i).is_checked():
                self.category_checkboxes.nth(i).uncheck()
    
    def reset_all_brands(self):
        """Manually uncheck all brand filters."""
        count = self.brand_checkboxes.count()
        for i in range(count):
            if self.brand_checkboxes.nth(i).is_checked():
                self.brand_checkboxes.nth(i).uncheck()
    
    def get_active_filters_count(self) -> int:
        """Get number of active filters."""
        return self.active_filters.count()
    
    def is_filter_applied(self, filter_name: str) -> bool:
        """Check if specific filter is applied."""
        return self.page.get_by_label(filter_name).is_checked()
    
    def get_checked_categories(self) -> list[str]:
        """Get list of checked category names."""
        checked = []
        count = self.category_checkboxes.count()
        for i in range(count):
            checkbox = self.category_checkboxes.nth(i)
            if checkbox.is_checked():
                label = checkbox.get_attribute("data-test")
                checked.append(label)
        return checked


# ========================================
# COMPONENT 4: Pagination
# ========================================

class Pagination:
    """
    Universal pagination component.
    
    Works for ANY site with page navigation.
    Just update locators, keep all methods.
    
    METHODS (keep these for every project):
    - go_to_page(number)
    - go_to_next_page()
    - go_to_previous_page()
    - get_current_page()
    - get_total_pages()
    - is_on_first_page()
    - is_on_last_page()
    """
    
    def __init__(self, page: Page):
        self.page = page
        
        # ===== UPDATE THESE LOCATORS PER PROJECT =====
        self.pagination_container = page.locator(".pagination")
        self.page_buttons = page.locator(".pagination a")
        self.next_button = page.locator('[aria-label="Next"]')
        self.prev_button = page.locator('[aria-label="Previous"]')
        self.current_page_indicator = page.locator(".pagination .active")
        # ============================================
    
    def go_to_page(self, page_number: int):
        """Navigate to specific page number."""
        self.page.locator(f'[aria-label="Page-{page_number}"]').click()
    
    def go_to_next_page(self):
        """Go to next page."""
        self.next_button.click()
    
    def go_to_previous_page(self):
        """Go to previous page."""
        self.prev_button.click()
    
    def get_current_page(self) -> int:
        """Get current page number."""
        page_text = self.current_page_indicator.inner_text()
        return int(page_text)
    
    def get_total_pages(self) -> int:
        """Get total number of pages."""
        return self.page_buttons.count()
    
    def is_on_first_page(self) -> bool:
        """Check if currently on first page."""
        return not self.prev_button.is_enabled()
    
    def is_on_last_page(self) -> bool:
        """Check if currently on last page."""
        return not self.next_button.is_enabled()
    
    def is_pagination_visible(self) -> bool:
        """Check if pagination is displayed."""
        return self.pagination_container.is_visible()


# ========================================
# COMPONENT 5: Header
# ========================================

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


# ========================================
# USAGE EXAMPLE: Composing Components in a Page
# ========================================

from pages.base_page_CLAUDE import BasePage

class HomePage(BasePage):
    """
    Example: HomePage composed of components.
    
    Clean, maintainable, reusable!
    """
    
    def __init__(self, page: Page):
        super().__init__(page)
        
        # Compose page from components
        self.header = Header(page)
        self.search = SearchBar(page)
        self.filters = Filters(page)
        self.products = ProductGrid(page)
        self.pagination = Pagination(page)


# ========================================
# TEST EXAMPLE: Using Components
# ========================================

def test_complete_shopping_flow(home_page_obj: HomePage):
    """
    Example test using all component methods.
    
    Notice how readable and maintainable this is!
    """
    
    # Use search component
    home_page_obj.search.search_for("hammer")
    assert home_page_obj.products.has_products()
    
    # Use filter component
    home_page_obj.filters.filter_by_category("Hand Tools")
    home_page_obj.filters.set_price_range(min_price=10, max_price=50)
    
    # Use product grid component
    home_page_obj.products.sort_by("Price (High - Low)")
    assert home_page_obj.products.is_sorted_by_price_descending()
    
    home_page_obj.products.click_first_product()
    
    # Use header component (available on product detail page too!)
    home_page_obj.header.open_cart()
    assert home_page_obj.header.get_cart_count() == 1