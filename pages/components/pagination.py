# ========================================
# COMPONENT 4: Pagination
# ========================================

from playwright.sync_api import Page, expect

class Pagination:
    """
    Universal pagination component.
    
    Works for ANY site with page navigation.
    Just update locators, keep all methods.
    
    METHODS (keep these for every project):
    - go_to_page(number)
    - go_to_next_page()
    - go_to_previous_page()
    - get_current_page()
    - get_total_pages()
    - is_on_first_page()
    - is_on_last_page()
    """
    
    def __init__(self, page: Page):
        self.page = page
        
        # ===== UPDATE THESE LOCATORS PER PROJECT =====
        self.pagination_container = page.locator(".pagination")
        self.page_buttons = page.locator(".pagination a")
        self.next_button = page.locator('[aria-label="Next"]')
        self.prev_button = page.locator('[aria-label="Previous"]')
        self.current_page_indicator = page.locator(".pagination .active")
        # ============================================
    
    def go_to_page(self, page_number: int):
        """Navigate to specific page number."""
        self.page.locator(f'[aria-label="Page-{page_number}"]').click()
    
    def go_to_next_page(self):
        """Go to next page."""
        self.next_button.click()
    
    def go_to_previous_page(self):
        """Go to previous page."""
        self.prev_button.click()
    
    def get_current_page(self) -> int:
        """Get current page number."""
        page_text = self.current_page_indicator.inner_text()
        return int(page_text)
    
    def get_total_pages(self) -> int:
        """Get total number of pages."""
        return self.page_buttons.count()
    
    def is_on_first_page(self) -> bool:
        """Check if currently on first page."""
        return not self.prev_button.is_enabled()
    
    def is_on_last_page(self) -> bool:
        """Check if currently on last page."""
        return not self.next_button.is_enabled()
    
    def is_pagination_visible(self) -> bool:
        """Check if pagination is displayed."""
        return self.pagination_container.is_visible()