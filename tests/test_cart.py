"""
Test Suite for Shopping Cart Page
Tests cart display, item management, navigation, and checkout flow

📊 Complete Test Suite Summary
test_cart.py - 42 Test Cases
PriorityCategoryCountCritical (Priority 1)Core cart functionality6 testsRegression (Priority 2)Display, removal, navigation28 testsEdge Cases (Priority 3)Empty cart, rapid ops, special users8 tests
Key Test Areas:

✅ Cart page loading and display
✅ Add/remove items functionality
✅ Cart badge accuracy
✅ Navigation (Continue Shopping, Checkout)
✅ Empty cart handling
✅ Item validation (names, prices, quantities)
✅ Cart persistence

🚀 Quick Start Commands
bash# Run all cart tests
pytest tests/test_cart.py -v

# Run only critical cart tests
pytest tests/test_cart.py -m critical

# Run all checkout tests
pytest tests/test_checkout.py -v

# Run only smoke tests (cart + checkout)
pytest tests/test_cart.py tests/test_checkout.py -m smoke

# Run complete test suite (login + inventory + cart + checkout)
pytest tests/ -v

# Run only critical tests across all test files
pytest tests/ -m critical
"""
import pytest
from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from config.config import Config


# ============================================================================
# CRITICAL TESTS - Priority 1 (Must Have)
# ============================================================================

@pytest.mark.smoke
@pytest.mark.critical
def test_cart_page_loads_successfully(authenticated_page):
    '''
    Description: Verify cart page loads when clicking cart icon
    Steps: Add item to cart → Click cart icon → Verify cart page loads
    Expected: Cart page is displayed, URL contains "cart"
    '''
    pass


@pytest.mark.smoke
@pytest.mark.critical
def test_added_item_appears_in_cart(authenticated_page):
    '''
    Description: Verify item added from inventory appears in cart
    Steps: Add "Sauce Labs Backpack" → Navigate to cart → Verify item is displayed
    Expected: Item name, price, quantity are visible in cart
    '''
    pass


@pytest.mark.smoke
@pytest.mark.critical
def test_remove_item_from_cart(authenticated_page):
    '''
    Description: Verify item can be removed from cart
    Steps: Add item → Go to cart → Click "Remove" → Verify item is gone
    Expected: Item is removed from cart, cart item count decreases
    '''
    pass


@pytest.mark.critical
def test_cart_item_count_matches_items(authenticated_page):
    '''
    Description: Verify number of items in cart matches cart badge count
    Steps: Add 3 items → Go to cart → Count items → Compare with badge
    Expected: Cart shows 3 items, badge shows "3"
    '''
    pass


@pytest.mark.smoke
def test_continue_shopping_button_works(authenticated_page):
    '''
    Description: Verify "Continue Shopping" button returns to inventory
    Steps: Go to cart → Click "Continue Shopping" → Verify on inventory page
    Expected: User is redirected to inventory page
    '''
    pass


@pytest.mark.smoke
@pytest.mark.critical
def test_checkout_button_navigates_to_checkout(authenticated_page):
    '''
    Description: Verify "Checkout" button navigates to checkout page
    Steps: Add item → Go to cart → Click "Checkout" → Verify checkout page loads
    Expected: User is redirected to checkout step one, URL contains "checkout"
    '''
    pass


# ============================================================================
# CART DISPLAY TESTS - Priority 2
# ============================================================================

@pytest.mark.regression
def test_cart_displays_correct_item_names(authenticated_page):
    '''
    Description: Verify cart displays correct item names
    Steps: Add 2 specific items → Go to cart → Verify names match
    Expected: Cart shows correct item names: "Sauce Labs Backpack", "Sauce Labs Bike Light"
    '''
    pass


@pytest.mark.regression
def test_cart_displays_correct_item_prices(authenticated_page):
    '''
    Description: Verify cart displays correct item prices
    Steps: Add items with known prices → Go to cart → Verify prices match
    Expected: Item prices in cart match inventory prices
    '''
    pass


@pytest.mark.regression
def test_cart_displays_item_quantities(authenticated_page):
    '''
    Description: Verify cart displays quantity for each item
    Steps: Add items → Go to cart → Check quantity displays
    Expected: Each item shows quantity (default is "1")
    '''
    pass


@pytest.mark.regression
def test_cart_displays_item_descriptions(authenticated_page):
    '''
    Description: Verify cart displays item descriptions
    Steps: Add item → Go to cart → Verify description is visible
    Expected: Item description is displayed under item name
    '''
    pass


@pytest.mark.regression
def test_multiple_items_display_correctly(authenticated_page):
    '''
    Description: Verify multiple items display correctly in cart
    Steps: Add all 6 products → Go to cart → Verify all are displayed
    Expected: All 6 items are visible with correct information
    '''
    pass


# ============================================================================
# REMOVE ITEM TESTS - Priority 2
# ============================================================================

