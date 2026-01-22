# ========================================
# COMPONENT 1: SearchBar
# ========================================

class SearchBar:
    """
    Universal search bar component.
    
    Works for ANY site with search functionality.
    Just update locators, keep all methods.
    
    METHODS (keep these for every project):
    - search_for(term)
    - clear_search()
    - reset()
    - get_search_term()
    - is_search_empty()
    - search_and_wait()
    """
    
    def __init__(self, page: Page):
        self.page = page
        
        # ===== UPDATE THESE LOCATORS PER PROJECT =====
        self.search_input = page.locator('[data-test="search-query"]')
        self.search_button = page.locator('[data-test="search-submit"]')
        self.search_reset = page.locator('[data-test="search-reset"]')
        self.search_suggestions = page.locator('[data-test="search-suggestions"]')
        # ============================================
    
    def search_for(self, term: str):
        """Perform a search."""
        self.search_input.fill(term)
        self.search_button.click()
    
    def clear_search(self):
        """Clear the search input field."""
        self.search_input.clear()
    
    def reset(self):
        """Click reset/clear button to restore default results."""
        self.search_reset.click()
    
    def get_search_term(self) -> str:
        """Get current value in search input."""
        return self.search_input.input_value()
    
    def is_search_empty(self) -> bool:
        """Check if search input is empty."""
        return self.get_search_term() == ""
    
    def search_and_wait(self, term: str, timeout: int = 5000):
        """Search and wait for results to load."""
        self.search_for(term)
        self.page.wait_for_load_state("networkidle", timeout=timeout)
    
    def type_search_term(self, term: str):
        """Type in search box WITHOUT submitting (for autocomplete testing)."""
        self.search_input.fill(term)
    
    def has_suggestions(self) -> bool:
        """Check if search suggestions are visible."""
        return self.search_suggestions.is_visible()
    
    def click_first_suggestion(self):
        """Click first search suggestion."""
        self.search_suggestions.first.click()