"""
============================================================================
PROJECT-LEVEL CONFTEST.PY - Test Fixtures
============================================================================
Location: tests/conftest.py

This file contains ALL test fixtures for this project.
Available to all test files in the tests/ directory.

Works with the GLOBAL conftest.py in project root for:
- Screenshot handling
- Test results organization
- Logging and reporting

Add fixtures here as your project grows!

Special User Page Fixtures (Login and Return Page):
pythonproblem_user_page
performance_glitch_user_page
error_user_page
visual_user_page

User Credential Fixtures (Return Dict):
pythonvalid_credentials
invalid_user
locked_out_user
problem_user
performance_glitch_user
error_user
visual_user
invalid_credentials

Inventory Fixtures:
pythoninventory_page_obj
inventory_with_items_in_cart
inventory_sorted_by_price

Cart Fixtures:
pythoncart_page_empty
cart_page_with_one_item
cart_page_with_multiple_items
cart_page_obj

Checkout Step 1 Fixtures:
pythoncheckout_step_one
checkout_step_one_with_multiple_items

Checkout Step 2 Fixtures:
pythoncheckout_step_two
checkout_step_two_with_multiple_items

Checkout Step 3 Fixture:
pythoncheckout_complete

Checkout Data Fixtures:
pythonvalid_checkout_info
alternative_checkout_info
invalid_checkout_info_empty_first_name
invalid_checkout_info_empty_last_name
invalid_checkout_info_empty_postal_code

Cleanup Fixture:
pythonclear_cart_after_test  # Only ONE autouse cleanup
============================================================================
"""

import pytest
import random
from playwright.sync_api import Page

# Import your page objects
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

# Import config
from config.config import Config

# Uncomment as you create these page objects:
# from pages.login_page import LoginPage
# from pages.dashboard_page import DashboardPage
# from pages.registration_page import RegistrationPage
# from pages.contact_form_page import ContactFormPage
# from pages.search_page import SearchPage
# from pages.product_page import ProductPage
# from pages.cart_page import CartPage
# from pages.checkout_page import CheckoutPage
# from pages.profile_page import ProfilePage

# Import utilities (if you have them)
# from utils.helpers import Helpers

# ============================================================================
# BASIC PAGE OBJECT FIXTURES
# ============================================================================

@pytest.fixture
def home_page_obj(page: Page) -> HomePage:
    """
    Provides HomePage instance with automatic navigation.
    
    Usage:
        def home_page_obj(home_page: HomePage):
            home_page_obj.search_for_product("hammer")
            assert home_page_obj.get_product_count() > 0
    """
    home_page_obj = HomePage(page)
    #page.goto(Config.BASE_URL)
    home_page_obj.navigate_to(home_page_obj.base_page_url)
    
    return home_page_obj


@pytest.fixture
def login_page_obj(page: Page) -> LoginPage:
    """
    Start at login page (unauthenticated)
    Fixture that returns LoginPage object at login URL
    This fixture gives you a ready-to-use LoginPage
    Use for: Login tests
    """
    login_page_obj = LoginPage(page)
    login_page_obj.navigate_to_login_page()
    
    return login_page_obj  # Return LoginPage object for tests that need to interact ONLY with login page (NOT with other pages)


@pytest.fixture
def authenticated_page(page: Page) -> Page:
    """
    Start at inventory page (already logged in)
    Fixture that logs in with valid credentials and returns page
    Use for: Tests that need to skip login (inventory, cart, checkout tests)
    """
    login = LoginPage(page)
    login.navigate_to_login_page()
    login.login_with_valid_credentials()
    
    return page  # Return page object for next page objects (Other pages need Page object to initialize)


@pytest.fixture
def problem_user_page(page: Page) -> Page:
    """Fixture that logs in with problem_user and returns page
    Fixture that logs in with problem_user and returns page
    
    Problem user has known UI issues:
    - All product images show 404 error
    - Other visual bugs
    
    Use for: Tests verifying problem_user bugs
    """
    login = LoginPage(page)
    login.navigate_to_login_page()
    login.login(Config.PROBLEM_USER, Config.VALID_PASSWORD)
    return page


