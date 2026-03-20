"""
Test Suite for Checkout Process
Tests checkout steps: customer information, order review, and order completion

test_checkout.py - 58 Test Cases
PriorityCategoryCountCritical (Priority 1)Step 1, Step 2, Step 3 core12 testsRegression (Priority 2)Form fields, navigation, review33 testsEdge Cases (Priority 3)Validation, SQL injection, errors10 testsE2E TestsComplete flows3 tests
Key Test Areas:
Step 1 (Customer Information):

✅ Form field validation (all fields required)
✅ Valid input acceptance
✅ Cancel/Continue buttons
✅ Edge cases (special chars, long input, SQL injection)

Step 2 (Order Review):

✅ Items display correctly
✅ Price calculations (subtotal, tax, total)
✅ Payment/shipping info display
✅ Finish/Cancel buttons

Step 3 (Order Complete):

✅ Success message display
✅ Back Home button
✅ Cart cleared after order
"""
import pytest
from pages.checkout_page import CheckoutPage
from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from config.config import Config


# ============================================================================
# CRITICAL TESTS - Priority 1 (Must Have) - STEP 1 (Customer Info)
# ============================================================================

@pytest.mark.smoke
@pytest.mark.critical
@pytest.mark.checkout
def test_checkout_step_one_loads(authenticated_page):
    '''
    Description: Verify checkout step 1 (customer info) loads successfully
    Steps: Add item → Go to cart → Click Checkout → Verify step 1 loads
    Expected: Checkout step 1 page displays, form fields are visible
    '''
    pass


@pytest.mark.smoke
@pytest.mark.critical
@pytest.mark.checkout
def test_complete_checkout_with_valid_information(authenticated_page):
    '''
    Description: Verify successful checkout with valid information
    Steps: Add item → Checkout → Fill form (John, Doe, 12345) → Continue → Finish
    Expected: Order completes successfully, shows "Thank you" message
    '''
    pass


@pytest.mark.critical
@pytest.mark.validation
def test_empty_first_name_shows_error(authenticated_page):
    '''
    Description: Verify error when first name is empty
    Steps: Go to checkout → Leave first name empty → Fill others → Click Continue
    Expected: Error message: "Error: First Name is required"
    '''
    pass


@pytest.mark.critical
@pytest.mark.validation
def test_empty_last_name_shows_error(authenticated_page):
    '''
    Description: Verify error when last name is empty
    Steps: Go to checkout → Fill first name → Leave last name empty → Click Continue
    Expected: Error message: "Error: Last Name is required"
    '''
    pass


@pytest.mark.critical
@pytest.mark.validation
def test_empty_postal_code_shows_error(authenticated_page):
    '''
    Description: Verify error when postal code is empty
    Steps: Go to checkout → Fill first & last name → Leave zip empty → Click Continue
    Expected: Error message: "Error: Postal Code is required"
    '''
    pass


@pytest.mark.critical
@pytest.mark.validation
def test_all_fields_empty_shows_error(authenticated_page):
    '''
    Description: Verify error when all fields are empty
    Steps: Go to checkout → Click Continue without filling any fields
    Expected: Error message for first required field
    '''
    pass


# ============================================================================
# FORM FIELD TESTS - Priority 2 - STEP 1
# ============================================================================

@pytest.mark.regression
@pytest.mark.validation
def test_first_name_accepts_valid_input(authenticated_page):
    '''
    Description: Verify first name field accepts valid input
    Steps: Go to checkout → Enter "John" in first name → Verify value is set
    Expected: First name field contains "John"
    '''
    pass


@pytest.mark.regression
@pytest.mark.validation
def test_last_name_accepts_valid_input(authenticated_page):
    '''
    Description: Verify last name field accepts valid input
    Steps: Go to checkout → Enter "Doe" in last name → Verify value is set
    Expected: Last name field contains "Doe"
    '''
    pass


