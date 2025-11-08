"""
Browser helper utilities for WebDriver management
"""
import logging
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from config.config import IMPLICIT_WAIT, PAGE_LOAD_TIMEOUT, HEADLESS

logger = logging.getLogger(__name__)


class BrowserHelper:
    """Helper class for browser operations"""
    
    @staticmethod
    def get_driver():
        """
        Initialize and return Chrome WebDriver
        
        Returns:
            WebDriver: Configured Chrome WebDriver instance
        """
        logger.info("Initializing Chrome WebDriver")
        
        options = Options()
        if HEADLESS:
            options.add_argument("--headless")
        
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-notifications")
                
        driver = webdriver.Chrome(options)
        driver.implicitly_wait(IMPLICIT_WAIT)
        driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)
        
        logger.info("Chrome WebDriver initialized successfully")
        return driver
    
    @staticmethod
    def quit_driver(driver):
        """
        Safely quit the WebDriver
        
        Args:
            driver: WebDriver instance to quit
        """
        if driver:
            try:
                logger.info("Closing browser")
                driver.quit()
                logger.info("Browser closed successfully")
            except Exception as e:
                logger.error(f"Error closing browser: {e}")