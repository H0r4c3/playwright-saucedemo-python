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
============================================================================
"""

import pytest
import random
from playwright.sync_api import Page

# Import your page objects
from pages.home_page import HomePage
from pages.base_page import BasePage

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
        def test_homepage(home_page: HomePage):
            home_page.search_for_product("hammer")
            assert home_page.get_product_count() > 0
    """
    page.goto(Config.BASE_URL)
    return HomePage(page)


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