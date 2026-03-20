"""
Test Suite for Inventory Page
Tests product display, sorting, cart operations, and navigation

test_inventory.py Template ✅
Contains 47 test cases organized by priority:
Critical Tests (Priority 1):

✅ Page loads successfully
✅ Products displayed
✅ Add/remove products
✅ Cart badge updates
✅ All 4 sorting tests (A-Z, Z-A, price low-high, price high-low)

Regression Tests (Priority 2):

✅ Product information validation
✅ Cart operations
✅ Navigation tests
✅ Special user tests (problem_user, visual_user, etc.)

Edge Cases (Priority 3):

✅ Empty cart scenarios
✅ Rapid operations
✅ Button state changes

Advanced:

✅ Parametrized tests for each product
✅ Parametrized tests for sort validation

Test Execution Roadmap 🗺️
Phase 1: Critical Tests (Start Here)
pytest tests/test_inventory.py -m critical
These are must-have tests - start with these!
Phase 2: Smoke Tests
pytest tests/test_inventory.py -m smoke
Quick sanity checks - run these often!
Phase 3: Regression Tests
pytest tests/test_inventory.py -m regression
Full test suite - run before releases!
Phase 4: Edge Cases
pytest tests/test_inventory.py -m edge_case
Advanced scenarios - run periodically!
"""
import pytest
from playwright.sync_api import Page, Locator, expect
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from config.config import Config
from utils.helpers import Helpers


# ============================================================================
# CRITICAL TESTS - Priority 1 (Must Have)
# ============================================================================

@pytest.mark.smoke
@pytest.mark.critical
def test_inventory_page_loads_successfully(inventory_page_obj: InventoryPage):
    '''
    Description: Verify inventory page loads after successful login
    Steps: Login with valid credentials → Verify inventory page is displayed
    Expected: Inventory page is visible, URL is correct, products are displayed
    '''
    inventory_page_obj.assert_url_contains("inventory")
    assert inventory_page_obj.is_on_inventory_page()
    assert inventory_page_obj.get_product_count() > 0
    #assert inventory_page_obj.assert_title_contains("Products")
    #assert inventory_page_obj.assert_title_is("Products")
    #assert inventory_page_obj.page_header == "Products"
    expect(inventory_page_obj.page_header).to_have_text("Products")



@pytest.mark.smoke
@pytest.mark.critical
def test_products_are_displayed(inventory_page_obj: InventoryPage):
    '''
    Description: Verify products are displayed on inventory page
    Steps: Navigate to inventory page → Count products
    Expected: At least 1 product is displayed, expected count is 6 products
    '''
    product_count = inventory_page_obj.get_product_count()
    assert product_count > 0, "No products found on inventory page"
    assert product_count == 6, f"Expected 6 products, got {product_count}"


@pytest.mark.smoke
def test_add_single_product_to_cart(inventory_page_obj: InventoryPage):
    '''
    Description: Verify single product can be added to cart
    Steps: Click "Add to cart" on first product → Verify cart badge updates
    Expected: Cart badge shows "1", Remove button appears for that product
    '''
    inventory_page_obj.add_product_to_cart_by_index(0)
    assert inventory_page_obj.get_cart_badge_count() == 1, "Cart badge count should be 1 after adding a product"
    


@pytest.mark.smoke
def test_remove_product_from_cart(inventory_page_obj: InventoryPage):
    '''
    Description: Verify product can be removed from cart
    Steps: Add product to cart → Click "Remove" button → Verify cart badge updates
    Expected: Cart badge disappears or count decreases, "Add to cart" button reappears
    '''
    inventory_page_obj.add_product_to_cart_by_index(0)
    inventory_page_obj.pause()
    inventory_page_obj


@pytest.mark.critical
def test_cart_badge_updates_correctly(inventory_page_obj: InventoryPage):
    '''
    Description: Verify cart badge count updates when adding/removing products
    Steps: Add 3 products → Verify badge shows "3" → Remove 1 product → Verify badge shows "2"
    Expected: Cart badge count matches number of items in cart
    '''
    pass


# ✅ HERE use authenticated_page - needs BOTH InventoryPage and CartPage
@pytest.mark.smoke
def test_navigate_to_cart_page(authenticated_page):
    '''
    Description: Verify clicking cart icon navigates to cart page
    Steps: Add product to cart → Click cart icon → Verify cart page loads
    Expected: User is redirected to cart page, URL contains "cart"
    '''
    pass


