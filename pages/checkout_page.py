"""
Checkout Page Object Model
Handles all interactions with the checkout process (forms, review, completion)
"""
from playwright.sync_api import Page, Locator
from pages.base_page import BasePage
from config.config import Config
from typing import List, Dict


class CheckoutPage(BasePage):
    """
    Page Object for Checkout Process
    Handles multiple checkout steps:
    - Step 1: Customer Information (form)
    - Step 2: Order Review/Overview
    - Step 3: Order Completion
    """
    
    def __init__(self, page: Page):
        """Initialize CheckoutPage with locators."""
        super().__init__(page)
        
        # ==================== LOCATORS - STEP 1 (Information) ====================
        # Form container
        self.checkout_info_container = page.locator("#checkout_info_container")
        
        # Form fields
        self.first_name_input = page.locator("#first-name")
        self.last_name_input = page.locator("#last-name")
        self.postal_code_input = page.locator("#postal-code")
        
        # Step 1 buttons
        self.continue_button = page.locator("#continue")
        self.cancel_button = page.locator("#cancel")
        
        # Error message
        self.error_message = page.locator("[data-test='error']")
        self.error_close_button = page.locator(".error-button")
        
        # ==================== LOCATORS - STEP 2 (Overview/Review) ====================
        # Overview container
        self.checkout_summary_container = page.locator("#checkout_summary_container")
        
        # Cart items in review
        self.cart_items = page.locator(".cart_item")
        self.item_names = page.locator(".inventory_item_name")
        self.item_descriptions = page.locator(".inventory_item_desc")
        self.item_prices = page.locator(".inventory_item_price")
        self.item_quantities = page.locator(".cart_quantity")
        
        # Payment and shipping info
        self.payment_info = page.locator("[data-test='payment-info-value']")
        self.shipping_info = page.locator("[data-test='shipping-info-value']")
        
        # Price summary
        self.subtotal = page.locator(".summary_subtotal_label")
        self.tax = page.locator(".summary_tax_label")
        self.total = page.locator(".summary_total_label")
        
        # Step 2 buttons
        self.finish_button = page.locator("#finish")
        self.cancel_button_step2 = page.locator("#cancel")
        
        # ==================== LOCATORS - STEP 3 (Complete) ====================
        # Completion container
        self.checkout_complete_container = page.locator("#checkout_complete_container")
        
        # Success message
        self.complete_header = page.locator(".complete-header")
        self.complete_text = page.locator(".complete-text")
        self.pony_express_image = page.locator(".pony_express")
        
        # Back to products button
        self.back_home_button = page.locator("#back-to-products")
        
        # ==================== COMMON LOCATORS ====================
        # Page title (changes per step)
        self.page_title = page.locator(".title")
        
        # Shopping cart badge
        self.cart_badge = page.locator(".shopping_cart_badge")
    
    
    # ==================== PAGE URLS ====================
    @property
    def checkout_step_one_url(self) -> str:
        """Return checkout step 1 URL"""
        return f"{Config.BASE_URL}checkout-step-one.html"
    
    @property
    def checkout_step_two_url(self) -> str:
        """Return checkout step 2 URL"""
        return f"{Config.BASE_URL}checkout-step-two.html"
    
    @property
    def checkout_complete_url(self) -> str:
        """Return checkout complete URL"""
        return f"{Config.BASE_URL}checkout-complete.html"
    
    
    # ==================== STEP 1 ACTIONS (Customer Information) ====================
    
    def navigate_to_checkout_step_one(self):
        """Navigate to checkout step 1"""
        self.navigate_to(self.checkout_step_one_url)
    
    def enter_first_name(self, first_name: str):
        """Enter first name in the form"""
        self.first_name_input.fill(first_name)
    
    def enter_last_name(self, last_name: str):
        """Enter last name in the form"""
        self.last_name_input.fill(last_name)
    
    def enter_postal_code(self, postal_code: str):
        """Enter postal/zip code in the form"""
        self.postal_code_input.fill(postal_code)
    
    def fill_checkout_information(self, first_name: str, last_name: str, postal_code: str):
        """
        Fill all checkout information fields
        
        Args:
            first_name: Customer first name
            last_name: Customer last name
            postal_code: Postal/ZIP code
        """
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_postal_code(postal_code)
    
    def click_continue(self):
        """Click Continue button to proceed to step 2"""
        self.continue_button.click()
        self.wait_for_page_load()
    
    def click_cancel_step_one(self):
        """Click Cancel button on step 1 to return to cart"""
        self.cancel_button.click()
        self.wait_for_page_load()
    
    def complete_step_one(self, first_name: str, last_name: str, postal_code: str):
        """
        Complete entire step 1 (fill form + click continue)
        
        Args:
            first_name: Customer first name
            last_name: Customer last name
            postal_code: Postal/ZIP code
        """
        self.fill_checkout_information(first_name, last_name, postal_code)
        self.click_continue()
    
    def clear_all_fields(self):
        """Clear all form fields in step 1"""
        self.first_name_input.clear()
        self.last_name_input.clear()
        self.postal_code_input.clear()
    
    def close_error_message(self):
        """Close error message"""
        self.error_close_button.click()
    
    
    # ==================== STEP 2 ACTIONS (Order Review) ====================
    
    def navigate_to_checkout_step_two(self):
        """Navigate to checkout step 2"""
        self.navigate_to(self.checkout_step_two_url)
    
    def click_finish(self):
        """Click Finish button to complete order"""
        self.finish_button.click()
        self.wait_for_page_load()
    
    def click_cancel_step_two(self):
        """Click Cancel button on step 2 to return to products"""
        self.cancel_button_step2.click()
        self.wait_for_page_load()
    
    
    # ==================== STEP 3 ACTIONS (Order Complete) ====================
    
    def click_back_home(self):
        """Click Back Home button after order completion"""
        self.back_home_button.click()
        self.wait_for_page_load()
    
    
    # ==================== GETTERS - STEP 1 ====================
    
    def get_first_name_value(self) -> str:
        """Get current value in first name field"""
        return self.get_attribute(self.first_name_input, "value") or ""
    
    def get_last_name_value(self) -> str:
        """Get current value in last name field"""
        return self.get_attribute(self.last_name_input, "value") or ""
    
    def get_postal_code_value(self) -> str:
        """Get current value in postal code field"""
        return self.get_attribute(self.postal_code_input, "value") or ""
    
    def get_error_message_text(self) -> str:
        """Get error message text"""
        return self.get_text(self.error_message)
    
    
    # ==================== GETTERS - STEP 2 ====================
    
    def get_item_count_in_review(self) -> int:
        """Get number of items in order review"""
        return self.get_element_count(self.cart_items)
    
    def get_all_item_names_in_review(self) -> List[str]:
        """Get all item names in order review"""
        return self.item_names.all_inner_texts()
    
    def get_all_item_prices_in_review(self) -> List[str]:
        """Get all item prices in order review"""
        return self.item_prices.all_inner_texts()
    
    def get_payment_info_text(self) -> str:
        """Get payment information text"""
        return self.get_text(self.payment_info)
    
    def get_shipping_info_text(self) -> str:
        """Get shipping information text"""
        return self.get_text(self.shipping_info)
    
    def get_subtotal_text(self) -> str:
        """Get subtotal text (e.g., 'Item total: $43.18')"""
        return self.get_text(self.subtotal)
    
    def get_tax_text(self) -> str:
        """Get tax text (e.g., 'Tax: $3.45')"""
        return self.get_text(self.tax)
    
    def get_total_text(self) -> str:
        """Get total text (e.g., 'Total: $46.63')"""
        return self.get_text(self.total)
    
    def get_subtotal_value(self) -> float:
        """
        Extract subtotal value as float
        
        Returns:
            Subtotal amount (e.g., 43.18)
        """
        text = self.get_subtotal_text()
        # Extract number from "Item total: $43.18"
        import re
        match = re.search(r'\$?([\d.]+)', text)
        return float(match.group(1)) if match else 0.0
    
    def get_tax_value(self) -> float:
        """
        Extract tax value as float
        
        Returns:
            Tax amount (e.g., 3.45)
        """
        text = self.get_tax_text()
        import re
        match = re.search(r'\$?([\d.]+)', text)
        return float(match.group(1)) if match else 0.0
    
    def get_total_value(self) -> float:
        """
        Extract total value as float
        
        Returns:
            Total amount (e.g., 46.63)
        """
        text = self.get_total_text()
        import re
        match = re.search(r'\$?([\d.]+)', text)
        return float(match.group(1)) if match else 0.0
    
    
    # ==================== GETTERS - STEP 3 ====================
    
    def get_complete_header_text(self) -> str:
        """Get order completion header text"""
        return self.get_text(self.complete_header)
    
    def get_complete_message_text(self) -> str:
        """Get order completion message text"""
        return self.get_text(self.complete_text)
    
    def get_page_title_text(self) -> str:
        """Get page title text"""
        return self.get_text(self.page_title)
    
    
    # ==================== VALIDATIONS - STEP 1 ====================
    
    def is_on_checkout_step_one(self) -> bool:
        """Check if on checkout step 1 (information form)"""
        return self.is_visible(self.checkout_info_container)
    
    def is_error_message_displayed(self) -> bool:
        """Check if error message is visible"""
        return self.is_visible(self.error_message)
    
    def is_continue_button_enabled(self) -> bool:
        """Check if continue button is enabled"""
        return self.is_enabled(self.continue_button)
    
    def is_first_name_field_empty(self) -> bool:
        """Check if first name field is empty"""
        return self.get_first_name_value() == ""
    
    def is_last_name_field_empty(self) -> bool:
        """Check if last name field is empty"""
        return self.get_last_name_value() == ""
    
    def is_postal_code_field_empty(self) -> bool:
        """Check if postal code field is empty"""
        return self.get_postal_code_value() == ""
    
    
    # ==================== VALIDATIONS - STEP 2 ====================
    
    def is_on_checkout_step_two(self) -> bool:
        """Check if on checkout step 2 (order review)"""
        return self.is_visible(self.checkout_summary_container)
    
    def is_item_in_review(self, item_name: str) -> bool:
        """Check if specific item is in order review"""
        return item_name in self.get_all_item_names_in_review()
    
    def is_finish_button_enabled(self) -> bool:
        """Check if finish button is enabled"""
        return self.is_enabled(self.finish_button)
    
    def verify_total_calculation(self) -> bool:
        """
        Verify that subtotal + tax = total
        
        Returns:
            True if calculation is correct
        """
        subtotal = self.get_subtotal_value()
        tax = self.get_tax_value()
        total = self.get_total_value()
        calculated_total = round(subtotal + tax, 2)
        return abs(calculated_total - total) < 0.01  # Allow for rounding
    
    
    # ==================== VALIDATIONS - STEP 3 ====================
    
    def is_on_checkout_complete(self) -> bool:
        """Check if on checkout complete page"""
        return self.is_visible(self.checkout_complete_container)
    
    def is_order_complete_message_displayed(self) -> bool:
        """Check if order complete message is visible"""
        return self.is_visible(self.complete_header)
    
    def is_pony_express_image_displayed(self) -> bool:
        """Check if success image is displayed"""
        return self.is_visible(self.pony_express_image)
    
    def is_back_home_button_visible(self) -> bool:
        """Check if back home button is visible"""
        return self.is_visible(self.back_home_button)