@pytest.fixture
def performance_glitch_user_page(page: Page) -> Page:
    """Fixture that logs in with performance_glitch_user and returns page
    Performance glitch user has:
    - Slow page loads
    - Delayed responses
    Use for: Performance tests
    """
    login = LoginPage(page)
    login.navigate_to_login_page()
    login.login(Config.PERFORMANCE_GLITCH_USER, Config.VALID_PASSWORD)
    return page


@pytest.fixture
def error_user_page(login_page_obj: LoginPage) -> Page:
    """Fixture that logs in with error_user and returns page
    Error user may have:
    - Random errors during checkout
    - Product sorting issues
    
    Use for: Error handling tests
    """
    #login = LoginPage(page)
    #login.navigate_to_login_page()
    login_page_obj.login(Config.ERROR_USER, Config.VALID_PASSWORD)
    return login_page_obj.page


@pytest.fixture
def visual_user_page(page: Page) -> Page:
    """Fixture that logs in with visual_user and returns page
    
    Visual user has:
    - Misaligned UI elements
    - Shifted cart icon
    - Wrong images
    
    Use for: Visual regression tests
    """
    login = LoginPage(page)
    login.navigate_to_login_page()
    login.login(Config.VISUAL_USER, Config.VALID_PASSWORD)
    return page



@pytest.fixture
def checkout_page_step_one(authenticated_page: Page) -> CheckoutPage:
    """
    Fixture that adds items to cart and navigates to checkout step 1
    Use for: Checkout form tests
    """
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.click_cart()
    
    cart = CartPage(authenticated_page)
    cart.click_checkout()
    
    return CheckoutPage(authenticated_page)


@pytest.fixture
def checkout_page_step_two(authenticated_page: Page) -> CheckoutPage:
    """
    Fixture that completes checkout step 1 and navigates to step 2
    Use for: Order review tests
    """
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.click_cart()
    
    cart = CartPage(authenticated_page)
    cart.click_checkout()
    
    checkout = CheckoutPage(authenticated_page)
    checkout.complete_step_one("John", "Doe", "12345")
    
    return checkout



# ==================== USER CREDENTIALS FIXTURES ====================

@pytest.fixture
def valid_credentials() -> dict:
    """Standard user credentials"""
    return {
        "username": Config.get_valid_credentials()["email"],
        "password": Config.get_valid_credentials()["password"]
    }
    
@pytest.fixture
def invalid_user() -> dict:
    """Invalid user credentials"""
    return {
        "username": Config.INVALID_USER,
        "password": Config.VALID_PASSWORD
    }

@pytest.fixture
def locked_out_user() -> dict:
    """Locked out user credentials"""
    return {
        "username": Config.LOCKED_OUT_USER,
        "password": Config.VALID_PASSWORD
    }

@pytest.fixture
def problem_user() -> dict:
    """Problem user credentials"""
    return {
        "username": Config.PROBLEM_USER,
        "password": Config.VALID_PASSWORD
    }
    


@pytest.fixture
def performance_glitch_user():
    """Performance glitch user credentials"""
    return {
        "username": Config.PERFORMANCE_GLITCH_USER,
        "password": Config.VALID_PASSWORD
    }

@pytest.fixture
def error_user() -> dict:
    """Error user credentials"""
    return {
        "username": Config.ERROR_USER,
        "password": Config.VALID_PASSWORD
    }

@pytest.fixture
def visual_user():
    """Visual user credentials"""
    return {
        "username": Config.VISUAL_USER,
        "password": Config.VALID_PASSWORD
    }

@pytest.fixture
def invalid_credentials():
    """Invalid credentials for negative tests"""
    return {
        "username": "invalid_user",
        "password": "wrong_password"
    }


@pytest.fixture
def checkout_information() -> dict:
    """
    Fixture that returns valid checkout information
    Use for: Checkout tests
    """
    return {
        "first_name": "John",
        "last_name": "Doe",
        "postal_code": "12345"
    }

# ================================================================= #
# ==================== INVENTORY PAGE FIXTURES ==================== #
# ================================================================= #

@pytest.fixture
def inventory_page_obj(authenticated_page: Page) -> InventoryPage:
    """
    Fixture that returns InventoryPage object after login
    Use for: Inventory/product tests
    """
    inventory_page_obj = InventoryPage(authenticated_page)
    
    return inventory_page_obj


@pytest.fixture
def inventory_with_items_in_cart(authenticated_page: Page) -> InventoryPage:
    """
    Fixture that returns InventoryPage with 2 items already in cart
    
    Use for: Tests that need pre-populated cart
    """
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.add_product_to_cart_by_index(1)
    return inventory