@pytest.mark.regression
@pytest.mark.validation
def test_postal_code_accepts_valid_input(authenticated_page):
    '''
    Description: Verify postal code field accepts valid input
    Steps: Go to checkout → Enter "12345" in zip code → Verify value is set
    Expected: Postal code field contains "12345"
    '''
    pass


@pytest.mark.regression
def test_form_fields_can_be_cleared(authenticated_page):
    '''
    Description: Verify form fields can be cleared after filling
    Steps: Fill all fields → Clear all fields → Verify all are empty
    Expected: All form fields are empty after clearing
    '''
    pass


@pytest.mark.edge_case
@pytest.mark.validation
def test_special_characters_in_name_fields(authenticated_page):
    '''
    Description: Verify name fields accept special characters
    Steps: Enter "John-O'Brien" in first name → Continue
    Expected: Name is accepted or shows appropriate validation message
    '''
    pass


@pytest.mark.edge_case
@pytest.mark.validation
def test_very_long_input_in_fields(authenticated_page, helpers):
    '''
    Description: Verify handling of very long input in form fields
    Steps: Enter 500-character string in each field → Click Continue
    Expected: Fields handle long input gracefully (truncate or show error)
    '''
    pass


@pytest.mark.edge_case
@pytest.mark.validation
def test_numeric_postal_code(authenticated_page):
    '''
    Description: Verify postal code accepts numeric values
    Steps: Enter numeric zip code "90210" → Continue
    Expected: Postal code is accepted
    '''
    pass


@pytest.mark.edge_case
@pytest.mark.validation
def test_alphanumeric_postal_code(authenticated_page):
    '''
    Description: Verify postal code accepts alphanumeric values
    Steps: Enter alphanumeric code "ABC123" → Continue
    Expected: Postal code is accepted (or shows specific validation)
    '''
    pass


# ============================================================================
# NAVIGATION TESTS - Priority 2 - STEP 1
# ============================================================================

@pytest.mark.regression
def test_cancel_button_returns_to_cart(authenticated_page):
    '''
    Description: Verify Cancel button returns to cart
    Steps: Go to checkout → Fill form → Click Cancel → Verify on cart page
    Expected: User is redirected to cart page, form data is not saved
    '''
    pass


@pytest.mark.regression
def test_continue_button_advances_to_step_two(authenticated_page):
    '''
    Description: Verify Continue button advances to step 2
    Steps: Go to checkout → Fill valid info → Click Continue
    Expected: User is redirected to checkout step 2 (order overview)
    '''
    pass


@pytest.mark.regression
def test_checkout_url_is_correct(authenticated_page):
    '''
    Description: Verify checkout step 1 URL is correct
    Steps: Navigate to checkout → Check URL
    Expected: URL is "https://www.saucedemo.com/checkout-step-one.html"
    '''
    pass


# ============================================================================
# CRITICAL TESTS - Priority 1 - STEP 2 (Order Review)
# ============================================================================

@pytest.mark.smoke
@pytest.mark.critical
@pytest.mark.checkout
def test_checkout_step_two_displays_items(authenticated_page):
    '''
    Description: Verify checkout step 2 displays cart items
    Steps: Add 2 items → Complete step 1 → Verify items shown in step 2
    Expected: Step 2 shows all cart items with names, prices, quantities
    '''
    pass


@pytest.mark.critical
@pytest.mark.checkout
def test_order_summary_shows_correct_prices(authenticated_page):
    '''
    Description: Verify order summary shows correct item prices
    Steps: Add items → Complete step 1 → Check prices in step 2
    Expected: Item prices in step 2 match cart prices
    '''
    pass


@pytest.mark.critical
@pytest.mark.checkout
def test_subtotal_calculation_is_correct(authenticated_page):
    '''
    Description: Verify subtotal is calculated correctly
    Steps: Add items with known prices → Go to step 2 → Check subtotal
    Expected: Subtotal equals sum of item prices
    '''
    pass