# ============================================================================
# SORTING TESTS - Priority 1 (Critical Functionality)
# ============================================================================

@pytest.mark.critical
def test_sort_products_by_name_a_to_z(inventory_page_obj: InventoryPage):
    '''
    Description: Verify products can be sorted alphabetically A-Z
    Steps: Select "Name (A to Z)" from sort dropdown → Verify products are sorted
    Expected: Products are displayed in alphabetical order A-Z
    '''
    pass


@pytest.mark.critical
def test_sort_products_by_name_z_to_a(inventory_page_obj: InventoryPage):
    '''
    Description: Verify products can be sorted alphabetically Z-A
    Steps: Select "Name (Z to A)" from sort dropdown → Verify products are sorted
    Expected: Products are displayed in reverse alphabetical order Z-A
    '''
    pass


@pytest.mark.critical
def test_sort_products_by_price_low_to_high(inventory_page_obj: InventoryPage):
    '''
    Description: Verify products can be sorted by price (low to high)
    Steps: Select "Price (low to high)" from sort dropdown → Verify products are sorted
    Expected: Products are displayed with lowest price first
    '''
    pass


@pytest.mark.critical
def test_sort_products_by_price_high_to_low(inventory_page_obj: InventoryPage):
    '''
    Description: Verify products can be sorted by price (high to low)
    Steps: Select "Price (high to low)" from sort dropdown → Verify products are sorted
    Expected: Products are displayed with highest price first
    '''
    pass


# ✅ HERE use authenticated_page - needs InventoryPage after sorting
@pytest.mark.regression
def test_sort_persists_after_adding_to_cart(authenticated_page):
    '''
    Description: Verify sort order persists after adding product to cart
    Steps: Sort by price (low to high) → Add product → Verify sort order unchanged
    Expected: Products remain sorted by price after cart operation
    '''
    pass


# ============================================================================
# PRODUCT INFORMATION TESTS - Priority 2
# ============================================================================

@pytest.mark.regression
def test_all_products_have_names(inventory_page_obj: InventoryPage):
    '''
    Description: Verify all products have visible names
    Steps: Get all product names → Verify none are empty
    Expected: All products have non-empty names
    '''
    pass


@pytest.mark.regression
def test_all_products_have_prices(inventory_page_obj: InventoryPage):
    '''
    Description: Verify all products have visible prices
    Steps: Get all product prices → Verify all have $ symbol and numeric value
    Expected: All products have prices in format "$XX.XX"
    '''
    pass


@pytest.mark.regression
def test_all_products_have_descriptions(inventory_page_obj: InventoryPage):
    '''
    Description: Verify all products have descriptions
    Steps: Get all product descriptions → Verify none are empty
    Expected: All products have non-empty descriptions
    '''
    pass


@pytest.mark.regression
def test_all_products_have_images(inventory_page_obj: InventoryPage):
    '''
    Description: Verify all products have images
    Steps: Get all product images → Verify all have src attribute
    Expected: All products have image src attributes that are not empty
    '''
    pass


@pytest.mark.regression
def test_product_details_by_index(inventory_page_obj: InventoryPage):
    '''
    Description: Verify specific product details can be retrieved by index
    Steps: Get name, price, description of first product → Verify all are non-empty
    Expected: Product at index 0 has complete information
    '''
    pass


# ============================================================================
# CART OPERATIONS - Priority 2
# ============================================================================

@pytest.mark.regression
def test_add_multiple_products_to_cart(inventory_page_obj: InventoryPage):
    '''
    Description: Verify multiple products can be added to cart
    Steps: Add 3 different products → Verify cart badge shows "3"
    Expected: Cart badge count is "3", all Remove buttons are visible
    '''
    pass


@pytest.mark.regression
def test_add_product_by_name(inventory_page_obj: InventoryPage):
    '''
    Description: Verify product can be added to cart by name
    Steps: Add "Sauce Labs Backpack" by name → Verify cart badge updates
    Expected: Cart badge shows "1", correct product added
    '''
    pass


@pytest.mark.regression
def test_remove_product_by_name(inventory_page_obj: InventoryPage):
    '''
    Description: Verify product can be removed from cart by name
    Steps: Add product by name → Remove same product by name → Verify cart badge
    Expected: Cart badge disappears, Add to cart button reappears
    '''
    pass


@pytest.mark.regression
def test_add_all_products_to_cart(inventory_page_obj: InventoryPage):
    '''
    Description: Verify all products can be added to cart
    Steps: Add all 6 products → Verify cart badge shows "6"
    Expected: Cart badge shows "6", all products have Remove buttons
    '''
    pass