@pytest.fixture
def inventory_sorted_by_price(authenticated_page: Page) -> InventoryPage:
    """
    Fixture that returns InventoryPage sorted by price (low to high)
    
    Use for: Tests that need sorted products
    """
    inventory = InventoryPage(authenticated_page)
    inventory.sort_price_low_to_high()
    return inventory


# ==================== CLEANUP FIXTURES ====================

@pytest.fixture(autouse=True)
def clear_cart_after_inventory_test(page: Page):
    """
    Fixture that clears cart after each inventory test
    Runs automatically after every test
    
    Use: Auto-cleanup to ensure test independence
    """
    yield  # Test runs here
    
    # Cleanup after test
    try:
        current_url = page.url
        if "inventory.html" in current_url or "cart.html" in current_url:
            inventory = InventoryPage(page)
            
            # Remove all items if cart has items
            if inventory.is_cart_badge_displayed():
                # Get count and remove all
                badge_count = int(inventory.get_cart_badge_count())
                for _ in range(badge_count):
                    if inventory.remove_buttons.count() > 0:
                        inventory.remove_buttons.first.click()
    except Exception as e:
        # Ignore cleanup errors (test might have failed before adding items)
        pass


# ==================== USAGE EXAMPLES ====================

"""
Example usage in test_inventory.py:

# Using authenticated_page (standard user)
def test_products_displayed(authenticated_page):
    inventory = InventoryPage(authenticated_page)
    assert inventory.get_product_count() == 6

# Using inventory_page_obj (cleaner)
def test_products_displayed(inventory_page_obj):
    assert inventory_page_obj.get_product_count() == 6

# Using problem_user_page
def test_problem_user_images(problem_user_page, helpers):
    inventory = InventoryPage(problem_user_page)
    images = inventory.product_images.all()
    src_list = [img.get_attribute("src") for img in images]
    assert helpers.are_all_images_same_source(src_list)

# Using inventory_with_items_in_cart
def test_cart_badge_shows_correct_count(inventory_with_items_in_cart):
    # Cart already has 2 items
    assert inventory_with_items_in_cart.get_cart_badge_count() == "2"

# Using performance_glitch_user_page
@pytest.mark.slow
def test_performance_user(performance_glitch_user_page):
    inventory = InventoryPage(performance_glitch_user_page)
    assert inventory.is_on_inventory_page()
"""




# ==================== UTILITY FIXTURES ====================

@pytest.fixture
def take_screenshot_on_failure(page: Page, request):
    """
    Fixture that takes screenshot on test failure
    Use: Add to test as parameter
    """
    yield
    if request.node.rep_call.failed:
        screenshot_name = f"failure_{request.node.name}.png"
        page.screenshot(path=f"screenshots/{screenshot_name}")


@pytest.fixture(autouse=True)
def clear_cart_after_test(page: Page):
    """
    Fixture that clears cart after each test (if logged in)
    Use: Runs automatically after every test
    """
    yield
    # Cleanup after test
    try:
        if "inventory.html" in page.url or "cart.html" in page.url:
            cart = CartPage(page)
            if cart.is_cart_badge_displayed():
                cart.navigate_to_cart_page()
                cart.remove_all_items()
    except:
        pass  # Ignore if not logged in or cart doesn't exist


# ============================================================================
# CART PAGE FIXTURES
# ============================================================================

@pytest.fixture
def cart_page_empty(authenticated_page: Page) -> CartPage:
    """
    Fixture that navigates to empty cart page
    Fixture that returns empty CartPage object
    Use for: Empty cart tests
    Use for: Tests that need to start with empty cart
    """
    cart = CartPage(authenticated_page)
    cart.navigate_to_cart_page()
    
    return cart


@pytest.fixture
def cart_page_with_one_item(authenticated_page: Page) -> CartPage:
    """
    Fixture that returns CartPage with 1 item already added
    
    Use for: Tests that need cart with single item
    """
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.click_cart()
    return CartPage(authenticated_page)


@pytest.fixture
def cart_page_with_multiple_items(authenticated_page: Page) -> CartPage:
    """
    Fixture that returns CartPage with 3 items already added
    
    Use for: Tests that need cart with multiple items
    """
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.add_product_to_cart_by_index(1)
    inventory.add_product_to_cart_by_index(2)
    inventory.click_cart()
    
    return CartPage(authenticated_page)


