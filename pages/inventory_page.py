"""
Inventory Page Object Model
Handles all interactions with the products/inventory page
"""
from playwright.sync_api import Page, Locator, expect
from pages.base_page import BasePage
from config.config import Config
from typing import List
import logging

logger = logging.getLogger(__name__)


class InventoryPage(BasePage):
    """
    Page Object for Inventory/Products Page
    This is the main page after login where products are displayed
    URL: Retrieved from Config.AFTER_LOGIN_URL
    """
    
    def __init__(self, page: Page):
        """Initialize InventoryPage with locators."""
        super().__init__(page)
        
        # ==================== LOCATORS ====================
        # Page container
        self.inventory_container = page.locator("[data-test=\"inventory-list\"]")
        self.inventory_list = page.locator(".inventory_list")
        
        # Products
        self.product_items = page.locator(".inventory_item")
        self.product_names = page.locator(".inventory_item_name")
        self.product_descriptions = page.locator(".inventory_item_desc")
        self.product_prices = page.locator(".inventory_item_price")
        self.product_images = page.locator("img.inventory_item_img")
        
        # Add to cart buttons
        self.add_to_cart_buttons = page.locator("[id^='add-to-cart']")
        self.remove_buttons = page.locator("[id^='remove']")
        
        # Shopping cart
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_container = self.cart_container = page.locator("#shopping_cart_container")
        self.cart_link = page.locator("[data-test=\"shopping-cart-link\"]")
        
        # Sorting dropdown
        self.sort_dropdown = page.locator("[data-test='product-sort-container']")
        
        # Menu
        self.menu_button = page.locator("#react-burger-menu-btn")
        self.logout_link = page.locator("#logout_sidebar_link")
        
        # Page title
        #self.page_title = page.locator(".title")
        self.page_title = page.locator("[data-test=\"title\"]")
        self.page_header = page.locator('[data-test="secondary-header"] [data-test="title"]')
        #self.page_header = page.get_by_test_id("secondary-header").get_by_test_id("title")


    
    # ==================== PAGE URL ====================
    @property
    def page_url(self) -> str:
        """Return the inventory page URL from config"""
        return Config.AFTER_LOGIN_URL
    
    
    # ==================== NAVIGATION ACTIONS ====================
    
    def navigate_to_inventory_page(self):
        """Navigate to the inventory page using URL from Config"""
        self.navigate_to(self.page_url)
    
    def click_cart(self):
        """Click on shopping cart icon"""
        self.cart_link.click()
        self.wait_for_page_load()
    
    def open_menu(self):
        """Open hamburger menu"""
        self.menu_button.click()
        self.wait_for_element(self.logout_link)
    
    def logout(self):
        """Logout from the application"""
        self.open_menu()
        self.logout_link.click()
        self.wait_for_page_load()
    
    
    # ==================== PRODUCT ACTIONS ====================
    
    def add_product_to_cart_by_index(self, index: int):
        """
        Add product to cart by index (0-based)
        
        Args:
            index: Product position (0 = first product)
        """
        self.add_to_cart_buttons.nth(index).click()
    
    def add_product_to_cart_by_name(self, product_name: str):
        """
        Add product to cart by product name
        
        Args:
            product_name: Exact product name (e.g., "Sauce Labs Backpack")
        """
        # Create dynamic locator for specific product's add button
        product_id = product_name.lower().replace(" ", "-")
        add_button = self.page.locator(f"#add-to-cart-{product_id}")
        add_button.click()
    
    def remove_product_from_cart_by_index(self, index: int):
        """
        Remove product from cart by index (0-based)
        
        Args:
            index: Product position (0 = first product)
        """
        self.remove_buttons.nth(index).click()
    
    def remove_product_from_cart_by_name(self, product_name: str):
        """
        Remove product from cart by product name
        
        Args:
            product_name: Exact product name
        """
        product_id = product_name.lower().replace(" ", "-")
        remove_button = self.page.locator(f"#remove-{product_id}")
        remove_button.click()
    
    def click_product_by_name(self, product_name: str):
        """
        Click on a product to view details
        
        Args:
            product_name: Product name to click
        """
        self.page.get_by_text(product_name, exact=True).click()
        self.wait_for_page_load()
    
    def click_product_by_index(self, index: int):
        """
        Click on a product by index to view details
        
        Args:
            index: Product position (0-based)
        """
        self.product_names.nth(index).click()
        self.wait_for_page_load()
    
    
    # ==================== SORTING ACTIONS ====================
    
    def sort_by(self, sort_option: str):
        """
        Sort products by selected option
        
        Args:
            sort_option: One of: "az", "za", "lohi", "hilo"
        """
        sort_values = {
            "az": "az",           # Name (A to Z)
            "za": "za",           # Name (Z to A)
            "lohi": "lohi",       # Price (low to high)
            "hilo": "hilo"        # Price (high to low)
        }
        self.sort_dropdown.select_option(sort_values[sort_option])
        self.wait_for_content_loaded()
        logger.info(f"Sorting criteria = {sort_option}")
    
    def sort_name_a_to_z(self):
        """Sort products by name A to Z"""
        self.sort_by("az")
    
    def sort_name_z_to_a(self):
        """Sort products by name Z to A"""
        self.sort_by("za")
    
    def sort_price_low_to_high(self):
        """Sort products by price low to high"""
        self.sort_by("lohi")
    
    def sort_price_high_to_low(self):
        """Sort products by price high to low"""
        self.sort_by("hilo")
    
    
    # ==================== GETTERS ====================
    
    def get_product_count(self) -> int:
        """
        Get total number of products displayed
        
        Returns:
            Number of products
        """
        return self.get_collection_count_safe(self.product_items)
    
    def get_all_product_names(self) -> List[str]:
        """
        Get list of all product names
        
        Returns:
            List of product names as strings
        """
        return self.product_names.all_inner_texts()
    
    def get_all_product_prices(self) -> List[str]:
        """
        Get list of all product prices
        
        Returns:
            List of prices as strings (e.g., ["$29.99", "$9.99"])
        """
        return self.product_prices.all_inner_texts()
    
    def get_product_name_by_index(self, index: int) -> str:
        """
        Get product name by index
        
        Args:
            index: Product position (0-based)
            
        Returns:
            Product name
        """
        return self.get_text(self.product_names.nth(index))
    
    def get_product_price_by_index(self, index: int) -> str:
        """
        Get product price by index
        
        Args:
            index: Product position (0-based)
            
        Returns:
            Product price (e.g., "$29.99")
        """
        return self.get_text(self.product_prices.nth(index))
    
    def get_product_description_by_index(self, index: int) -> str:
        """
        Get product description by index
        
        Args:
            index: Product position (0-based)
            
        Returns:
            Product description text
        """
        return self.get_text(self.product_descriptions.nth(index))
    
    def get_cart_badge_count(self) -> int:
        """
        Get the number displayed in shopping cart badge
        
        Returns:
            Cart item count as integer (e.g., 3)
        """
        return int(self.get_text(self.cart_badge))
    
    def get_page_title_text(self) -> str:
        """
        Get the page title text
        
        Returns:
            Page title (e.g., "Products")
        """
        title = self.get_text(self.page_title)
        self.log.verify(f'Products')
        
        return title
    
    def get_selected_sort_option(self) -> str:
        """
        Get currently selected sort option, using get_attribute()
        
        Returns:
            Selected option value (e.g., "az", "lohi")
        """
        return self.get_attribute(self.sort_dropdown, "value") or ""
    
    def get_selected_sort_option_value(self) -> str:
        """
        Get currently selected sort option, using input_value()
        Sometimes, this method is better than get_selected_sort_option()!!!
        
        Returns:
            Selected option value (e.g., "az", "lohi")
        """
        self.sort_dropdown.wait_for(state="visible")
        self.sort_dropdown.first.wait_for(state="attached")
        logger.info(f"sort_option = {self.sort_dropdown.input_value()}")
        
        return self.sort_dropdown.input_value() or ""
    
    
    # Add to InventoryPage class in GETTERS section:

    def get_all_product_image_sources(self) -> List[str]:
        """
        Get src attributes of all product images
        
        Returns:
            List of image src URLs
        """
        images = self.product_images.all()
        return [img.get_attribute("src") or "" for img in images]
    
    
    # ==================== VALIDATIONS ====================
    
    def is_on_inventory_page(self) -> bool:
        """
        Verify we are on the inventory page
        
        Returns:
            True if on inventory page
        """
        return self.is_visible(self.inventory_container)
    
    def is_product_displayed(self, product_name: str) -> bool:
        """
        Check if a specific product is visible
        
        Args:
            product_name: Product name to check
            
        Returns:
            True if product is visible
        """
        product = self.page.get_by_text(product_name, exact=True)
        return self.is_visible(product)
    
    def is_cart_badge_displayed(self) -> bool:
        """
        Check if cart badge is visible (indicates items in cart)
        
        Returns:
            True if badge is visible
        """
        return self.is_visible(self.cart_badge)
    
    def is_add_to_cart_button_visible_by_index(self, index: int) -> bool:
        """
        Check if add to cart button is visible for a product
        
        Args:
            index: Product position (0-based)
            
        Returns:
            True if add button is visible
        """
        return self.is_visible(self.add_to_cart_buttons.nth(index))
    
    def is_remove_button_visible_by_index(self, index: int) -> bool:
        """
        Check if remove button is visible for a product
        
        Args:
            index: Product position (0-based)
            
        Returns:
            True if remove button is visible
        """
        return self.is_visible(self.remove_buttons.nth(index))
    
    def is_products_sorted_alphabetically(self, reverse: bool = False) -> bool:
        """
        Verify products are sorted alphabetically
        
        Args:
            reverse: True for Z-A, False for A-Z
            
        Returns:
            True if sorted correctly
        """
        names = self.get_all_product_names()
        sorted_names = sorted(names, reverse=reverse)
        return names == sorted_names
    
    def is_products_sorted_by_price(self, reverse: bool = False) -> bool:
        """
        Verify products are sorted by price
        
        Args:
            reverse: True for high-low, False for low-high
            
        Returns:
            True if sorted correctly
        """
        prices = self.get_all_product_prices()
        # Remove $ sign and convert to float
        price_values = [float(p.replace("$", "")) for p in prices]
        sorted_prices = sorted(price_values, reverse=reverse)
        return price_values == sorted_prices
    
    
    def is_visual_user(self) -> bool: 
        '''
        Verify that the inventory page was loaded after login with visual_user
        '''
        # Defensive waits 
        self.product_images.first.wait_for() 
        self.product_prices.first.wait_for() 
        self.cart_link.wait_for() 
        
        # 1. Wrong image for first product
        first_img = self.product_images.first
        img_src = first_img.get_attribute("src") or ""
        logger.info(f"1. img_src = {img_src}")
        has_sl_404 = "sl-404" in img_src
        
        # 2. Wrong price for second product 
        second_price = self.product_prices.nth(1).text_content() or ""
        second_price = second_price.strip()
        logger.info(f"2. second_price = {second_price}")
        
        # 3. Cart icon shifted 
        classes = self.cart_container.get_attribute("class") or ""
        has_visual_failure = "visual_failure" in classes
        logger.info(f"3. classes = {classes}")
        logger.info(f"has_visual_failure = {has_visual_failure}")
        
        # 4. Add to cart button shifted 
        classes = self.add_to_cart_buttons.last.get_attribute("class") or ""
        is_misaligned = "btn_inventory_misaligned" in classes
        logger.info(f"4. classes = {classes}")
        logger.info(f"is_misaligned = {is_misaligned}")
 
        
        return (has_sl_404 and 
                second_price != "$61.35" and 
                has_visual_failure and 
                is_misaligned)


