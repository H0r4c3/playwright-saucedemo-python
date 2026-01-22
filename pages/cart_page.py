"""
Cart Page Object Model
Handles all interactions with the shopping cart page
"""
from playwright.sync_api import Page, Locator
from pages.base_page import BasePage
from config.config import Config
from typing import List


class CartPage(BasePage):
    """
    Page Object for Shopping Cart Page
    This page displays items added to cart before checkout
    URL: Typically /cart or /shopping-cart
    """
    
    def __init__(self, page: Page):
        """Initialize CartPage with locators."""
        super().__init__(page)
        
        # ==================== LOCATORS ====================
        # Page container
        self.cart_container = page.locator("#cart_contents_container")
        self.cart_list = page.locator(".cart_list")
        
        # Cart items
        self.cart_items = page.locator(".cart_item")
        self.cart_item_names = page.locator(".inventory_item_name")
        self.cart_item_descriptions = page.locator(".inventory_item_desc")
        self.cart_item_prices = page.locator(".inventory_item_price")
        self.cart_quantities = page.locator(".cart_quantity")
        
        # Remove buttons
        self.remove_buttons = page.locator("[id^='remove']")
        
        # Action buttons
        self.continue_shopping_button = page.locator("#continue-shopping")
        self.checkout_button = page.locator("#checkout")
        
        # Page title
        self.page_title = page.locator(".title")
        
        # Shopping cart badge (on header)
        self.cart_badge = page.locator(".shopping_cart_badge")
        
        # Empty cart message (if no items)
        # Note: This locator might not exist on all sites
        self.empty_cart_message = page.locator(".cart_empty_message")
    
    # ==================== PAGE URL ====================
    @property
    def page_url(self) -> str:
        """
        Return the cart page URL
        Modify this based on your application's cart URL
        """
        return f"{Config.BASE_URL}cart.html"
    
    
    # ==================== NAVIGATION ACTIONS ====================
    
    def navigate_to_cart_page(self):
        """Navigate to the cart page"""
        self.navigate_to(self.page_url)
    
    def click_continue_shopping(self):
        """Click Continue Shopping button to return to products"""
        self.continue_shopping_button.click()
        self.wait_for_page_load()
    
    def click_checkout(self):
        """Click Checkout button to proceed to checkout"""
        self.checkout_button.click()
        self.wait_for_page_load()
    
    
    # ==================== CART ITEM ACTIONS ====================
    
    def remove_item_by_index(self, index: int):
        """
        Remove item from cart by index
        
        Args:
            index: Item position in cart (0-based)
        """
        self.remove_buttons.nth(index).click()
        # Wait for DOM to update after removal
        self.wait_for_content_loaded()
    
    def remove_item_by_name(self, item_name: str):
        """
        Remove item from cart by product name
        
        Args:
            item_name: Exact product name (e.g., "Sauce Labs Backpack")
        """
        item_id = item_name.lower().replace(" ", "-")
        remove_button = self.page.locator(f"#remove-{item_id}")
        remove_button.click()
        self.wait_for_content_loaded()
    
    def remove_all_items(self):
        """Remove all items from cart one by one"""
        item_count = self.get_cart_item_count()
        for _ in range(item_count):
            self.remove_item_by_index(0)  # Always remove first item
            self.wait_for_content_loaded()
    
    def click_item_by_name(self, item_name: str):
        """
        Click on item name to view product details
        
        Args:
            item_name: Product name to click
        """
        self.page.get_by_text(item_name, exact=True).click()
        self.wait_for_page_load()
    
    def click_item_by_index(self, index: int):
        """
        Click on item by index to view product details
        
        Args:
            index: Item position (0-based)
        """
        self.cart_item_names.nth(index).click()
        self.wait_for_page_load()
    
    
    # ==================== GETTERS ====================
    
    def get_cart_item_count(self) -> int:
        """
        Get total number of items in cart
        
        Returns:
            Number of cart items
        """
        # Check if cart is empty first
        if not self.is_visible(self.cart_items.first):
            return 0
        return self.get_element_count(self.cart_items)
    
    def get_all_item_names(self) -> List[str]:
        """
        Get list of all item names in cart
        
        Returns:
            List of product names as strings
        """
        if self.get_cart_item_count() == 0:
            return []
        return self.cart_item_names.all_inner_texts()
    
    def get_all_item_prices(self) -> List[str]:
        """
        Get list of all item prices in cart
        
        Returns:
            List of prices as strings (e.g., ["$29.99", "$9.99"])
        """
        if self.get_cart_item_count() == 0:
            return []
        return self.cart_item_prices.all_inner_texts()
    
    def get_all_item_quantities(self) -> List[str]:
        """
        Get list of all item quantities in cart
        
        Returns:
            List of quantities as strings (e.g., ["1", "2"])
        """
        if self.get_cart_item_count() == 0:
            return []
        return self.cart_quantities.all_inner_texts()
    
    def get_item_name_by_index(self, index: int) -> str:
        """
        Get item name by index
        
        Args:
            index: Item position (0-based)
            
        Returns:
            Item name
        """
        return self.get_text(self.cart_item_names.nth(index))
    
    def get_item_price_by_index(self, index: int) -> str:
        """
        Get item price by index
        
        Args:
            index: Item position (0-based)
            
        Returns:
            Item price (e.g., "$29.99")
        """
        return self.get_text(self.cart_item_prices.nth(index))
    
    def get_item_quantity_by_index(self, index: int) -> str:
        """
        Get item quantity by index
        
        Args:
            index: Item position (0-based)
            
        Returns:
            Item quantity (e.g., "1")
        """
        return self.get_text(self.cart_quantities.nth(index))
    
    def get_item_description_by_index(self, index: int) -> str:
        """
        Get item description by index
        
        Args:
            index: Item position (0-based)
            
        Returns:
            Item description text
        """
        return self.get_text(self.cart_item_descriptions.nth(index))
    
    def get_page_title_text(self) -> str:
        """
        Get the page title text
        
        Returns:
            Page title (e.g., "Your Cart")
        """
        return self.get_text(self.page_title)
    
    def get_cart_badge_count(self) -> str:
        """
        Get the number displayed in shopping cart badge
        
        Returns:
            Cart item count as string (e.g., "3")
        """
        if not self.is_cart_badge_displayed():
            return "0"
        return self.get_text(self.cart_badge)
    
    def calculate_total_price(self) -> float:
        """
        Calculate total price of all items in cart
        
        Returns:
            Total price as float
        """
        prices = self.get_all_item_prices()
        total = sum(float(price.replace("$", "")) for price in prices)
        return total
    
    
    # ==================== VALIDATIONS ====================
    
    def is_on_cart_page(self) -> bool:
        """
        Verify we are on the cart page
        
        Returns:
            True if on cart page
        """
        return self.is_visible(self.cart_container)
    
    def is_cart_empty(self) -> bool:
        """
        Check if cart is empty (no items)
        
        Returns:
            True if cart is empty
        """
        return self.get_cart_item_count() == 0
    
    def is_item_in_cart(self, item_name: str) -> bool:
        """
        Check if specific item is in cart
        
        Args:
            item_name: Product name to check
            
        Returns:
            True if item is in cart
        """
        return item_name in self.get_all_item_names()
    
    def is_cart_badge_displayed(self) -> bool:
        """
        Check if cart badge is visible
        
        Returns:
            True if badge is visible
        """
        return self.is_visible(self.cart_badge)
    
    def is_continue_shopping_button_visible(self) -> bool:
        """
        Check if Continue Shopping button is visible
        
        Returns:
            True if button is visible
        """
        return self.is_visible(self.continue_shopping_button)
    
    def is_checkout_button_visible(self) -> bool:
        """
        Check if Checkout button is visible
        
        Returns:
            True if button is visible
        """
        return self.is_visible(self.checkout_button)
    
    def is_checkout_button_enabled(self) -> bool:
        """
        Check if Checkout button is enabled
        
        Returns:
            True if button is enabled
        """
        return self.is_enabled(self.checkout_button)
    
    def is_remove_button_visible_by_index(self, index: int) -> bool:
        """
        Check if remove button is visible for an item
        
        Args:
            index: Item position (0-based)
            
        Returns:
            True if remove button is visible
        """
        return self.is_visible(self.remove_buttons.nth(index))
    
    def verify_cart_item_count_matches_badge(self) -> bool:
        """
        Verify that cart badge count matches actual items in cart
        
        Returns:
            True if counts match
        """
        cart_count = self.get_cart_item_count()
        badge_count = self.get_cart_badge_count()
        return str(cart_count) == badge_count