@pytest.fixture
def cart_page_obj(authenticated_page: Page) -> CartPage:
    """
    Fixture that returns CartPage object
    User must add items and navigate to cart manually
    
    Use for: Tests that need direct CartPage access
    """
    return CartPage(authenticated_page)


# ============================================================================
# CHECKOUT PAGE FIXTURES - STEP 1 (Customer Info)
# ============================================================================

@pytest.fixture
def checkout_step_one(authenticated_page: Page) -> CheckoutPage:
    """
    Fixture that navigates to checkout step 1 with 1 item in cart
    
    Use for: Checkout step 1 (customer information) tests
    """
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.click_cart()
    
    cart = CartPage(authenticated_page)
    cart.click_checkout()
    
    return CheckoutPage(authenticated_page)


@pytest.fixture
def checkout_step_one_with_multiple_items(authenticated_page: Page) -> CheckoutPage:
    """
    Fixture that navigates to checkout step 1 with 3 items in cart
    
    Use for: Checkout tests with multiple items
    """
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.add_product_to_cart_by_index(1)
    inventory.add_product_to_cart_by_index(2)
    inventory.click_cart()
    
    cart = CartPage(authenticated_page)
    cart.click_checkout()
    
    return CheckoutPage(authenticated_page)


# ============================================================================
# CHECKOUT PAGE FIXTURES - STEP 2 (Order Review)
# ============================================================================

@pytest.fixture
def checkout_step_two(authenticated_page: Page) -> CheckoutPage:
    """
    Fixture that completes step 1 and navigates to step 2 (order review)
    
    Use for: Checkout step 2 (order overview) tests
    """
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.click_cart()
    
    cart = CartPage(authenticated_page)
    cart.click_checkout()
    
    checkout = CheckoutPage(authenticated_page)
    checkout.complete_step_one("John", "Doe", "12345")
    
    return checkout


@pytest.fixture
def checkout_step_two_with_multiple_items(authenticated_page: Page) -> CheckoutPage:
    """
    Fixture that navigates to step 2 with 3 items
    
    Use for: Order review tests with multiple items
    """
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.add_product_to_cart_by_index(1)
    inventory.add_product_to_cart_by_index(2)
    inventory.click_cart()
    
    cart = CartPage(authenticated_page)
    cart.click_checkout()
    
    checkout = CheckoutPage(authenticated_page)
    checkout.complete_step_one("Jane", "Smith", "90210")
    
    return checkout


# ============================================================================
# CHECKOUT PAGE FIXTURES - STEP 3 (Complete)
# ============================================================================

@pytest.fixture
def checkout_complete(authenticated_page: Page) -> CheckoutPage:
    """
    Fixture that completes entire checkout and navigates to completion page
    
    Use for: Order completion tests
    """
    inventory = InventoryPage(authenticated_page)
    inventory.add_product_to_cart_by_index(0)
    inventory.click_cart()
    
    cart = CartPage(authenticated_page)
    cart.click_checkout()
    
    checkout = CheckoutPage(authenticated_page)
    checkout.complete_step_one("John", "Doe", "12345")
    checkout.click_finish()
    
    return checkout


# ============================================================================
# TEST DATA FIXTURES
# ============================================================================

@pytest.fixture
def valid_checkout_info() -> dict:
    """
    Fixture that returns valid checkout information
    
    Use for: Checkout tests that need customer data
    """
    return {
        "first_name": "John",
        "last_name": "Doe",
        "postal_code": "12345"
    }


@pytest.fixture
def alternative_checkout_info() -> dict:
    """
    Fixture that returns alternative checkout information
    
    Use for: Tests that need different customer data
    """
    return {
        "first_name": "Jane",
        "last_name": "Smith",
        "postal_code": "90210"
    }


@pytest.fixture
def invalid_checkout_info_empty_first_name() -> dict:
    """
    Fixture that returns checkout info with empty first name
    
    Use for: Negative validation tests
    """
    return {
        "first_name": "",
        "last_name": "Doe",
        "postal_code": "12345"
    }


@pytest.fixture
def invalid_checkout_info_empty_last_name() -> dict:
    """
    Fixture that returns checkout info with empty last name
    
    Use for: Negative validation tests
    """
    return {
        "first_name": "John",
        "last_name": "",
        "postal_code": "12345"
    }