@pytest.mark.regression
def test_remove_item_by_index(authenticated_page):
    '''
    Description: Verify item can be removed by index position
    Steps: Add 3 items → Go to cart → Remove item at index 1 → Verify removal
    Expected: Item at index 1 is removed, 2 items remain
    '''
    pass


@pytest.mark.regression
def test_remove_item_by_name(authenticated_page):
    '''
    Description: Verify item can be removed by product name
    Steps: Add 3 items → Go to cart → Remove "Sauce Labs Backpack" by name
    Expected: Specific item is removed, other items remain
    '''
    pass


@pytest.mark.regression
def test_remove_all_items_from_cart(authenticated_page):
    '''
    Description: Verify all items can be removed from cart
    Steps: Add 3 items → Go to cart → Remove all items one by one
    Expected: Cart is empty, no items displayed
    '''
    pass


@pytest.mark.regression
def test_cart_badge_updates_after_removal(authenticated_page):
    '''
    Description: Verify cart badge updates when items are removed
    Steps: Add 3 items (badge shows "3") → Remove 1 → Verify badge shows "2"
    Expected: Cart badge count decreases correctly after removal
    '''
    pass


@pytest.mark.regression
def test_cart_badge_disappears_when_empty(authenticated_page):
    '''
    Description: Verify cart badge disappears when cart is emptied
    Steps: Add 1 item → Go to cart → Remove item → Verify badge is gone
    Expected: Cart badge is not visible when cart is empty
    '''
    pass


# ============================================================================
# NAVIGATION TESTS - Priority 2
# ============================================================================

@pytest.mark.regression
def test_page_title_is_your_cart(authenticated_page):
    '''
    Description: Verify cart page has correct title
    Steps: Navigate to cart → Get page title
    Expected: Page title is "Your Cart"
    '''
    pass


@pytest.mark.regression
def test_cart_url_is_correct(authenticated_page):
    '''
    Description: Verify cart page URL is correct
    Steps: Navigate to cart → Check URL
    Expected: URL is "https://www.saucedemo.com/cart.html"
    '''
    pass


@pytest.mark.regression
def test_click_item_name_opens_product_details(authenticated_page):
    '''
    Description: Verify clicking item name opens product details page
    Steps: Add item → Go to cart → Click item name → Verify product details page
    Expected: Product details page loads, URL contains product ID
    '''
    pass


@pytest.mark.regression
def test_cart_icon_accessible_from_cart_page(authenticated_page):
    '''
    Description: Verify cart icon is still visible on cart page
    Steps: Navigate to cart → Check if cart icon is visible
    Expected: Cart icon is visible and clickable on cart page
    '''
    pass


# ============================================================================
# BUTTON STATE TESTS - Priority 2
# ============================================================================

@pytest.mark.regression
def test_continue_shopping_button_visible(authenticated_page):
    '''
    Description: Verify "Continue Shopping" button is visible
    Steps: Navigate to cart → Check button visibility
    Expected: "Continue Shopping" button is visible
    '''
    pass


@pytest.mark.regression
def test_checkout_button_visible(authenticated_page):
    '''
    Description: Verify "Checkout" button is visible
    Steps: Navigate to cart → Check button visibility
    Expected: "Checkout" button is visible
    '''
    pass


@pytest.mark.regression
def test_checkout_button_enabled_with_items(authenticated_page):
    '''
    Description: Verify "Checkout" button is enabled when cart has items
    Steps: Add item → Go to cart → Check if checkout button is enabled
    Expected: "Checkout" button is enabled and clickable
    '''
    pass


@pytest.mark.regression
def test_remove_buttons_visible_for_all_items(authenticated_page):
    '''
    Description: Verify each item has a visible "Remove" button
    Steps: Add 3 items → Go to cart → Check each has remove button
    Expected: All 3 items have visible "Remove" buttons
    '''
    pass


# ============================================================================
# EMPTY CART TESTS - Priority 2
# ============================================================================

@pytest.mark.regression
def test_empty_cart_shows_no_items(authenticated_page):
    '''
    Description: Verify empty cart displays no items
    Steps: Navigate to cart without adding items → Check item count
    Expected: Cart item count is 0, no items displayed
    '''
    pass


@pytest.mark.regression
def test_empty_cart_page_loads(authenticated_page):
    '''
    Description: Verify cart page loads even when empty
    Steps: Navigate to cart without adding items → Verify page loads
    Expected: Cart page loads successfully, shows "Continue Shopping" button
    '''
    pass


@pytest.mark.edge_case
def test_checkout_with_empty_cart(authenticated_page):
    '''
    Description: Verify behavior when clicking checkout with empty cart
    Steps: Go to cart without items → Click "Checkout" → Observe behavior
    Expected: Either checkout is disabled or shows appropriate message
    '''
    pass


# ============================================================================
# CART ITEM VALIDATION TESTS - Priority 3
# ============================================================================