@pytest.mark.regression
def test_remove_all_products_from_cart(inventory_page_obj: InventoryPage):
    '''
    Description: Verify all products can be removed from cart
    Steps: Add all products → Remove all products → Verify cart badge disappears
    Expected: Cart badge is not visible, all products have Add to cart buttons
    '''
    pass


# ============================================================================
# NAVIGATION TESTS - Priority 2
# ============================================================================

# ✅ HERE use authenticated_page - navigates to a DIFFERENT page
@pytest.mark.regression
def test_click_product_opens_details(authenticated_page):
    '''
    Description: Verify clicking product name opens product details page
    Steps: Click first product name → Verify URL changes to product details
    Expected: Product details page loads, URL contains product ID
    '''
    pass


@pytest.mark.regression
def test_hamburger_menu_opens(inventory_page_obj: InventoryPage):
    '''
    Description: Verify hamburger menu can be opened
    Steps: Click hamburger menu icon → Verify menu sidebar appears
    Expected: Menu sidebar is visible with menu options
    '''
    pass


# ✅ HERE use authenticated_page - navigates AWAY from inventory
@pytest.mark.regression
def test_logout_from_inventory_page(authenticated_page):
    '''
    Description: Verify user can logout from inventory page
    Steps: Open hamburger menu → Click logout → Verify redirected to login page
    Expected: User is logged out, redirected to login page
    '''
    pass


@pytest.mark.regression
def test_page_title_is_correct(inventory_page_obj: InventoryPage):
    '''
    Description: Verify inventory page has correct title
    Steps: Get page title text → Verify it equals "Products"
    Expected: Page title is "Products"
    '''
    pass


# ============================================================================
# BUTTON STATE TESTS - Priority 3
# ============================================================================

@pytest.mark.regression
def test_add_to_cart_button_changes_to_remove(inventory_page_obj: InventoryPage):
    '''
    Description: Verify "Add to cart" button changes to "Remove" after clicking
    Steps: Click "Add to cart" → Verify button text changes to "Remove"
    Expected: Button changes from "Add to cart" to "Remove"
    '''
    pass


@pytest.mark.regression
def test_remove_button_changes_to_add_to_cart(inventory_page_obj: InventoryPage):
    '''
    Description: Verify "Remove" button changes to "Add to cart" after clicking
    Steps: Add product → Click "Remove" → Verify button text changes
    Expected: Button changes from "Remove" to "Add to cart"
    '''
    pass


# ============================================================================
# EDGE CASES - Priority 3
# ============================================================================

@pytest.mark.edge_case
def test_cart_badge_not_visible_when_empty(inventory_page_obj: InventoryPage):
    '''
    Description: Verify cart badge is not visible when cart is empty
    Steps: Navigate to inventory page → Verify cart badge is not visible
    Expected: Cart badge is not displayed when cart is empty
    '''
    pass


@pytest.mark.edge_case
def test_sort_with_empty_cart(inventory_page_obj: InventoryPage):
    '''
    Description: Verify sorting works when cart is empty
    Steps: Do not add any products → Sort by price → Verify sort works
    Expected: Products are sorted correctly even with empty cart
    '''
    pass


@pytest.mark.edge_case
def test_rapid_add_remove_operations(inventory_page_obj: InventoryPage):
    '''
    Description: Verify rapid add/remove operations work correctly
    Steps: Rapidly add and remove same product 5 times → Verify final state
    Expected: Cart badge updates correctly, no UI errors
    '''
    pass


# ============================================================================
# SPECIAL USER TESTS - Priority 2
# ============================================================================

@pytest.mark.regression
def test_problem_user_has_broken_images(problem_user_page):
    '''
    Description: Verify problem_user sees broken images (known bug)
    Steps: Login as problem_user → Check all product images → Verify all have same 404 src
    Expected: All product images have "sl-404" in src attribute
    '''
    pass


@pytest.mark.slow
@pytest.mark.regression
def test_performance_glitch_user_can_view_inventory(performance_glitch_user_page):
    '''
    Description: Verify performance_glitch_user can view inventory (may be slow)
    Steps: Login as performance_glitch_user → Wait for inventory page → Verify products load
    Expected: Inventory page loads (may take longer), products are displayed
    '''
    pass


