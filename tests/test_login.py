import pytest
from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from config.config import Config
from utils.helpers import Helpers
import logging 
import re

logger = logging.getLogger(__name__)


#CRITICAL TESTS (Must Have - Priority 1):

@pytest.mark.smoke
@pytest.mark.critical
def test_valid_login_with_standard_user(login_page_obj: LoginPage, valid_credentials):
    """
    Critical smoke test
    Description: Verify successful login with valid credentials (standard_user)
    Steps: Navigate to login page → Enter valid username and password → Click login → Verify redirected to inventory page
    Expected: User successfully logged in, URL is inventory page
    """
    #login_page_obj.login(valid_credentials["username"], valid_credentials["password"])
    login_page_obj.login_with_valid_credentials()
    login_page_obj.assert_url_contains('inventory')

@pytest.mark.critical
def test_invalid_username(login_page_obj: LoginPage, invalid_user: dict[str, str]):
    '''
    Critical test
    Description: Verify login fails with invalid username
    Steps: Navigate to login page → Enter invalid username + valid password → Click login → Verify error message displayed
    Expected: Error message: "Username and password do not match"
    '''
    login_page_obj.login(invalid_user["username"], invalid_user["password"])
    
    assert login_page_obj.is_error_message_displayed() == True
    
    assert "Username and password do not match any user in this service" in login_page_obj.get_error_message_text()
    

def test_invalid_password(login_page_obj: LoginPage):
    '''
    Description: Verify login fails with valid username but wrong password
    Steps: Navigate to login page → Enter valid username + wrong password → Click login → Verify error message displayed
    Expected: Error message: "Username and password do not match"
    '''
    login_page_obj.enter_username(Config.get_valid_credentials()["email"])
    login_page_obj.enter_password(Config.INVALID_PASSWORD)
    login_page_obj.click_login_button()
    
    assert "Username and password do not match any user in this service" in login_page_obj.get_error_message_text()
    

def test_locked_out_user(login_page_obj: LoginPage):
    '''
    Description: Verify locked out user cannot login
    Steps: Navigate to login page → Enter locked_out_user credentials → Click login → Verify specific error message
    Expected: Error message: "Sorry, this user has been locked out"
    '''
    login_page_obj.enter_username(Config.LOCKED_OUT_USER)
    login_page_obj.enter_password(Config.VALID_PASSWORD)
    login_page_obj.click_login_button()
    
    assert "Sorry, this user has been locked out." in login_page_obj.get_error_message_text()

@pytest.mark.validation
def test_empty_username_field(login_page_obj: LoginPage):
    '''
    Field validation test
    Description: Verify validation when username field is empty
    Steps: Navigate to login page → Leave username empty + enter password → Click login → Verify error message
    Expected: Error message: "Username is required"
    '''
    login_page_obj.clear_username()
    login_page_obj.enter_password(Config.VALID_PASSWORD)
    login_page_obj.click_login_button()
    
    assert "Username is required" in login_page_obj.get_error_message_text()

def test_empty_password_field(login_page_obj: LoginPage):
    '''
    Description: Verify validation when password field is empty
    Steps: Navigate to login page → Enter username + leave password empty → Click login → Verify error message
    Expected: Error message: "Password is required"
    '''
    login_page_obj.enter_username(Config.get_valid_credentials()["email"])
    login_page_obj.clear_password()
    login_page_obj.click_login_button()
    
    assert "Password is required" in login_page_obj.get_error_message_text()

def test_empty_both_fields(login_page_obj: LoginPage):
    '''
    Description: Verify validation when both fields are empty
    Steps: Navigate to login page → Leave both fields empty → Click login → Verify error message
    Expected: Error message: "Username is required"
    '''
    login_page_obj.clear_username()
    login_page_obj.clear_password()
    login_page_obj.click_login_button()
    
    assert "Username is required" in login_page_obj.get_error_message_text()


#IMPORTANT TESTS (Nice to Have - Priority 2)

def test_problem_user_login(problem_user_page: Page):
    '''
    Description: Verify problem_user can login (but may have UI issues later)
    Steps: Navigate to login page → Enter problem_user credentials → Click login → Verify login successful
    Expected: User logged in, redirected to inventory page
    '''
    #login_page_obj.enter_username(Config.PROBLEM_USER)
    #login_page_obj.enter_password(Config.PASSWORD)
    #login_page_obj.click_login_button()
    
    inventory_page_obj = InventoryPage(problem_user_page)
    images = inventory_page_obj.inventory_container.locator("img").all()
    src_list = [img.get_attribute("src") for img in images]
    
    logger.info(f"src_list: {src_list}")
    assert Helpers.are_all_images_same_source(src_list)