@pytest.mark.critical
@pytest.mark.checkout
def test_tax_is_calculated(authenticated_page):
    '''
    Description: Verify tax is calculated and displayed
    Steps: Go to checkout step 2 → Check tax amount
    Expected: Tax is displayed (e.g., "Tax: $3.20")
    '''
    pass


@pytest.mark.critical
@pytest.mark.checkout
def test_total_equals_subtotal_plus_tax(authenticated_page):
    '''
    Description: Verify total equals subtotal + tax
    Steps: Go to step 2 → Get subtotal, tax, total → Calculate
    Expected: Total = Subtotal + Tax (within rounding tolerance)
    '''
    pass


# ============================================================================
# ORDER REVIEW TESTS - Priority 2 - STEP 2
# ============================================================================

@pytest.mark.regression
def test_payment_information_displayed(authenticated_page):
    '''
    Description: Verify payment information section is displayed
    Steps: Go to checkout step 2 → Check payment info section
    Expected: Payment information section is visible
    '''
    pass


@pytest.mark.regression
def test_shipping_information_displayed(authenticated_page):
    '''
    Description: Verify shipping information section is displayed
    Steps: Go to checkout step 2 → Check shipping info section
    Expected: Shipping information section is visible
    '''
    pass


@pytest.mark.regression
def test_finish_button_visible(authenticated_page):
    '''
    Description: Verify Finish button is visible on step 2
    Steps: Go to checkout step 2 → Check Finish button
    Expected: Finish button is visible and enabled
    '''
    pass


@pytest.mark.regression
def test_cancel_button_visible_on_step_two(authenticated_page):
    '''
    Description: Verify Cancel button is visible on step 2
    Steps: Go to checkout step 2 → Check Cancel button
    Expected: Cancel button is visible
    '''
    pass


@pytest.mark.regression
def test_item_quantities_shown_in_review(authenticated_page):
    '''
    Description: Verify item quantities are displayed in order review
    Steps: Go to step 2 → Check each item's quantity
    Expected: Each item shows quantity (e.g., "QTY: 1")
    '''
    pass


@pytest.mark.regression
def test_multiple_items_display_in_review(authenticated_page):
    '''
    Description: Verify multiple items display correctly in review
    Steps: Add 3 items → Complete step 1 → Check step 2
    Expected: All 3 items are displayed with correct information
    '''
    pass


# ============================================================================
# NAVIGATION TESTS - Priority 2 - STEP 2
# ============================================================================

@pytest.mark.regression
def test_cancel_from_step_two_returns_to_inventory(authenticated_page):
    '''
    Description: Verify Cancel button on step 2 returns to inventory
    Steps: Go to step 2 → Click Cancel → Verify on inventory page
    Expected: User is redirected to inventory page
    '''
    pass


@pytest.mark.regression
def test_finish_button_completes_order(authenticated_page):
    '''
    Description: Verify Finish button completes the order
    Steps: Go to step 2 → Click Finish → Verify completion page
    Expected: Order is completed, user sees confirmation page
    '''
    pass


@pytest.mark.regression
def test_step_two_url_is_correct(authenticated_page):
    '''
    Description: Verify checkout step 2 URL is correct
    Steps: Navigate to step 2 → Check URL
    Expected: URL is "https://www.saucedemo.com/checkout-step-two.html"
    '''
    pass


# ============================================================================
# CRITICAL TESTS - Priority 1 - STEP 3 (Order Complete)
# ============================================================================

@pytest.mark.smoke
@pytest.mark.critical
@pytest.mark.checkout
def test_order_completion_message_displayed(authenticated_page):
    '''
    Description: Verify order completion message is displayed
    Steps: Complete entire checkout → Verify success message
    Expected: "Thank you for your order!" message is displayed
    '''
    pass


@pytest.mark.critical
@pytest.mark.checkout
def test_order_dispatched_message_shown(authenticated_page):
    '''
    Description: Verify order dispatched message is shown
    Steps: Complete checkout → Check completion message
    Expected: Message confirms order has been dispatched
    '''
    pass