# ==================== USAGE EXAMPLES ====================
"""
Example usage in tests:

# Test 1: Verify items in cart
def test_items_in_cart(authenticated_page):
    from pages.inventory_page import InventoryPage
    from pages.cart_page import CartPage
    
    # Add items to cart
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_name("Sauce Labs Backpack")
    inventory.add_product_to_cart_by_name("Sauce Labs Bike Light")
    
    # Go to cart
    inventory.click_cart()
    
    # Verify items
    cart = CartPage(authenticated_page)
    assert cart.is_on_cart_page()
    assert cart.get_cart_item_count() == 2
    assert cart.is_item_in_cart("Sauce Labs Backpack")
    assert cart.is_item_in_cart("Sauce Labs Bike Light")

# Test 2: Remove item from cart
def test_remove_item_from_cart(authenticated_page):
    from pages.inventory_page import InventoryPage
    from pages.cart_page import CartPage
    
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.click_cart()
    
    cart = CartPage(authenticated_page)
    initial_count = cart.get_cart_item_count()
    cart.remove_item_by_index(0)
    
    assert cart.get_cart_item_count() == initial_count - 1

# Test 3: Empty cart
def test_empty_cart(authenticated_page):
    from pages.inventory_page import InventoryPage
    from pages.cart_page import CartPage
    
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.add_product_to_cart_by_index(1)
    inventory.click_cart()
    
    cart = CartPage(authenticated_page)
    cart.remove_all_items()
    assert cart.is_cart_empty()

# Test 4: Continue shopping
def test_continue_shopping(authenticated_page):
    from pages.inventory_page import InventoryPage
    from pages.cart_page import CartPage
    
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.click_cart()
    
    cart = CartPage(authenticated_page)
    cart.click_continue_shopping()
    
    # Should return to inventory page
    inventory = InventoryPage(authenticated_page)
    assert inventory.is_on_inventory_page()

# Test 5: Proceed to checkout
def test_proceed_to_checkout(authenticated_page):
    from pages.inventory_page import InventoryPage
    from pages.cart_page import CartPage
    
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.click_cart()
    
    cart = CartPage(authenticated_page)
    assert cart.is_checkout_button_enabled()
    cart.click_checkout()
    
    # Should navigate to checkout page

# Test 6: Verify cart badge matches item count
def test_cart_badge_accuracy(authenticated_page):
    from pages.inventory_page import InventoryPage
    from pages.cart_page import CartPage
    
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.add_product_to_cart_by_index(1)
    inventory.add_product_to_cart_by_index(2)
    inventory.click_cart()
    
    cart = CartPage(authenticated_page)
    assert cart.verify_cart_item_count_matches_badge()

# Test 7: Calculate total price
def test_calculate_cart_total(authenticated_page):
    from pages.inventory_page import InventoryPage
    from pages.cart_page import CartPage
    
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.add_product_to_cart_by_index(1)
    inventory.click_cart()
    
    cart = CartPage(authenticated_page)
    total = cart.calculate_total_price()
    print(f"Total cart value: ${total:.2f}")
    assert total > 0
"""