@pytest.fixture
def invalid_checkout_info_empty_postal_code() -> dict:
    """
    Fixture that returns checkout info with empty postal code
    
    Use for: Negative validation tests
    """
    return {
        "first_name": "John",
        "last_name": "Doe",
        "postal_code": ""
    }


# ============================================================================
# USAGE EXAMPLES
# ============================================================================

"""
Example usage in test_cart.py:

# Using cart_page_with_one_item fixture
def test_remove_item(cart_page_with_one_item):
    # Cart already has 1 item
    cart_page_with_one_item.remove_item_by_index(0)
    assert cart_page_with_one_item.is_cart_empty()

# Using cart_page_with_multiple_items fixture
def test_cart_displays_all_items(cart_page_with_multiple_items):
    # Cart already has 3 items
    assert cart_page_with_multiple_items.get_cart_item_count() == 3


Example usage in test_checkout.py:

# Using checkout_step_one fixture
def test_empty_first_name_error(checkout_step_one):
    # Already at checkout step 1
    checkout_step_one.enter_last_name("Doe")
    checkout_step_one.enter_postal_code("12345")
    checkout_step_one.click_continue()
    assert checkout_step_one.is_error_message_displayed()

# Using checkout_step_two fixture
def test_order_review_displays_items(checkout_step_two):
    # Already at step 2 (order review)
    assert checkout_step_two.is_on_checkout_step_two()
    assert checkout_step_two.get_item_count_in_review() == 1

# Using valid_checkout_info fixture
def test_valid_checkout(checkout_step_one, valid_checkout_info):
    checkout_step_one.complete_step_one(
        valid_checkout_info["first_name"],
        valid_checkout_info["last_name"],
        valid_checkout_info["postal_code"]
    )
    assert checkout_step_one.is_on_checkout_step_two()

# Using checkout_complete fixture
def test_completion_message(checkout_complete):
    # Order already completed
    assert checkout_complete.is_on_checkout_complete()
    assert checkout_complete.is_order_complete_message_displayed()
"""



# Uncomment and customize as you add more pages:

# @pytest.fixture
# def login_page(page: Page) -> LoginPage:
#     """LoginPage instance"""
#     return LoginPage(page)


# @pytest.fixture
# def dashboard_page(page: Page) -> DashboardPage:
#     """DashboardPage instance"""
#     return DashboardPage(page)


# @pytest.fixture
# def registration_page(page: Page) -> RegistrationPage:
#     """Registration page instance"""
#     return RegistrationPage(page)


# @pytest.fixture
# def contact_form_page(page: Page) -> ContactFormPage:
#     """Contact form page instance"""
#     return ContactFormPage(page)


# @pytest.fixture
# def search_page(page: Page) -> SearchPage:
#     """Search page instance"""
#     return SearchPage(page)


# @pytest.fixture
# def product_page(page: Page) -> ProductPage:
#     """Product detail page instance"""
#     return ProductPage(page)


# @pytest.fixture
# def cart_page(page: Page) -> CartPage:
#     """Shopping cart page instance"""
#     return CartPage(page)


# @pytest.fixture
# def checkout_page(page: Page) -> CheckoutPage:
#     """Checkout page instance"""
#     return CheckoutPage(page)


# @pytest.fixture
# def profile_page(page: Page) -> ProfilePage:
#     """User profile page instance"""
#     return ProfilePage(page)


# ============================================================================
# AUTHENTICATION FIXTURES
# ============================================================================

# @pytest.fixture
# def valid_user() -> dict:
#     """
#     Returns valid user credentials from config.
#     
#     Usage:
#         def test_login(login_page: LoginPage, valid_user: dict):
#             login_page.login(valid_user["email"], valid_user["password"])
#     """
#     return {
#         "email": Config.TEST_USERNAME,
#         "password": Config.TEST_PASSWORD
#     }


# @pytest.fixture
# def invalid_user() -> dict:
#     """
#     Returns invalid credentials for negative tests.
#     
#     Usage:
#         def test_invalid_login(login_page: LoginPage, invalid_user: dict):
#             login_page.login(invalid_user["email"], invalid_user["password"])
#             login_page.verify_error_message()
#     """
#     return {
#         "email": "invalid@example.com",
#         "password": "wrongpassword"
#     }