# ==================== USAGE EXAMPLES ====================
"""
Example usage in tests:

# Test 1: Verify products are displayed
def test_products_displayed(authenticated_page):
    inventory = InventoryPage(authenticated_page)
    assert inventory.is_on_inventory_page()
    assert inventory.get_product_count() > 0

# Test 2: Add product to cart
def test_add_to_cart(authenticated_page):
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_name("Sauce Labs Backpack")
    assert inventory.is_cart_badge_displayed()
    assert inventory.get_cart_badge_count() == "1"

# Test 3: Sorting functionality
def test_sort_by_name(authenticated_page):
    inventory = InventoryPage(authenticated_page)
    inventory.sort_name_a_to_z()
    assert inventory.is_products_sorted_alphabetically()
    
    inventory.sort_name_z_to_a()
    assert inventory.is_products_sorted_alphabetically(reverse=True)

# Test 4: Sorting by price
def test_sort_by_price(authenticated_page):
    inventory = InventoryPage(authenticated_page)
    inventory.sort_price_low_to_high()
    assert inventory.is_products_sorted_by_price()
    
    inventory.sort_price_high_to_low()
    assert inventory.is_products_sorted_by_price(reverse=True)

# Test 5: Get all product information
def test_get_product_info(authenticated_page):
    inventory = InventoryPage(authenticated_page)
    first_product_name = inventory.get_product_name_by_index(0)
    first_product_price = inventory.get_product_price_by_index(0)
    print(f"First product: {first_product_name} - {first_product_price}")
    
# Test 6: Add multiple products
def test_add_multiple_products(authenticated_page):
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.add_product_to_cart_by_index(1)
    inventory.add_product_to_cart_by_index(2)
    assert inventory.get_cart_badge_count() == "3"
"""