# ==================== USAGE EXAMPLES ====================
"""
Example usage in tests:

# Test 1: Complete checkout with valid information
def test_complete_checkout(authenticated_page):
    from pages.inventory_page import InventoryPage
    from pages.cart_page import CartPage
    from pages.checkout_page import CheckoutPage
    
    # Add item and go to cart
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.click_cart()
    
    # Proceed to checkout
    cart = CartPage(authenticated_page)
    cart.click_checkout()
    
    # Fill checkout form
    checkout = CheckoutPage(authenticated_page)
    assert checkout.is_on_checkout_step_one()
    checkout.complete_step_one("John", "Doe", "12345")
    
    # Review order
    assert checkout.is_on_checkout_step_two()
    assert checkout.get_item_count_in_review() == 1
    assert checkout.verify_total_calculation()
    checkout.click_finish()
    
    # Verify completion
    assert checkout.is_on_checkout_complete()
    assert checkout.is_order_complete_message_displayed()

# Test 2: Form validation - empty fields
def test_checkout_empty_fields(authenticated_page):
    from pages.inventory_page import InventoryPage
    from pages.cart_page import CartPage
    from pages.checkout_page import CheckoutPage
    
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.click_cart()
    
    cart = CartPage(authenticated_page)
    cart.click_checkout()
    
    checkout = CheckoutPage(authenticated_page)
    checkout.click_continue()  # Click without filling form
    
    assert checkout.is_error_message_displayed()
    assert "first name" in checkout.get_error_message_text().lower()

# Test 3: Form validation - missing last name
def test_checkout_missing_last_name(authenticated_page):
    from pages.checkout_page import CheckoutPage
    
    checkout = CheckoutPage(authenticated_page)
    checkout.navigate_to_checkout_step_one()
    checkout.enter_first_name("John")
    checkout.enter_postal_code("12345")
    checkout.click_continue()
    
    assert checkout.is_error_message_displayed()
    assert "last name" in checkout.get_error_message_text().lower()

# Test 4: Cancel checkout at step 1
def test_cancel_checkout_step_one(authenticated_page):
    from pages.inventory_page import InventoryPage
    from pages.cart_page import CartPage
    from pages.checkout_page import CheckoutPage
    
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.click_cart()
    
    cart = CartPage(authenticated_page)
    cart.click_checkout()
    
    checkout = CheckoutPage(authenticated_page)
    checkout.fill_checkout_information("John", "Doe", "12345")
    checkout.click_cancel_step_one()
    
    # Should return to cart
    cart = CartPage(authenticated_page)
    assert cart.is_on_cart_page()

# Test 5: Verify order review details
def test_order_review_details(authenticated_page):
    from pages.inventory_page import InventoryPage
    from pages.cart_page import CartPage
    from pages.checkout_page import CheckoutPage
    
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_name("Sauce Labs Backpack")
    inventory.add_product_to_cart_by_name("Sauce Labs Bike Light")
    inventory.click_cart()
    
    cart = CartPage(authenticated_page)
    cart.click_checkout()
    
    checkout = CheckoutPage(authenticated_page)
    checkout.complete_step_one("John", "Doe", "12345")
    
    # Verify items in review
    assert checkout.is_item_in_review("Sauce Labs Backpack")
    assert checkout.is_item_in_review("Sauce Labs Bike Light")
    assert checkout.get_item_count_in_review() == 2
    
    # Verify price calculation
    assert checkout.verify_total_calculation()
    
    print(f"Subtotal: ${checkout.get_subtotal_value()}")
    print(f"Tax: ${checkout.get_tax_value()}")
    print(f"Total: ${checkout.get_total_value()}")

# Test 6: Complete E2E checkout flow
def test_complete_e2e_checkout(authenticated_page):
    from pages.inventory_page import InventoryPage
    from pages.cart_page import CartPage
    from pages.checkout_page import CheckoutPage
    
    # Add products
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.add_product_to_cart_by_index(1)
    
    # Go to cart
    inventory.click_cart()
    cart = CartPage(authenticated_page)
    assert cart.get_cart_item_count() == 2
    
    # Checkout step 1
    cart.click_checkout()
    checkout = CheckoutPage(authenticated_page)
    checkout.complete_step_one("Jane", "Smith", "90210")
    
    # Checkout step 2
    assert checkout.is_on_checkout_step_two()
    total = checkout.get_total_value()
    checkout.click_finish()
    
    # Verify completion
    assert checkout.is_on_checkout_complete()
    assert "thank you" in checkout.get_complete_header_text().lower()
    
    # Return home
    checkout.click_back_home()
    inventory = InventoryPage(authenticated_page)
    assert inventory.is_on_inventory_page()
"""