"""
API Client Helper

For tests that need to interact with backend API directly:
- Setup test data via API
- Verify backend state
- Cleanup test data
"""

import requests
from typing import Dict, Optional
import logging


class APIClient:
    """Simple API client for test automation"""
    
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session()
        self.logger = logging.getLogger(__name__)
        self.token = None
    
    
    def set_token(self, token: str):
        """Set authentication token"""
        self.token = token
        self.session.headers.update({"Authorization": f"Bearer {token}"})
    
    
    def get(self, endpoint: str, params: Optional[Dict] = None) -> requests.Response:
        """GET request"""
        url = f"{self.base_url}{endpoint}"
        self.logger.info(f"GET {url}")
        response = self.session.get(url, params=params)
        response.raise_for_status()
        return response
    
    
    def post(self, endpoint: str, data: Optional[Dict] = None) -> requests.Response:
        """POST request"""
        url = f"{self.base_url}{endpoint}"
        self.logger.info(f"POST {url}")
        response = self.session.post(url, json=data)
        response.raise_for_status()
        return response
    
    
    def delete(self, endpoint: str) -> requests.Response:
        """DELETE request"""
        url = f"{self.base_url}{endpoint}"
        self.logger.info(f"DELETE {url}")
        response = self.session.delete(url)
        response.raise_for_status()
        return response
    
    
    # Convenience methods
    def create_test_user(self, user_data: Dict) -> Dict:
        """Create test user via API"""
        response = self.post("/api/users", user_data)
        return response.json()
    
    
    def delete_test_user(self, user_id: str):
        """Delete test user via API"""
        self.delete(f"/api/users/{user_id}")
        

## Complete Utils Structure
'''
utils/
├── __init__.py
├── helpers.py          ← Main helpers (COMPLETE above)
└── api_client.py       ← API helper (BONUS)
'''