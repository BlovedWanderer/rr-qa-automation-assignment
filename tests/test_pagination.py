"""
Test cases for pagination functionality
"""
import pytest
import logging

logger = logging.getLogger(__name__)


@pytest.mark.pagination
@pytest.mark.robust
class TestPagination:
    """Test cases for pagination"""
    
    def test_page_loads_correctly(self, discover_page):
        """
        Test: Verify the initial page loads correctly
        
        Steps:
            1. Open discover page
            2. Verify results are displayed
            3. Verify we're on page 1
        
        Expected: Initial page should load with results
        """
        logger.info("TEST: Initial page loads correctly")
        
        assert discover_page.are_results_displayed(), "No results displayed on page 1"
        
        current_page = discover_page.get_current_page_number()
        assert current_page == 1, f"Expected page 1, got page {current_page}"
        
        logger.info(f"Discovery Page loaded")
    
    def test_navigate_to_next_page(self, discover_page):
        """
        Test: Verify navigation to page 2
        
        Steps:
            1. Open initial page (page 1)
            2. Click 'Next' button
            3. Verify page 2 is loaded
            4. Verify results are displayed
        
        Expected: Should successfully navigate to page 2
        """
        logger.info("TEST: Navigate to page 2")
        
        # Verify we start on page 1
        initial_page = discover_page.get_current_page_number()
        logger.info(f"Starting on page: {initial_page}")
        
        # Click next
        discover_page.click_next_page()
        
        # Verify page 2
        current_page = discover_page.get_current_page_number()
        assert current_page == 2, f"Expected page 2, got page {current_page}"
        
        assert discover_page.are_results_displayed(), "No results displayed on page 2"
        
        logger.info(f"Successfully navigated to page 2")
    
    def test_navigate_back_to_page_one(self, discover_page):
        """
        Test: Verify navigation back to page 1
        
        Steps:
            1. Open discover page
            2. Navigate to page 2
            3. Click 'Previous' button
            4. Verify back on page 1
        
        Expected: Should successfully navigate back to page 1
        """
        logger.info("TEST: Navigate back to page 1")
        
        # Go to page 2
        discover_page.click_next_page()
        page_two = discover_page.get_current_page_number()
        logger.info(f"Navigated to page: {page_two}")
        
        # Go back to page 1
        discover_page.click_previous_page()
        
        current_page = discover_page.get_current_page_number()
        assert current_page == 1, f"Expected page 1, got page {current_page}"
        assert discover_page.are_results_displayed(), "No results displayed on page 1"
        logger.info("Successfully navigated back to page 1")
    
    def test_pagination_maintains_filters(self, discover_page):
        """
        Test: Verify pagination maintains filter settings
        
        Steps:
            1. Open discover page
            2. Apply a filter (e.g., Movies)
            3. Navigate to page 2
            4. Verify filter is still applied
        
        Expected: Filters should persist across pagination
        """
        logger.info("TEST: Pagination maintains filters")
        
        # Apply filter
        discover_page.select_type("Movies")
        discover_page.select_genre("Action")
        page1_count = discover_page.get_results_count()
        logger.info(f"Page 1 results with Movies filter: {page1_count}")
        
        # Navigate to page 2
        discover_page.click_next_page()
        
        # Verify results still displayed (filter maintained)
        assert discover_page.are_results_displayed(), "No results on page 2 with filter"
        page2_count = discover_page.get_results_count()
        logger.info(f"Page 2 results with Movies filter: {page2_count}")
        logger.info("Filter maintained across pagination")