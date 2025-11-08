"""
Simple API/health check test
"""
import pytest
import logging
import requests
from config.config import BASE_URL

logger = logging.getLogger(__name__)


@pytest.mark.api
@pytest.mark.normal
class TestPageHealth:
    """Simple test to verify the page is up and accessible"""
    
    def test_page_is_accessible(self):
        """
        Test: Verify the TMDB Discover page is up and accessible
        
        Steps:
            1. Send HTTP GET request to base URL
            2. Check response status code
            3. Verify basic content is returned
        
        Expected: Page should return 200 OK status and contain HTML content
        """
        logger.info("TEST: Page accessibility check")
        
        try:
            # Send GET request to the page
            response = requests.get(BASE_URL, timeout=10)
            
            # Check status code
            logger.info(f"Response status code: {response.status_code}")
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
            
            # Check that we got HTML content
            content_type = response.headers.get('Content-Type', '')
            logger.info(f"Content-Type: {content_type}")
            assert 'html' in content_type.lower(), f"Expected HTML content, got {content_type}"
            
            # Check that response has content
            assert len(response.text) > 0, "Response body is empty"
            
            logger.info("Page is UP and accessible")
 
        except requests.exceptions.Timeout:
            logger.error("Request timed out")
            pytest.fail("Page is not accessible - timeout")
            
        except requests.exceptions.ConnectionError:
            logger.error("Connection error")
            pytest.fail("Page is not accessible - connection error")
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Request failed: {e}")
            pytest.fail(f"Page is not accessible - {e}")