# @pytest.fixture
# def authenticated_page(page: Page, login_page: LoginPage) -> Page:
#     """
#     Provides a page with user already logged in.
#     
#     IMPORTANT: This is for tests that REQUIRE authentication.
#     
#     Usage:
#         def test_dashboard(authenticated_page: Page):
#             # User is already logged in!
#             authenticated_page.goto(f"{Config.BASE_URL}/dashboard")
#             expect(authenticated_page.get_by_text("Welcome")).to_be_visible()
#     """
#     login_page.navigate()
#     login_page.login(Config.TEST_USERNAME, Config.TEST_PASSWORD)
#     
#     # Wait for successful login (adjust URL pattern as needed)
#     page.wait_for_url("**/dashboard", timeout=10000)
#     
#     return page


# @pytest.fixture
# def authenticated_home_page(authenticated_page: Page) -> HomePage:
#     """
#     Provides HomePage with user already logged in.
#     
#     Usage:
#         def test_search_while_logged_in(authenticated_home_page: HomePage):
#             authenticated_home_page.search_for_product("hammer")
#     """
#     authenticated_page.goto(Config.BASE_URL)
#     return HomePage(authenticated_page)


# ============================================================================
# TEST DATA FIXTURES
# ============================================================================

# @pytest.fixture
# def new_user_data() -> dict:
#     """
#     Generate random user data for registration tests.
#     
#     Usage:
#         def test_register(registration_page: RegistrationPage, new_user_data: dict):
#             registration_page.register(new_user_data)
#     """
#     return {
#         "email": f"test_{random.randint(10000, 99999)}@example.com",
#         "password": "Test123!@#",
#         "first_name": "Test",
#         "last_name": "User",
#         "phone": f"+1555{random.randint(1000000, 9999999)}"
#     }


# @pytest.fixture
# def valid_contact_data() -> dict:
#     """Valid data for contact form submission"""
#     return {
#         "name": "John Doe",
#         "email": f"contact_{random.randint(1000, 9999)}@example.com",
#         "subject": "Test Inquiry",
#         "message": "This is a test message for automated testing."
#     }


# @pytest.fixture
# def test_product() -> dict:
#     """Test product data for e-commerce tests"""
#     return {
#         "id": "PROD-001",
#         "name": "Test Product",
#         "price": 29.99,
#         "quantity": 2
#     }


# @pytest.fixture
# def checkout_data() -> dict:
#     """Valid checkout/payment data"""
#     return {
#         "billing_address": "123 Test Street",
#         "city": "Test City",
#         "state": "CA",
#         "zip": "12345",
#         "card_number": "4111111111111111",  # Test card
#         "cvv": "123",
#         "expiry": "12/25"
#     }


# ============================================================================
# HELPER FIXTURES
# ============================================================================

@pytest.fixture
def wait_for_animation(page: Page):
    """
    Provides a function to wait for CSS animations.
    
    Usage:
        def test_modal(home_page: HomePage, wait_for_animation):
            home_page.open_modal_button.click()
            wait_for_animation(500)  # Wait 500ms
            expect(home_page.modal).to_be_visible()
    """
    def wait(milliseconds: int = 300):
        page.wait_for_timeout(milliseconds)
    return wait


# @pytest.fixture
# def helpers():
#     """
#     Provides helper utilities.
#     
#     Usage:
#         def test_something(helpers: Helpers):
#             helpers.scroll_to_bottom(page)
#     """
#     from utils.helpers import Helpers
#     return Helpers()


# @pytest.fixture
# def test_file():
#     """
#     Sample file for upload tests.
#     Automatically cleaned up after test.
#     
#     Usage:
#         def test_upload(upload_page, test_file: str):
#             upload_page.upload_file(test_file)
#     """
#     import tempfile
#     import os
#     
#     # Create temporary test file
#     temp = tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False)
#     temp.write("Test file content for automated testing")
#     temp.close()
#     
#     yield temp.name
#     
#     # Cleanup after test
#     os.unlink(temp.name)


# ============================================================================
# PARAMETRIZED TEST DATA
# ============================================================================