def test_performance_glitch_user_login(performance_glitch_user_page: Page):
    '''
    Description: Verify performance_glitch_user can login (may be slow)
    Steps: Navigate to login page → Enter performance_glitch_user credentials → Click login → Wait for redirect → Verify success
    Expected: User logged in after delay, redirected to inventory page
    '''
    #login_page_obj.enter_username(Config.PERFORMANCE_GLITCH_USER)
    #login_page_obj.enter_password(Config.PASSWORD)
    #login_page_obj.click_login_button()
    inventory_page_obj = InventoryPage(performance_glitch_user_page)
    inventory_page_obj.assert_element_visible(inventory_page_obj.page.locator("[data-test=\"inventory-container\"]") )



def test_error_user_login(error_user_page: Page):
    '''
    Description: Verify error_user can login
    Steps: Navigate to login page → Enter error_user credentials → Click login → Verify login successful
    Expected: User logged in, redirected to inventory page
    '''
    inventory_error_page_obj = InventoryPage(error_user_page)
    expect(inventory_error_page_obj.sort_dropdown).to_be_visible()
    expect(inventory_error_page_obj.sort_dropdown).not_to_have_count(0)
    
    sort_option_before = inventory_error_page_obj.get_selected_sort_option_value()
    #logger.info(f"sort_option_before = {sort_option_before}")
    assert inventory_error_page_obj.is_products_sorted_by_price() == False
    
    inventory_error_page_obj.sort_price_high_to_low()
    #logger.info(f"Sorting Price (high to low)")
    
    sort_option_after = inventory_error_page_obj.get_selected_sort_option_value()
    #logger.info(f"sort_option_after = {sort_option_after}")
    assert inventory_error_page_obj.is_products_sorted_by_price(reverse=True) == False
    assert sort_option_before == sort_option_after
    

def test_visual_user_login(visual_user_page: Page):
    '''
    Description: Verify visual_user can login
    Steps: Navigate to login page → Enter visual_user credentials → Click login → Verify login successful
    Expected: User logged in, redirected to inventory page
    '''
    inventory_visual_user_obj = InventoryPage(visual_user_page)
    #inventory_visual_user_obj.pause()
    assert inventory_visual_user_obj.is_visual_user() == True


def test_error_message_close_button(login_page_obj: LoginPage, invalid_user: dict[str, str]):
    '''
    Description: Verify error message can be closed with X button
    Steps: Navigate to login page → Trigger error → Click X button on error message → Verify error message disappears
    Expected: Error message is hidden
    '''
    login_page_obj.login(invalid_user["username"], invalid_user["password"])
    assert login_page_obj.is_error_message_displayed() == True
    assert "Username and password do not match any user in this service" in login_page_obj.get_error_message_text()
    
    login_page_obj.close_error_message()
    assert login_page_obj.is_error_message_displayed() == False
    expect(login_page_obj.error_message).not_to_be_attached()

def test_login_page_elements_visible(login_page_obj: LoginPage):
    '''
    Description: Verify all login page elements are displayed
    Steps: Navigate to login page → Check username field, password field, login button, logo are visible
    Expected: All elements visible and correctly displayed
    '''
    assert login_page_obj.is_login_page_correct()
    login_page_obj.assert_login_page_is_correct()
    

def test_login_button_enabled(login_page_obj: LoginPage):
    '''
    Description: Verify login button is enabled by default
    Steps: Navigate to login page → Check login button state
    Expected: Login button is enabled
    '''
    assert login_page_obj.login_button.is_enabled()


def test_login_page_structure_quick(login_page_obj: LoginPage):
    """Quick smoke test - login page structure is correct"""
    assert login_page_obj.is_login_page_correct()

def test_login_page_structure_detailed(login_page_obj: LoginPage):
    """Detailed test with specific error messages"""
    login_page_obj.assert_login_page_is_correct()
    

@pytest.mark.smoke
def test_login_page_loads(login_page_obj: LoginPage):
    """Smoke test - verify login page loads correctly"""
    assert login_page_obj.is_on_login_page()
    assert login_page_obj.is_login_page_correct()


#EDGE CASES (Advanced - Priority 3)

