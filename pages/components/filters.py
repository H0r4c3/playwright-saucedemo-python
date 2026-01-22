# ========================================
# COMPONENT 3: Filters
# ========================================

from playwright.sync_api import Page, expect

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
    
    def set_price_range(self, min_price: None, max_price: None):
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