"""
Pytest configuration and fixtures
"""
import pytest
import logging
from utils.browser_helper import BrowserHelper
from pages.discover_page import DiscoverPage

logger = logging.getLogger(__name__)


@pytest.fixture(scope="function")
def driver():
    """
    Fixture to provide WebDriver instance
    
    Yields to the Test Environment:
        WebDriver: Configured browser driver
    """
    logger.info("=" * 80)
    logger.info("Setting up WebDriver")
    driver = BrowserHelper.get_driver()
    
    yield driver
    
    logger.info("Tearing down WebDriver")
    BrowserHelper.quit_driver(driver)
    logger.info("=" * 80)


@pytest.fixture(scope="function")
def discover_page(driver):
    """
    Fixture to provide DiscoverPage instance to web Browser
    
    Args:
        driver: WebDriver instance from driver fixture
        
    Yields:
        DiscoverPage: Page object instance
    """
    page = DiscoverPage(driver)
    page.open()
    return page