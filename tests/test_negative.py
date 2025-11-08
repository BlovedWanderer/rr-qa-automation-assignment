"""
Negative test cases and known issues testing
"""
import pytest
import logging
from selenium.common.exceptions import TimeoutException
from config.config import BASE_URL, CATEGORIES

logger = logging.getLogger(__name__)


@pytest.mark.negative
@pytest.mark.robust
class TestKnownIssues:
    """Test cases for known issues"""
    
    def test_direct_url_access_all_category_slugs(self, discover_page):
        """
        Test: Verify direct URL access to category slugs fails (Known Issue)
        
        Steps:
            1. For each category (popular, trending, newest, top_rated)
            2. Navigate directly to the category URL
            3. Observe page behavior
        
        Expected: Direct slug access may not work properly
        
        Note: This is a documented known issue in the assignment
        """
        logger.info("TEST: Direct URL access to all category slugs")
        
        failed_categories = []
        working_categories = []
        
        for category_name, category_path in CATEGORIES.items():
            url = f"{BASE_URL.rstrip('/')}{category_path}"
            logger.info(f"Testing direct access to: {url} ({category_name})")
            
            try:
                discover_page.navigate_to_url(url)
                
                # Check if page loaded correctly
                results_displayed = discover_page.are_results_displayed()
                
                if not results_displayed:
                    logger.info(f"Direct slug access failed for '{category_name}'")
                    failed_categories.append(category_name)
                else:
                    logger.info(f"Direct slug access worked for '{category_name}'")
                    working_categories.append(category_name)
                    
            except Exception as e:
                logger.error(f"Exception for '{category_name}': {e}")
                failed_categories.append(category_name)
        
        # If any category fails, mark as expected failure (known issue)
        if failed_categories:
            pytest.xfail(f"Direct URL access failed for {failed_categories}")
        else:
            logger.info("All categories work with direct URL access")
    
    def test_pagination_last_page_issue(self, discover_page):
        """
        Test: Verify last pagination page may not work (Known Issue)
        
        Steps:
            1. Get the last page number from pagination
            2. Click on the last page
            3. Observe if page loads correctly
        
        Expected: Last page may not function properly
        
        Note: This tests the documented issue that last few pages don't work
        """
        logger.info("TEST: Pagination last page (Known Issue)")
        
        try:
            # First, get the last page number
            last_page_num = discover_page.get_last_page_number()
            
            if last_page_num == 0:
                logger.info("Could not determine last page number")
                pytest.skip("Cannot test last page - page number not found")
                return
            
            logger.info(f"Attempting to navigate to last page: {last_page_num}")
            
            # Try to click the last page
            discover_page.click_last_page()
                        
            # Check if results are displayed
            results_displayed = discover_page.are_results_displayed()
            
            if not results_displayed:
                logger.info(f"No results on last page {last_page_num}")
                pytest.xfail(f"Last page ({last_page_num}) has no results")
            else:
                logger.info(f"Last page {last_page_num} loaded successfully")
            
        except Exception as e:
            logger.error(f"Error on last page: {e}")
            pytest.xfail(f"Last page failed with error: {e}")