@pytest.mark.edge_case
@pytest.mark.security
@pytest.mark.parametrize("payload", Helpers.get_sql_injection_payloads())
def test_sql_injection_attempt(login_page_obj: LoginPage, payload: str):
    '''
    Edge case security test
    Description: Verify SQL injection in username/password is handled
    Steps: Navigate to login page → Enter SQL injection string in username → Click login → Verify error or safe handling
    Expected: Error message or login fails safely (no SQL execution)
    
    Test SQL injection strings are handled safely
    
    Expected behavior:
    - Login should fail
    - Error message should be displayed
    - No authentication bypass
    '''
    # Attempt SQL injection
    login_page_obj.login(payload, Config.VALID_PASSWORD)
    
    # CRITICAL: Verify not logged in
    # This is critical - SQL injection should NEVER bypass authentication.
    assert not login_page_obj.is_successfully_logged_in(), \
        f"🚨 CRITICAL: SQL injection '{payload}' bypassed security!"
    
    # Verify error handling
    # The system should show a normal error (not crash).
    assert login_page_obj.is_error_message_displayed(), \
        f"No error message for SQL injection: '{payload}'"
    
    print(f"✅ SQL injection blocked: {payload}")
    
    # Error is Generic (Not SQL Error)
    error_text = login_page_obj.get_error_message_text()
    assert "SQL" not in error_text  # Should NOT expose SQL errors
    assert "syntax" not in error_text.lower()
    assert "database" not in error_text.lower()
    

def test_special_characters_in_fields(login_page_obj: LoginPage):
    '''
    Description: Verify special characters in username/password
    Steps: Navigate to login page → Enter special chars (@#$%^&*) → Click login → Verify error message
    Expected: Error message: "Username and password do not match"
    '''
    login_page_obj.login(username="@#$%^&*", password=Config.VALID_PASSWORD)
    assert "Username and password do not match any user in this service" in login_page_obj.get_error_message_text()
    login_page_obj.is_on_login_page()
    
    login_page_obj.close_error_message()
    login_page_obj.clear_username()
    login_page_obj.clear_password()
    
    login_page_obj.login(username=Config.VALID_USER, password="@#$%^&*")
    assert "Username and password do not match any user in this service" in login_page_obj.get_error_message_text()
    login_page_obj.is_on_login_page()
    
    
def test_very_long_input(login_page_obj: LoginPage):
    '''
    Description: Verify handling of extremely long input strings
    Steps: Navigate to login page → Enter 500+ character string in username → Click login → Verify handled gracefully
    Expected: Error message or truncation, no crash
    '''
    username_long = Helpers.generate_long_string(600)
    login_page_obj.login(username=username_long, password=Config.VALID_PASSWORD)
    assert "Username and password do not match any user in this service" in login_page_obj.get_error_message_text()
    

def test_case_sensitivity_username(login_page_obj: LoginPage):
    '''
    Description: Verify username is case-sensitive
    Steps: Navigate to login page → Enter "STANDARD_USER" (uppercase) + valid password → Click login
    Expected: Login fails with error message
    '''
    login_page_obj.login(username= 'STANDARD_USER', password=Config.VALID_PASSWORD)
    assert "Username and password do not match any user in this service" in login_page_obj.get_error_message_text()

def test_whitespace_in_credentials(login_page_obj: LoginPage):
    '''
    Description: Verify whitespace in username/password
    Steps: Navigate to login page → Enter " standard_user " (with spaces) → Click login
    Expected: Login fails with error message
    '''
    username_with_spaces = 's t a n d a r d _ u s e r'
    login_page_obj.login(username=username_with_spaces, password=Config.VALID_PASSWORD)
    assert "Username and password do not match any user in this service" in login_page_obj.get_error_message_text()

#@pytest.mark.parametrize("invalid_passwords", Helpers.generate_random_passwords())
@pytest.mark.parametrize("invalid_passwords", ['1', '2', '3', '4', '5'])
def test_multiple_consecutive_login_attempts(login_page_obj: LoginPage, invalid_passwords: str):
    '''
    Description: Verify system handles multiple failed login attempts
    Steps: Navigate to login page → Attempt login 5 times with wrong password → Verify behavior
    Expected: Consistent error messages, no lockout (unless intended)
    '''
    login_page_obj.login(username= Config.VALID_USER, password=invalid_passwords)
    assert "Username and password do not match any user in this service" in login_page_obj.get_error_message_text()