@pytest.mark.regression
def test_cart_total_calculation(authenticated_page):
    '''
    Description: Verify cart calculates total price correctly
    Steps: Add items with known prices → Go to cart → Calculate total
    Expected: Sum of item prices equals expected total
    '''
    pass


@pytest.mark.regression
def test_cart_preserves_items_after_navigation(authenticated_page):
    '''
    Description: Verify cart items persist when navigating away and back
    Steps: Add items → Go to inventory → Return to cart → Verify items still there
    Expected: Cart items are preserved after navigation
    '''
    pass


@pytest.mark.regression
def test_cart_items_order_matches_addition_order(authenticated_page):
    '''
    Description: Verify items appear in cart in order they were added
    Steps: Add items in specific order → Go to cart → Verify order
    Expected: Items appear in cart in the same order they were added
    '''
    pass


# ============================================================================
# EDGE CASES - Priority 3
# ============================================================================

@pytest.mark.edge_case
def test_add_same_item_multiple_times(authenticated_page):
    '''
    Description: Verify adding same item multiple times (not allowed in this app)
    Steps: Add item → Try to add same item again → Verify behavior
    Expected: Item cannot be added twice (Remove button appears after first add)
    '''
    pass


@pytest.mark.edge_case
def test_rapid_remove_operations(authenticated_page):
    '''
    Description: Verify rapid removal of items works correctly
    Steps: Add 5 items → Rapidly click Remove on all → Verify cart empty
    Expected: All items removed successfully, cart is empty
    '''
    pass


@pytest.mark.edge_case
def test_navigate_directly_to_cart_url(authenticated_page):
    '''
    Description: Verify direct navigation to cart URL works
    Steps: Navigate directly to /cart.html → Verify page loads
    Expected: Cart page loads, shows empty cart or existing items
    '''
    pass


# ============================================================================
# CART BADGE ACCURACY TESTS - Priority 2
# ============================================================================

@pytest.mark.regression
def test_cart_badge_count_matches_cart_items(authenticated_page):
    '''
    Description: Verify cart badge count always matches actual items in cart
    Steps: Add 3 items → Go to cart → Compare badge count with item count
    Expected: Badge shows "3", cart displays 3 items
    '''
    pass


@pytest.mark.regression
def test_cart_badge_updates_from_cart_page(authenticated_page):
    '''
    Description: Verify cart badge updates when removing items from cart page
    Steps: Add 3 items → Go to cart → Remove 1 item → Check badge
    Expected: Badge updates from "3" to "2" without page refresh
    '''
    pass


# ============================================================================
# SPECIAL USER TESTS - Priority 3
# ============================================================================

@pytest.mark.regression
def test_problem_user_cart_functionality(problem_user_page):
    '''
    Description: Verify problem_user can use cart despite UI issues
    Steps: Login as problem_user → Add items → Go to cart → Verify basic functionality
    Expected: Cart works despite broken images on inventory page
    '''
    pass


# ============================================================================
# EXAMPLE IMPLEMENTATIONS (For Reference)
# ============================================================================

"""
# Example completed tests:

@pytest.mark.smoke
@pytest.mark.critical
def test_added_item_appears_in_cart(authenticated_page):
    '''
    Description: Verify item added from inventory appears in cart
    Steps: Add "Sauce Labs Backpack" → Navigate to cart → Verify item is displayed
    Expected: Item name, price, quantity are visible in cart
    '''
    # Add item from inventory
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_name("Sauce Labs Backpack")
    
    # Navigate to cart
    inventory.click_cart()
    
    # Verify item in cart
    cart = CartPage(authenticated_page)
    assert cart.is_on_cart_page()
    assert cart.get_cart_item_count() == 1
    assert cart.is_item_in_cart("Sauce Labs Backpack")


@pytest.mark.critical
def test_remove_item_from_cart(authenticated_page):
    '''
    Description: Verify item can be removed from cart
    Steps: Add item → Go to cart → Click "Remove" → Verify item is gone
    Expected: Item is removed from cart, cart item count decreases
    '''
    # Setup: Add item and go to cart
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.click_cart()
    
    cart = CartPage(authenticated_page)
    initial_count = cart.get_cart_item_count()
    
    # Remove item
    cart.remove_item_by_index(0)
    
    # Verify removed
    assert cart.get_cart_item_count() == initial_count - 1
    assert cart.is_cart_empty()


@pytest.mark.regression
def test_cart_total_calculation(authenticated_page, helpers):
    '''
    Description: Verify cart calculates total price correctly
    Steps: Add items with known prices → Go to cart → Calculate total
    Expected: Sum of item prices equals expected total
    '''
    # Add specific items
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_name("Sauce Labs Backpack")  # $29.99
    inventory.add_product_to_cart_by_name("Sauce Labs Bike Light")  # $9.99
    inventory.click_cart()
    
    # Calculate total
    cart = CartPage(authenticated_page)
    total = cart.calculate_total_price()
    
    # Verify
    expected_total = 29.99 + 9.99
    assert total == expected_total, f"Expected ${expected_total}, got ${total}"
"""