"""
Helper Utilities Module

Provides reusable utility functions for tests:
- Wait helpers
- Data generation
- Validation helpers
- File operations
- API helpers
- String manipulation
- Date/time utilities
- Security (SQL)

Summary - Helpers Provide
✅ Wait Utilities

Element visibility waits
Text appearance waits
URL change waits
Network idle waits

✅ Data Generation

Random emails, passwords, phones
Test user data
Random strings and names

✅ Validation

Email format validation
Phone number validation
Password strength validation
URL validation

✅ String Manipulation

Extract numbers/prices from text
Clean whitespace
Truncate text
Fuzzy matching

✅ Date/Time

Current timestamp
Future/past dates
Date format conversion

✅ Element Interaction

Scroll into view
Highlight elements (debugging)
Count elements
Get all text from elements

✅ File Operations

Create temp files
Read files

✅ Screenshots

Regular screenshots
Full page screenshots
Timestamped filenames

✅ Browser Utilities

Cookie management
Local storage access
Session management

✅ Security Utilities

Common SQL injection strings for testing

"""

import random
import string
import re
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
from playwright.sync_api import Page, expect, Locator, Cookie
from utils.test_logger import TestLogger
import logging


class Helpers:
    """Collection of helper utilities for test automation"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.log = TestLogger(self.__class__.__name__)  # ✅ Logger with class name
    
    
    # ========================================================================
    # WAIT HELPERS
    # ========================================================================
    
    @staticmethod
    def wait_for_element(page: Page, selector: str, timeout: int = 10000):
        """
        Wait for element to be visible
        
        Args:
            page: Playwright page instance
            selector: CSS selector
            timeout: Maximum wait time in milliseconds
        """
        page.wait_for_selector(selector, state="visible", timeout=timeout)
    
    
    @staticmethod
    def wait_for_element_hidden(page: Page, selector: str, timeout: int = 10000):
        """
        Wait for element to be hidden
        
        Args:
            page: Playwright page instance
            selector: CSS selector
            timeout: Maximum wait time in milliseconds
        """
        page.wait_for_selector(selector, state="hidden", timeout=timeout)
    
    
    @staticmethod
    def wait_for_text(page: Page, text: str, timeout: int = 10000):
        """
        Wait for specific text to appear on page
        
        Args:
            page: Playwright page instance
            text: Text to wait for
            timeout: Maximum wait time in milliseconds
        """
        page.wait_for_selector(f"text={text}", timeout=timeout)
    
    
    @staticmethod
    def wait_for_url_change(page: Page, expected_url: str, timeout: int = 10000):
        """
        Wait for URL to change to expected URL
        
        Args:
            page: Playwright page instance
            expected_url: Expected URL (supports wildcards)
            timeout: Maximum wait time in milliseconds
        """
        page.wait_for_url(expected_url, timeout=timeout)
    
    
    @staticmethod
    def wait_for_network_idle(page: Page, timeout: int = 30000):
        """
        Wait for network to be idle
        
        Args:
            page: Playwright page instance
            timeout: Maximum wait time in milliseconds
        """
        page.wait_for_load_state("networkidle", timeout=timeout)
    
    
    # ========================================================================
    # DATA GENERATION HELPERS
    # ========================================================================
    
    @staticmethod
    def generate_random_email(domain: str = "example.com") -> str:
        """
        Generate random email address
        
        Args:
            domain: Email domain
            
        Returns:
            Random email address
            
        Example:
            >>> generate_random_email()
            'test_8473@example.com'
        """
        random_number = random.randint(10000, 99999)
        return f"test_{random_number}@{domain}"
    
    
    @staticmethod
    def generate_random_string(length: int = 10, include_digits: bool = True) -> str:
        """
        Generate random alphanumeric string
        
        Args:
            length: String length
            include_digits: Include numbers in string
            
        Returns:
            Random string
            
        Example:
            >>> generate_random_string(8)
            'aB3xY7zQ'
        """
        characters = string.ascii_letters
        if include_digits:
            characters += string.digits
        return ''.join(random.choice(characters) for _ in range(length))
    
    
    @staticmethod
    def generate_random_phone(country_code: str = "+1") -> str:
        """
        Generate random phone number
        
        Args:
            country_code: Phone country code
            
        Returns:
            Random phone number
            
        Example:
            >>> generate_random_phone()
            '+15551234567'
        """
        area_code = random.randint(200, 999)
        prefix = random.randint(200, 999)
        line = random.randint(1000, 9999)
        return f"{country_code}{area_code}{prefix}{line}"
    
    
    @staticmethod
    def generate_random_password(
        length: int = 12,
        include_uppercase: bool = True,
        include_digits: bool = True,
        include_special: bool = True
    ) -> str:
        """
        Generate random secure password
        
        Args:
            length: Password length
            include_uppercase: Include uppercase letters
            include_digits: Include numbers
            include_special: Include special characters
            
        Returns:
            Random password
            
        Example:
            >>> generate_random_password()
            'aB3!xY7@zQ9#'
        """
        characters = string.ascii_lowercase
        
        if include_uppercase:
            characters += string.ascii_uppercase
        if include_digits:
            characters += string.digits
        if include_special:
            characters += "!@#$%^&*"
        
        # Ensure password meets requirements
        password = [
            random.choice(string.ascii_lowercase),
            random.choice(string.ascii_uppercase) if include_uppercase else '',
            random.choice(string.digits) if include_digits else '',
            random.choice("!@#$%^&*") if include_special else ''
        ]
        
        # Fill remaining length
        password += [random.choice(characters) for _ in range(length - len(password))]
        
        # Shuffle to avoid predictable patterns
        random.shuffle(password)
        
        return ''.join(password)
    
    
    @staticmethod
    def generate_random_passwords(count: int = 5) -> list[str]:
        passwords_list = [Helpers.generate_random_password() for _ in range(count)]
        print(f'passwords_list = {passwords_list}')
        return passwords_list

    
    
    @staticmethod
    def generate_random_name(first_names: List[str] | None = None, last_names: List[str] | None = None) -> Dict[str, str]:
        """
        Generate random first and last name
        
        Args:
            first_names: List of first names (optional)
            last_names: List of last names (optional)
            
        Returns:
            Dictionary with 'first_name' and 'last_name'
            
        Example:
            >>> generate_random_name()
            {'first_name': 'John', 'last_name': 'Smith'}
        """
        default_first_names = ["John", "Jane", "Michael", "Sarah", "David", "Emily", "James", "Emma"]
        default_last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis"]
        
        first_names = first_names or default_first_names
        last_names = last_names or default_last_names
        
        return {
            "first_name": random.choice(first_names),
            "last_name": random.choice(last_names)
        }
    
    
    @staticmethod
    def generate_test_user_data() -> Dict[str, str]:
        """
        Generate complete test user data
        
        Returns:
            Dictionary with user data (email, password, name, phone)
            
        Example:
            >>> generate_test_user_data()
            {
                'email': 'test_12345@example.com',
                'password': 'Test123!@#',
                'first_name': 'John',
                'last_name': 'Smith',
                'phone': '+15551234567'
            }
        """
        name = Helpers.generate_random_name()
        return {
            "email": Helpers.generate_random_email(),
            "password": Helpers.generate_random_password(),
            "first_name": name["first_name"],
            "last_name": name["last_name"],
            "phone": Helpers.generate_random_phone()
        }
        
    @staticmethod
    def generate_long_string(length: int = 600) -> str:
        """Generate a long random string of letters and digits."""
        #log = TestLogger(__class__.__name__)
        log = TestLogger("Helpers")  # ✅ Hardcode class name
        characters = string.ascii_letters + string.digits
        long_string = ''.join(random.choice(characters) for _ in range(length))
        log.info(f"long_string = {long_string}")
        return long_string

    
    # ========================================================================
    # VALIDATION HELPERS
    # ========================================================================
    
    @staticmethod
    def is_valid_email(email: str) -> bool:
        """
        Validate email format
        
        Args:
            email: Email address to validate
            
        Returns:
            True if valid email format
            
        Example:
            >>> is_valid_email("test@example.com")
            True
        """
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    
    @staticmethod
    def is_valid_phone(phone: str) -> bool:
        """
        Validate phone number format
        
        Args:
            phone: Phone number to validate
            
        Returns:
            True if valid phone format
            
        Example:
            >>> is_valid_phone("+15551234567")
            True
        """
        # Remove all non-digit characters except +
        cleaned = re.sub(r'[^\d+]', '', phone)
        # Check if it has 10-15 digits
        return len(re.sub(r'[^\d]', '', cleaned)) >= 10
    
    
    @staticmethod
    def is_valid_url(url: str) -> bool:
        """
        Validate URL format
        
        Args:
            url: URL to validate
            
        Returns:
            True if valid URL format
        """
        pattern = r'^https?://[^\s/$.?#].[^\s]*$'
        return bool(re.match(pattern, url))
    
    
    @staticmethod
    def validate_password_strength(password: str) -> Dict[str, bool]:
        """
        Validate password strength
        
        Args:
            password: Password to validate
            
        Returns:
            Dictionary with validation results
            
        Example:
            >>> validate_password_strength("Test123!")
            {
                'min_length': True,
                'has_uppercase': True,
                'has_lowercase': True,
                'has_digit': True,
                'has_special': True,
                'is_strong': True
            }
        """
        return {
            "min_length": len(password) >= 8,
            "has_uppercase": bool(re.search(r'[A-Z]', password)),
            "has_lowercase": bool(re.search(r'[a-z]', password)),
            "has_digit": bool(re.search(r'\d', password)),
            "has_special": bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password)),
            "is_strong": (
                len(password) >= 8 and
                bool(re.search(r'[A-Z]', password)) and
                bool(re.search(r'[a-z]', password)) and
                bool(re.search(r'\d', password))
            )
        }
        
        
    @staticmethod    
    def are_all_images_same_source(sources) -> bool:
        """Check if all images have the same src"""
        return len(set(sources)) == 1
    
    
    # ========================================================================
    # STRING MANIPULATION HELPERS
    # ========================================================================
    
    @staticmethod
    def extract_number_from_text(text: str) -> Optional[float]:
        """
        Extract first number from text
        
        Args:
            text: Text containing number
            
        Returns:
            Extracted number or None
            
        Example:
            >>> extract_number_from_text("Total: $123.45")
            123.45
        """
        match = re.search(r'[\d,]+\.?\d*', text)
        if match:
            return float(match.group().replace(',', ''))
        return None
    
    
    @staticmethod
    def extract_price_from_text(text: str) -> Optional[float]:
        """
        Extract price from text (handles currency symbols)
        
        Args:
            text: Text containing price
            
        Returns:
            Price as float or None
            
        Example:
            >>> extract_price_from_text("$1,234.56")
            1234.56
        """
        # Remove currency symbols and spaces
        cleaned = re.sub(r'[$€£¥,\s]', '', text)
        match = re.search(r'\d+\.?\d*', cleaned)
        if match:
            return float(match.group())
        return None
    
    
    @staticmethod
    def clean_whitespace(text: str) -> str:
        """
        Clean extra whitespace from text
        
        Args:
            text: Text to clean
            
        Returns:
            Cleaned text
            
        Example:
            >>> clean_whitespace("  Hello   World  ")
            'Hello World'
        """
        return ' '.join(text.split())
    
    
    @staticmethod
    def truncate_text(text: str, max_length: int = 50, suffix: str = "...") -> str:
        """
        Truncate text to maximum length
        
        Args:
            text: Text to truncate
            max_length: Maximum length
            suffix: Suffix to add if truncated
            
        Returns:
            Truncated text
            
        Example:
            >>> truncate_text("This is a very long text", 10)
            'This is...'
        """
        if len(text) <= max_length:
            return text
        return text[:max_length - len(suffix)] + suffix
    
    
    # ========================================================================
    # DATE/TIME HELPERS
    # ========================================================================
    
    @staticmethod
    def get_current_timestamp() -> str:
        """
        Get current timestamp as string
        
        Returns:
            Timestamp string (YYYY-MM-DD_HH-MM-SS)
            
        Example:
            >>> get_current_timestamp()
            '2025-12-08_14-30-45'
        """
        return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    
    
    @staticmethod
    def get_future_date(days: int = 1) -> str:
        """
        Get future date
        
        Args:
            days: Number of days in future
            
        Returns:
            Date string (YYYY-MM-DD)
            
        Example:
            >>> get_future_date(7)
            '2025-12-15'
        """
        future = datetime.now() + timedelta(days=days)
        return future.strftime("%Y-%m-%d")
    
    
    @staticmethod
    def get_past_date(days: int = 1) -> str:
        """
        Get past date
        
        Args:
            days: Number of days in past
            
        Returns:
            Date string (YYYY-MM-DD)
        """
        past = datetime.now() - timedelta(days=days)
        return past.strftime("%Y-%m-%d")
    
    
    @staticmethod
    def format_date(date_string: str, input_format: str = "%Y-%m-%d", output_format: str = "%m/%d/%Y") -> str:
        """
        Convert date format
        
        Args:
            date_string: Input date string
            input_format: Input date format
            output_format: Desired output format
            
        Returns:
            Formatted date string
            
        Example:
            >>> format_date("2025-12-08", "%Y-%m-%d", "%B %d, %Y")
            'December 08, 2025'
        """
        date_obj = datetime.strptime(date_string, input_format)
        return date_obj.strftime(output_format)
    
    
    # ========================================================================
    # ELEMENT INTERACTION HELPERS
    # ========================================================================
    
    @staticmethod
    def scroll_element_into_view(page: Page, selector: str):
        """
        Scroll element into viewport
        
        Args:
            page: Playwright page instance
            selector: CSS selector
        """
        page.locator(selector).scroll_into_view_if_needed()
    
    
    @staticmethod
    def highlight_element(page: Page, selector: str, duration: int = 2000):
        """
        Highlight element (useful for debugging/demos)
        
        Args:
            page: Playwright page instance
            selector: CSS selector
            duration: Highlight duration in milliseconds
        """
        page.evaluate(f"""
            (selector, duration) => {{
                const element = document.querySelector(selector);
                if (element) {{
                    element.style.border = '3px solid red';
                    element.style.backgroundColor = 'yellow';
                    setTimeout(() => {{
                        element.style.border = '';
                        element.style.backgroundColor = '';
                    }}, duration);
                }}
            }}
        """, selector, duration)
    
    
    @staticmethod
    def highlight_element_Copilot(page: Page, selector: str, duration: int = 2000):
        page.evaluate(
            """
            (selector, duration) => {
                const element = document.querySelector(selector);
                if (element) {
                    element.style.border = '3px solid red';
                    element.style.backgroundColor = 'yellow';
                    setTimeout(() => {
                        element.style.border = '';
                        element.style.backgroundColor = '';
                    }, duration);
                }
            }
            """,
            selector,
            duration
        )

    
    @staticmethod
    def get_all_text_from_elements(page: Page, selector: str) -> List[str]:
        """
        Get text from all matching elements
        
        Args:
            page: Playwright page instance
            selector: CSS selector
            
        Returns:
            List of text content
            
        Example:
            >>> get_all_text_from_elements(page, ".product-title")
            ['Product 1', 'Product 2', 'Product 3']
        """
        return page.locator(selector).all_inner_texts()
    
    
    @staticmethod
    def count_elements(page: Page, selector: str) -> int:
        """
        Count matching elements
        
        Args:
            page: Playwright page instance
            selector: CSS selector
            
        Returns:
            Number of matching elements
        """
        return page.locator(selector).count()
    
    
    @staticmethod
    def is_element_present(page: Page, selector: str) -> bool:
        """
        Check if element exists in DOM (not necessarily visible)
        
        Args:
            page: Playwright page instance
            selector: CSS selector
            
        Returns:
            True if element exists
        """
        return page.locator(selector).count() > 0
    
    
    # ========================================================================
    # FILE HELPERS
    # ========================================================================
    
    @staticmethod
    def create_temp_file(content: str, filename: str = "temp.txt") -> str:
        """
        Create temporary file with content
        
        Args:
            content: File content
            filename: File name
            
        Returns:
            Path to created file
        """
        import tempfile
        import os
        
        temp_dir = tempfile.gettempdir()
        file_path = os.path.join(temp_dir, filename)
        
        with open(file_path, 'w') as f:
            f.write(content)
        
        return file_path
    
    
    @staticmethod
    def read_file(file_path: str) -> str:
        """
        Read file content
        
        Args:
            file_path: Path to file
            
        Returns:
            File content
        """
        with open(file_path, 'r') as f:
            return f.read()
    
    
    # ========================================================================
    # SCREENSHOT HELPERS
    # ========================================================================
    
    @staticmethod
    def take_screenshot(page: Page, name: str, directory: str = "screenshots"):
        """
        Take screenshot with timestamp
        
        Args:
            page: Playwright page instance
            name: Screenshot name
            directory: Directory to save screenshot
        """
        import os
        
        # Create directory if doesn't exist
        os.makedirs(directory, exist_ok=True)
        
        # Create filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{name}_{timestamp}.png"
        filepath = os.path.join(directory, filename)
        
        # Take screenshot
        page.screenshot(path=filepath)
        
        return filepath
    
    
    @staticmethod
    def take_full_page_screenshot(page: Page, name: str, directory: str = "screenshots"):
        """
        Take full page screenshot (entire scrollable area)
        
        Args:
            page: Playwright page instance
            name: Screenshot name
            directory: Directory to save screenshot
        """
        import os
        
        os.makedirs(directory, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{name}_full_{timestamp}.png"
        filepath = os.path.join(directory, filename)
        
        page.screenshot(path=filepath, full_page=True)
        
        return filepath
    
    
    # ========================================================================
    # COMPARISON HELPERS
    # ========================================================================
    
    @staticmethod
    def compare_lists(list1: List, list2: List) -> Dict[str, List]:
        """
        Compare two lists and find differences
        
        Args:
            list1: First list
            list2: Second list
            
        Returns:
            Dictionary with 'in_first_only', 'in_second_only', 'in_both'
        """
        set1 = set(list1)
        set2 = set(list2)
        
        return {
            "in_first_only": list(set1 - set2),
            "in_second_only": list(set2 - set1),
            "in_both": list(set1 & set2)
        }
    
    
    @staticmethod
    def fuzzy_match(text1: str, text2: str, threshold: float = 0.8) -> bool:
        """
        Check if two strings are similar (fuzzy matching)
        
        Args:
            text1: First text
            text2: Second text
            threshold: Similarity threshold (0-1)
            
        Returns:
            True if texts are similar
        """
        from difflib import SequenceMatcher
        
        ratio = SequenceMatcher(None, text1.lower(), text2.lower()).ratio()
        return ratio >= threshold
    
    
    # ========================================================================
    # BROWSER HELPERS
    # ========================================================================
    
    @staticmethod
    def clear_cookies(page: Page):
        """Clear all browser cookies"""
        page.context.clear_cookies()
    
    
    @staticmethod
    def get_cookies(page: Page) -> List[Cookie]:
        """
        Get all browser cookies
        
        Returns:
            List of cookie dictionaries
        """
        return page.context.cookies()
    
    
    @staticmethod
    def get_local_storage(page: Page, key: str) -> Optional[str]:
        """
        Get value from local storage
        
        Args:
            page: Playwright page instance
            key: Storage key
            
        Returns:
            Storage value or None
        """
        return page.evaluate(f"localStorage.getItem('{key}')")
    
    
    @staticmethod
    def set_local_storage(page: Page, key: str, value: str):
        """
        Set value in local storage
        
        Args:
            page: Playwright page instance
            key: Storage key
            value: Storage value
        """
        page.evaluate(f"localStorage.setItem('{key}', '{value}')")
    
    
    @staticmethod
    def clear_local_storage(page: Page):
        """Clear all local storage"""
        page.evaluate("localStorage.clear()")
        
        
    # ========================================================================
    # SECURITY HELPERS
    # ========================================================================
    
    @staticmethod
    def get_sql_injection_payloads() -> List[str]:
        """
        Common SQL injection strings for testing
        
        Returns:
            List of SQL injection payloads
        """
        
        return [
            "' OR '1'='1",
            "' OR 1=1--",
            "admin'--",
            "' OR 'a'='a",
            "admin' OR '1'='1'--",
            "' UNION SELECT NULL--",
            "admin'; DROP TABLE users--",
            "1' AND '1'='1",
        ]