@pytest.mark.regression
def test_visual_user_has_visual_bugs(visual_user_page):
    '''
    Description: Verify visual_user sees visual bugs (misaligned elements)
    Steps: Login as visual_user → Check for visual failures in cart icon, buttons, images
    Expected: Visual failures detected (shifted cart, misaligned buttons, wrong images)
    '''
    pass


# ============================================================================
# PRODUCT SORTING VALIDATION HELPERS - Priority 2
# ============================================================================

@pytest.mark.regression
def test_get_selected_sort_option(inventory_page_obj: InventoryPage):
    '''
    Description: Verify current sort option can be retrieved
    Steps: Sort by price (low to high) → Get selected sort option → Verify it matches
    Expected: Selected sort option is "lohi"
    '''
    pass


@pytest.mark.regression
def test_default_sort_is_name_a_to_z(inventory_page_obj: InventoryPage):
    '''
    Description: Verify default sort order is Name (A to Z)
    Steps: Navigate to inventory page → Get selected sort option
    Expected: Default sort option is "az" (Name A to Z)
    '''
    pass


# ============================================================================
# PARAMETRIZED TESTS - Advanced
# ============================================================================

@pytest.mark.regression
@pytest.mark.parametrize("index", [0, 1, 2, 3, 4, 5])
def test_add_each_product_individually(inventory_page_obj: InventoryPage, index):
    '''
    Description: Verify each product can be added to cart individually
    Steps: Add product at given index → Verify cart badge shows "1"
    Expected: Product is added successfully, cart badge updates
    '''
    pass


@pytest.mark.regression
@pytest.mark.parametrize("sort_option,expected_first_product", [
    ("az", "Sauce Labs Backpack"),
    ("za", "Test.allTheThings() T-Shirt (Red)"),
    ("lohi", "Sauce Labs Onesie"),
    ("hilo", "Sauce Labs Fleece Jacket"),
])
def test_sort_shows_correct_first_product(inventory_page_obj: InventoryPage, sort_option, expected_first_product):
    '''
    Description: Verify first product after sorting matches expected
    Steps: Sort by given option → Get first product name → Verify it matches expected
    Expected: First product name matches expected for each sort option
    '''
    pass


'''
## **The Rule** 🎯
```
Test uses ONLY InventoryPage?
    → Use inventory_page_obj

Test navigates to ANOTHER page (Cart, Checkout, Details, Login)?
    → Use authenticated_page
'''

# ============================================================================
# EXAMPLE IMPLEMENTATIONS (For Reference)
# ============================================================================

"""
# Example completed test:

@pytest.mark.smoke
@pytest.mark.critical
def test_products_are_displayed(authenticated_page):
    '''
    Description: Verify products are displayed on inventory page
    Steps: Navigate to inventory page → Count products
    Expected: At least 1 product is displayed, expected count is 6 products
    '''
    inventory = InventoryPage(authenticated_page)
    
    # Verify on correct page
    assert inventory.is_on_inventory_page()
    
    # Get product count
    product_count = inventory.get_product_count()
    
    # Verify products are displayed
    assert product_count > 0, "No products found on inventory page"
    assert product_count == 6, f"Expected 6 products, found {product_count}"


@pytest.mark.critical
def test_sort_products_by_name_a_to_z(authenticated_page, helpers):
    '''
    Description: Verify products can be sorted alphabetically A-Z
    Steps: Select "Name (A to Z)" from sort dropdown → Verify products are sorted
    Expected: Products are displayed in alphabetical order A-Z
    '''
    inventory = InventoryPage(authenticated_page)
    
    # Sort by name A-Z
    inventory.sort_name_a_to_z()
    
    # Get all product names
    product_names = inventory.get_all_product_names()
    
    # Verify sorted correctly
    assert helpers.is_sorted_alphabetically(product_names, reverse=False)
    
    # Alternative: use inventory's built-in validation
    assert inventory.is_products_sorted_alphabetically(reverse=False)


@pytest.mark.regression
def test_problem_user_has_broken_images(problem_user_page, helpers):
    '''
    Description: Verify problem_user sees broken images (known bug)
    Steps: Login as problem_user → Check all product images → Verify all have same 404 src
    Expected: All product images have "sl-404" in src attribute
    '''
    inventory = InventoryPage(problem_user_page)
    
    # Get all image sources
    images = inventory.product_images.all()
    src_list = [img.get_attribute("src") for img in images]
    
    # Verify all images have same source (404 error)
    assert helpers.are_all_images_same_source(src_list)
    
    # Verify it's the 404 image
    assert "sl-404" in src_list[0], f"Expected 404 image, got: {src_list[0]}"
"""