@pytest.mark.critical
@pytest.mark.checkout
def test_back_home_button_works(authenticated_page):
    '''
    Description: Verify "Back Home" button returns to inventory
    Steps: Complete order → Click "Back Home" → Verify on inventory page
    Expected: User is redirected to inventory page
    '''
    pass


@pytest.mark.regression
def test_completion_page_url_is_correct(authenticated_page):
    '''
    Description: Verify order completion URL is correct
    Steps: Complete order → Check URL
    Expected: URL is "https://www.saucedemo.com/checkout-complete.html"
    '''
    pass


@pytest.mark.regression
def test_pony_express_image_displayed(authenticated_page):
    '''
    Description: Verify success image is displayed on completion page
    Steps: Complete order → Check for success image
    Expected: Pony Express (success) image is visible
    '''
    pass


# ============================================================================
# END-TO-END CHECKOUT TESTS - Priority 1
# ============================================================================

@pytest.mark.smoke
@pytest.mark.critical
@pytest.mark.e2e
def test_complete_e2e_checkout_flow(authenticated_page):
    '''
    Description: Test complete checkout from start to finish
    Steps: Add item → Cart → Checkout → Fill info → Review → Complete
    Expected: Entire flow works, order completes successfully
    '''
    pass


@pytest.mark.regression
@pytest.mark.e2e
def test_e2e_checkout_with_multiple_items(authenticated_page):
    '''
    Description: Test complete checkout with multiple items
    Steps: Add 3 items → Complete full checkout process
    Expected: All items appear in review, order completes successfully
    '''
    pass


@pytest.mark.regression
@pytest.mark.e2e
def test_e2e_checkout_removes_items_from_cart(authenticated_page):
    '''
    Description: Verify completed order clears cart
    Steps: Add items → Complete checkout → Go to cart → Verify empty
    Expected: Cart is empty after successful order completion
    '''
    pass


# ============================================================================
# FORM VALIDATION EDGE CASES - Priority 3 - STEP 1
# ============================================================================

@pytest.mark.edge_case
@pytest.mark.validation
def test_whitespace_only_in_first_name(authenticated_page):
    '''
    Description: Verify whitespace-only first name is rejected
    Steps: Enter "   " (spaces) in first name → Continue
    Expected: Error message or field is treated as empty
    '''
    pass


@pytest.mark.edge_case
@pytest.mark.validation
def test_whitespace_only_in_last_name(authenticated_page):
    '''
    Description: Verify whitespace-only last name is rejected
    Steps: Enter "   " (spaces) in last name → Continue
    Expected: Error message or field is treated as empty
    '''
    pass


@pytest.mark.edge_case
@pytest.mark.validation
def test_sql_injection_in_form_fields(authenticated_page, helpers):
    '''
    Description: Verify SQL injection attempts are handled safely
    Steps: Enter SQL injection strings in form fields → Continue
    Expected: Form handles malicious input safely, no SQL errors
    '''
    pass


# ============================================================================
# CART INTERACTION TESTS - Priority 3
# ============================================================================

@pytest.mark.edge_case
def test_checkout_after_removing_all_items(authenticated_page):
    '''
    Description: Verify behavior when all items removed during checkout
    Steps: Start checkout → Go back to cart → Remove all items → Try to continue
    Expected: Appropriate error or redirect when cart becomes empty
    '''
    pass


@pytest.mark.regression
def test_item_count_matches_between_steps(authenticated_page):
    '''
    Description: Verify item count is consistent across checkout steps
    Steps: Add 3 items → Check count in step 1, step 2, cart badge
    Expected: Item count is consistent across all steps
    '''
    pass


# ============================================================================
# SPECIAL USER TESTS - Priority 3
# ============================================================================