@pytest.fixture(params=["hammer", "screwdriver", "pliers"])
def search_term(request):
    """
    Provides multiple search terms for parametrized tests.
    Test runs once for each parameter.
    
    Usage:
        def test_search_products(home_page: HomePage, search_term: str):
            # This test runs 3 times (hammer, screwdriver, pliers)
            home_page.search_for_product(search_term)
            assert home_page.get_product_count() > 0
    """
    return request.param





# @pytest.fixture(params=["Hand Tools", "Power Tools", "Other"])
# def category_name(request):
#     """Provides multiple category names for parametrized tests"""
#     return request.param


# @pytest.fixture(params=[
#     {"min": 10, "max": 50},
#     {"min": 50, "max": 100},
#     {"min": 100, "max": 200}
# ])
# def price_range(request):
#     """Provides multiple price ranges for parametrized tests"""
#     return request.param


# ============================================================================
# RESPONSIVE TESTING FIXTURES (if needed)
# ============================================================================

# @pytest.fixture
# def mobile_page(browser):
#     """Page with mobile viewport (iPhone)"""
#     context = browser.new_context(
#         viewport={"width": 375, "height": 667},
#         user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X)"
#     )
#     page = context.new_page()
#     yield page
#     context.close()


# @pytest.fixture
# def tablet_page(browser):
#     """Page with tablet viewport (iPad)"""
#     context = browser.new_context(
#         viewport={"width": 768, "height": 1024},
#         user_agent="Mozilla/5.0 (iPad; CPU OS 14_0 like Mac OS X)"
#     )
#     page = context.new_page()
#     yield page
#     context.close()


# @pytest.fixture
# def desktop_page(browser):
#     """Page with desktop viewport (1920x1080)"""
#     context = browser.new_context(
#         viewport={"width": 1920, "height": 1080}
#     )
#     page = context.new_page()
#     yield page
#     context.close()


# ============================================================================
# ADMIN FIXTURES (if project has admin panel)
# ============================================================================

# @pytest.fixture
# def admin_credentials() -> dict:
#     """Admin user credentials"""
#     return {
#         "email": Config.ADMIN_USERNAME,
#         "password": Config.ADMIN_PASSWORD
#     }


# @pytest.fixture
# def admin_authenticated_page(page: Page, login_page: LoginPage, admin_credentials: dict) -> Page:
#     """Pre-authenticated page with admin user"""
#     login_page.navigate()
#     login_page.login(admin_credentials["email"], admin_credentials["password"])
#     page.wait_for_url("**/admin", timeout=10000)
#     return page


# ============================================================================
# API FIXTURES (if project includes API testing)
# ============================================================================

# @pytest.fixture
# def api_client():
#     """
#     API client for backend calls.
#     
#     Usage:
#         def test_api_endpoint(api_client):
#             response = api_client.get("/users")
#             assert response.status_code == 200
#     """
#     from utils.api_client import APIClient
#     return APIClient(base_url=Config.API_URL)


# @pytest.fixture
# def api_authenticated_client(api_client, valid_user: dict):
#     """API client with authentication token"""
#     token = api_client.login(valid_user["email"], valid_user["password"])
#     api_client.set_token(token)
#     return api_client


# ============================================================================
# CLEANUP FIXTURES (teardown after tests)
# ============================================================================

# @pytest.fixture
# def cleanup_test_user(request):
#     """
#     Cleanup test users after test completes.
#     
#     Usage:
#         def test_register(registration_page, cleanup_test_user):
#             email = "test@example.com"
#             cleanup_test_user(email)  # Will be cleaned up after test
#             registration_page.register(email, "password")
#     """
#     created_users = []
#     
#     def add_user(email: str):
#         created_users.append(email)
#     
#     yield add_user
#     
#     # Teardown: Delete created users
#     for email in created_users:
#         # TODO: Call your API or database cleanup here
#         print(f"Cleaning up test user: {email}")


