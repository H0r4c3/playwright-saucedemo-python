# ========================================
# COMPONENT 2: ProductGrid
# ========================================

class ProductGrid:
    """
    Universal product grid component.
    
    Works for ANY site displaying products in a grid/list.
    Just update locators, keep all methods.
    
    METHODS (keep these for every project):
    - get_product_count()
    - click_product(index)
    - click_first_product()
    - get_all_product_names()
    - get_all_product_prices()
    - is_product_visible(index)
    - wait_for_products()
    - has_products()
    - sort_by(option)
    - get_current_sort_option()
    """
    
    def __init__(self, page: Page):
        self.page = page
        
        # ===== UPDATE THESE LOCATORS PER PROJECT =====
        self.product_cards = page.locator("a.card[href^='/product/']")
        self.product_names = page.locator('[data-test="product-name"]')
        self.product_prices = page.locator('[data-test="product-price"]')
        self.product_images = page.locator('[data-test="product-image"]')
        self.sort_dropdown = page.locator('[data-test="sort"]')
        self.no_results_message = page.locator('[data-test="no-results"]')
        # ============================================
    
    def get_product_count(self) -> int:
        """Get number of visible products."""
        return self.product_cards.count()
    
    def click_product(self, index: int = 0):
        """Click a product by index (0-based)."""
        self.product_cards.nth(index).click()
    
    def click_first_product(self):
        """Click the first product."""
        self.product_cards.first.click()
    
    def click_last_product(self):
        """Click the last product."""
        self.product_cards.last.click()
    
    def get_all_product_names(self) -> list[str]:
        """Get all visible product names."""
        return self.product_names.all_inner_texts()
    
    def get_all_product_prices(self) -> list[float]:
        """Get all visible product prices as floats."""
        price_texts = self.product_prices.all_inner_texts()
        return [float(p.replace("$", "").replace(",", "").strip()) for p in price_texts]
    
    def get_product_name(self, index: int = 0) -> str:
        """Get name of specific product."""
        return self.product_names.nth(index).inner_text()
    
    def get_product_price(self, index: int = 0) -> float:
        """Get price of specific product."""
        price_text = self.product_prices.nth(index).inner_text()
        return float(price_text.replace("$", "").replace(",", "").strip())
    
    def is_product_visible(self, index: int = 0) -> bool:
        """Check if product at index is visible."""
        return self.product_cards.nth(index).is_visible()
    
    def wait_for_products(self, timeout: int = 5000):
        """Wait for products to load."""
        self.product_cards.first.wait_for(state="visible", timeout=timeout)
    
    def has_products(self) -> bool:
        """Check if any products are displayed."""
        return self.get_product_count() > 0
    
    def has_no_results_message(self) -> bool:
        """Check if 'no results' message is visible."""
        return self.no_results_message.is_visible()
    
    def sort_by(self, option: str):
        """Sort products by option (e.g., 'Price (High - Low)')."""
        self.sort_dropdown.select_option(label=option)
    
    def get_current_sort_option(self) -> str:
        """Get currently selected sort option."""
        return self.sort_dropdown.input_value()
    
    def is_sorted_by_price_ascending(self) -> bool:
        """Verify products are sorted by price (low to high)."""
        prices = self.get_all_product_prices()
        return prices == sorted(prices)
    
    def is_sorted_by_price_descending(self) -> bool:
        """Verify products are sorted by price (high to low)."""
        prices = self.get_all_product_prices()
        return prices == sorted(prices, reverse=True)
    
    def is_sorted_by_name_ascending(self) -> bool:
        """Verify products are sorted by name (A-Z)."""
        names = self.get_all_product_names()
        return names == sorted(names)