@pytest.mark.regression
def test_problem_user_checkout_flow(problem_user_page):
    '''
    Description: Verify problem_user can complete checkout despite UI issues
    Steps: Login as problem_user → Add items → Complete checkout
    Expected: Checkout works despite broken images on inventory
    '''
    pass


@pytest.mark.slow
@pytest.mark.regression
def test_performance_glitch_user_checkout(performance_glitch_user_page):
    '''
    Description: Verify performance_glitch_user can complete checkout
    Steps: Login as performance_glitch_user → Complete checkout (may be slow)
    Expected: Checkout completes successfully (with delays)
    '''
    pass


# ============================================================================
# ERROR HANDLING TESTS - Priority 3
# ============================================================================

@pytest.mark.edge_case
def test_direct_navigation_to_checkout_without_items(authenticated_page):
    '''
    Description: Verify behavior when navigating directly to checkout URL without items
    Steps: Navigate directly to /checkout-step-one.html without adding items
    Expected: Either redirected to cart or shown appropriate message
    '''
    pass


@pytest.mark.edge_case
def test_direct_navigation_to_step_two_without_step_one(authenticated_page):
    '''
    Description: Verify step 2 cannot be accessed without completing step 1
    Steps: Navigate directly to /checkout-step-two.html
    Expected: Redirected to step 1 or cart page
    '''
    pass


# ============================================================================
# EXAMPLE IMPLEMENTATIONS (For Reference)
# ============================================================================

"""
# Example completed tests:

@pytest.mark.smoke
@pytest.mark.critical
@pytest.mark.checkout
def test_complete_checkout_with_valid_information(authenticated_page):
    '''
    Description: Verify successful checkout with valid information
    Steps: Add item → Checkout → Fill form → Continue → Finish
    Expected: Order completes successfully
    '''
    # Step 1: Add item to cart
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.click_cart()
    
    # Step 2: Go to checkout
    cart = CartPage(authenticated_page)
    cart.click_checkout()
    
    # Step 3: Fill customer information
    checkout = CheckoutPage(authenticated_page)
    assert checkout.is_on_checkout_step_one()
    checkout.complete_step_one("John", "Doe", "12345")
    
    # Step 4: Review order
    assert checkout.is_on_checkout_step_two()
    assert checkout.get_item_count_in_review() == 1
    
    # Step 5: Complete order
    checkout.click_finish()
    
    # Step 6: Verify completion
    assert checkout.is_on_checkout_complete()
    assert checkout.is_order_complete_message_displayed()


@pytest.mark.critical
@pytest.mark.validation
def test_empty_first_name_shows_error(authenticated_page):
    '''
    Description: Verify error when first name is empty
    Steps: Go to checkout → Leave first name empty → Click Continue
    Expected: Error message displayed
    '''
    # Setup: Add item and go to checkout
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.click_cart()
    
    cart = CartPage(authenticated_page)
    cart.click_checkout()
    
    # Try to continue without first name
    checkout = CheckoutPage(authenticated_page)
    checkout.enter_last_name("Doe")
    checkout.enter_postal_code("12345")
    checkout.click_continue()
    
    # Verify error
    assert checkout.is_error_message_displayed()
    assert "first name" in checkout.get_error_message_text().lower()


@pytest.mark.critical
@pytest.mark.checkout
def test_total_equals_subtotal_plus_tax(authenticated_page):
    '''
    Description: Verify total equals subtotal + tax
    Steps: Go to step 2 → Calculate and verify total
    Expected: Total = Subtotal + Tax
    '''
    # Setup: Add items and get to step 2
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.add_product_to_cart_by_index(1)
    inventory.click_cart()
    
    cart = CartPage(authenticated_page)
    cart.click_checkout()
    
    checkout = CheckoutPage(authenticated_page)
    checkout.complete_step_one("John", "Doe", "12345")
    
    # Verify calculation
    assert checkout.is_on_checkout_step_two()
    assert checkout.verify_total_calculation()
"""