# ============================================================================
# CUSTOMIZATION GUIDE FOR NEW PROJECTS
# ============================================================================
"""
STEP-BY-STEP: How to customize this file for each new Fiverr/Upwork project

1. UPDATE IMPORTS at the top:
   - Uncomment the page object imports you need
   - Add new ones as you create page objects
   
2. BASIC PAGE OBJECTS:
   - Uncomment the fixtures for pages you have (login_page, dashboard_page, etc.)
   - Keep them simple - just return the page object instance
   
3. AUTHENTICATION (if project has login):
   - Uncomment valid_user fixture
   - Uncomment authenticated_page fixture
   - Update the wait_for_url pattern to match your app
   
4. TEST DATA:
   - Uncomment fixtures for data you need (new_user_data, test_product, etc.)
   - Customize the data to match your application
   
5. HELPERS:
   - Uncomment helpers fixture if you have a utils/helpers.py file
   - Uncomment test_file if you need file upload testing
   
6. PARAMETRIZED TESTS:
   - Keep search_term as an example
   - Add more parametrized fixtures as needed
   
7. RESPONSIVE TESTING (optional):
   - Uncomment mobile_page, tablet_page if client wants responsive testing
   
8. ADMIN/API (advanced):
   - Uncomment only if project specifically needs these
   
REMEMBER:
- Start simple - only uncomment what you need NOW
- Add more fixtures as the project grows
- Keep fixtures focused and well-documented
- Test each fixture after adding it

GOLDEN RULE:
- If a fixture is used by 2+ test files → Put it here
- If a fixture is used by 1 test file → Put it in that test file
"""


# ============================================================================
# FIXTURE SCOPES EXPLAINED
# ============================================================================
"""
Understanding Fixture Scopes:

scope="function" (default)
    - Created/destroyed for EACH test
    - Use for: Page objects, test data
    - Example: home_page fixture above
    
    @pytest.fixture  # scope="function" is default
    def home_page(page: Page):
        page.goto(Config.BASE_URL)
        return HomePage(page)

scope="class"
    - Created once per test class
    - Shared by all tests in the class
    - Use for: Expensive setup shared by related tests
    
    @pytest.fixture(scope="class")
    def expensive_setup():
        # Created once for the class
        setup = ExpensiveSetup()
        yield setup
        setup.cleanup()

scope="module"
    - Created once per test file
    - Shared by all tests in the file
    - Use for: Database connections, API clients
    
    @pytest.fixture(scope="module")
    def database_connection():
        # Created once per test file
        conn = connect_to_db()
        yield conn
        conn.close()

scope="session"
    - Created once per entire test session
    - Shared by ALL tests
    - Use for: Browser instances (handled by pytest-playwright)
    
    @pytest.fixture(scope="session")
    def api_client():
        # Created once for entire test run
        client = APIClient()
        yield client
        client.close()
"""


# ============================================================================
# USAGE EXAMPLES IN TESTS
# ============================================================================
"""
How to use these fixtures in your test files:

1. BASIC PAGE OBJECT USAGE:
   
   def test_search(home_page: HomePage):
       home_page.search_for_product("hammer")
       assert home_page.get_product_count() > 0


2. MULTIPLE PAGE OBJECTS:
   
   def test_login_and_search(login_page: LoginPage, home_page: HomePage):
       # Login first
       login_page.navigate()
       login_page.login("user@example.com", "password")
       
       # Then search
       home_page.search_for_product("hammer")


3. WITH TEST DATA:
   
   def test_login(login_page: LoginPage, valid_user: dict):
       login_page.login(valid_user["email"], valid_user["password"])
       assert login_page.is_logged_in()


4. AUTHENTICATED TESTS:
   
   def test_dashboard(authenticated_page: Page):
       # User is already logged in!
       authenticated_page.goto(f"{Config.BASE_URL}/dashboard")
       expect(authenticated_page.get_by_text("Welcome")).to_be_visible()


5. PARAMETRIZED TESTS:
   
   def test_search_multiple_terms(home_page: HomePage, search_term: str):
       # This test runs 3 times with different search terms
       home_page.search_for_product(search_term)
       assert home_page.get_product_count() > 0


6. COMBINING FIXTURES:
   
   def test_complex_scenario(
       home_page: HomePage,
       valid_user: dict,
       wait_for_animation
   ):
       home_page.signin_link.click()
       wait_for_animation(500)
       # ... rest of test


7. RESPONSIVE TESTING:
   
   def test_mobile_navigation(mobile_page):
       mobile_page.goto(Config.BASE_URL)
       # Test mobile-specific behavior
       expect(mobile_page.get_by_role("button", name="Menu")).to_be_visible()


8. WITH CLEANUP:
   
   def test_registration(registration_page: RegistrationPage, cleanup_test_user):
       email = "test@example.com"
       cleanup_test_user(email)  # Will auto-cleanup after test
       
       registration_page.register(email, "password")
       assert registration_page.is_registered()
"""