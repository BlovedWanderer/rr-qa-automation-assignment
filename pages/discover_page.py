"""
Page Object Model for TMDB Discover page
"""
import logging
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from config.config import EXPLICIT_WAIT, BASE_URL, CATEGORIES

logger = logging.getLogger(__name__)

class DiscoverPage:
    """Page Object for TMDB Discover page"""
    
    # Locators - Based on actual HTML structure
    CATEGORY_LINKS = {
        "popular": (By.XPATH, "//a[@href='/popular']"),
        "trending": (By.XPATH, "//a[@href='/trend']"),
        "newest": (By.XPATH, "//a[@href='/new']"),
        "top_rated": (By.XPATH, "//a[@href='/top']")
    }
    
    # React Select Dropdowns (NOT standard select elements)
    TYPE_INPUT = (By.ID, "react-select-2-input")
    GENRE_INPUT = (By.ID, "react-select-3-input")
    YEAR_FROM_INPUT = (By.ID, "react-select-4-input")
    YEAR_TO_INPUT = (By.ID, "react-select-5-input")
    
    # React Select - Current value display
    TYPE_CURRENT_VALUE = (By.XPATH, "//div[@id='react-select-2-input']/ancestor::div[contains(@class, 'css-1hwfws3')]//div[contains(@class, 'singleValue')]")
    GENRE_CURRENT_VALUE = (By.XPATH, "//div[@id='react-select-3-input']/ancestor::div[contains(@class, 'css-1hwfws3')]//div[contains(@class, 'singleValue')]")
    
    # React Select - Menu options (appear after clicking)
    REACT_SELECT_OPTION = (By.XPATH, "//div[contains(@class, 'css') and contains(@class, 'option')]")
    
    # Movie Cards - Based on actual HTML
    MOVIE_CARDS = (By.XPATH, "//div[contains(@class, 'flex') and contains(@class, 'flex-col') and contains(@class, 'items-center') and .//img[@alt='Movie Poster']]")
    
    # Within each card
    MOVIE_TITLE = (By.XPATH, ".//p[contains(@class, 'text-blue-500') and contains(@class, 'font-bold')]")
    MOVIE_INFO = (By.XPATH, ".//p[contains(@class, 'text-gray-500') and contains(@class, 'font-light')]")  # Contains "Genre, Year"
    
    # Pagination - Based on actual HTML
    PAGINATION_CONTAINER = (By.ID, "react-paginate")
    PAGINATION_NEXT = (By.XPATH, "//li[@class='next']//a")
    PAGINATION_PREV = (By.XPATH, "//li[@class='previous']//a")
    PAGINATION_SELECTED = (By.XPATH, "//li[@class='selected']//a")
        
    def __init__(self, driver):
        """
        Initialize DiscoverPage
        
        Args:
            driver: WebDriver instance
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, EXPLICIT_WAIT)
        logger.info("DiscoverPage initialized")
    
    def open(self):
        """Open the discover page"""
        logger.info(f"Opening URL: {BASE_URL}")
        self.driver.get(BASE_URL)
        time.sleep(2)  # Give React time to load
        logger.info("Page loaded successfully")
    
    def wait_for_loading_complete(self, wait_time=2):
        """Wait for content to load (React takes time)"""
        time.sleep(wait_time)  # Simple wait for React to update
        logger.debug("Loading complete")
    
    def click_category(self, category: str):
        """
        Click on a category link
        
        Args:
            category: Category name (popular, trending, newest, top_rated)
        """
        logger.info(f"Clicking category: {category}")
        try:
            locator = self.CATEGORY_LINKS.get(category.lower())
            if not locator:
                raise ValueError(f"Unknown category: {category}")
            
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
            self.wait_for_loading_complete()
            logger.info(f"Category '{category}' clicked successfully")
        except Exception as e:
            logger.error(f"Failed to click category '{category}': {e}")
            raise
    
    def _interact_with_react_select(self, input_locator, value_to_select: str):
        """
        Interact with React Select dropdown
        
        Args:
            input_locator: Tuple (By, locator) for the input element
            value_to_select: Text value to select
        """
        try:
            # Find the input element first
            input_element = self.wait.until(EC.presence_of_element_located(input_locator))
            
            # Click on the CONTAINER (parent element) instead of the input
            # The container is the clickable area that opens the dropdown
            container = input_element.find_element(
                By.XPATH, 
                "./ancestor::div[contains(@class, 'css-yk16xz-control') or contains(@class, 'control')]"
            )
            
            # Scroll into view and click
            self.driver.execute_script("arguments[0].scrollIntoView(true);", container)
            time.sleep(0.3)
            container.click()
            time.sleep(0.5)  # Wait for dropdown to appear
            
            # Now type in the input to filter options
            input_element.send_keys(value_to_select)
            time.sleep(0.5)  # Wait for filtering
            
            # Press Enter to select
            input_element.send_keys(Keys.ENTER)
            time.sleep(0.5)
            
            logger.info(f"Selected '{value_to_select}' from React Select")
        except Exception as e:
            logger.error(f"Failed to interact with React Select: {e}")
            raise
    
    def select_type(self, content_type: str):
        """
        Select content type from React Select dropdown
        
        Args:
            content_type: Type (e.g., "Movie", "TV Show")
        """
        logger.info(f"Selecting content type: {content_type}")
        try:
            self._interact_with_react_select(self.TYPE_INPUT, content_type)
            self.wait_for_loading_complete()
            logger.info(f"Content type '{content_type}' selected successfully")
        except Exception as e:
            logger.error(f"Failed to select content type '{content_type}': {e}")
            raise
    
    def get_available_types(self) -> list:
        """
        Get available content types (simplified - returns common options)
        
        Returns:
            list: List of available content types
        """
        # Here I
        # In a real scenario, scrape the dropdown
        types = ["Movie", "TV Show"]
        logger.info(f"Available types: {types}")
        return types
    
    def select_year_from(self, year: int):
        """
        Select starting year from React Select dropdown
        
        Args:
            year: Starting year to select
        """
        logger.info(f"Selecting year from: {year}")
        try:
            self._interact_with_react_select(self.YEAR_FROM_INPUT, str(year))
            self.wait_for_loading_complete()
            logger.info(f"Year from '{year}' selected successfully")
        except Exception as e:
            logger.error(f"Failed to select year from '{year}': {e}")
            raise
    
    def select_year_to(self, year: int):
        """
        Select ending year from React Select dropdown
        
        Args:
            year: Ending year to select
        """
        logger.info(f"Selecting year to: {year}")
        try:
            self._interact_with_react_select(self.YEAR_TO_INPUT, str(year))
            self.wait_for_loading_complete()
            logger.info(f"Year to '{year}' selected successfully")
        except Exception as e:
            logger.error(f"Failed to select year to '{year}': {e}")
            raise
    
    def get_available_genres(self) -> list:
        """
        Scrape available genres from React Select dropdown
        
        Returns:
            list: List of all available genre names
        """
        logger.info("Getting available genres from React Select")
        try:
            # Click to open dropdown
            genre_input = self.wait.until(EC.element_to_be_clickable(self.GENRE_INPUT))
            genre_input.click()
            time.sleep(1)  # Wait for dropdown to appear
            
            # Get all options
            options = self.driver.find_elements(By.XPATH, "//div[contains(@id, 'react-select-3-option')]")
            
            genres = []
            for option in options:
                text = option.text.strip()
                if text and text not in ['Select...', 'All']:
                    genres.append(text)
            
            # Close dropdown by clicking elsewhere or pressing ESC
            genre_input.send_keys(Keys.ESCAPE)
            time.sleep(0.5)
            
            logger.info(f"Found {len(genres)} available genres: {genres}")
            return genres
        except Exception as e:
            logger.error(f"Failed to get available genres: {e}")
            # Return common genres as fallback
            fallback_genres = ["Action", "Adventure", "Animation", "Comedy", "Crime", "Documentary", 
                             "Drama", "Family", "Fantasy", "History", "Horror", "Music", 
                             "Mystery", "Romance", "Science Fiction", "Thriller", "War", "Western"]
            logger.info(f"Using fallback genres: {fallback_genres}")
            return fallback_genres
    
    def select_genre(self, genre: str):
        """
        Select genre from React Select dropdown
        
        Args:
            genre: Genre name
        """
        logger.info(f"Selecting genre: {genre}")
        try:
            self._interact_with_react_select(self.GENRE_INPUT, genre)
            self.wait_for_loading_complete()
            logger.info(f"Genre '{genre}' selected successfully")
        except Exception as e:
            logger.error(f"Failed to select genre '{genre}': {e}")
            raise
    
    def get_results_count(self) -> int:
        """
        Get count of movie cards displayed
        
        Returns:
            int: Number of movie cards
        """
        try:
            time.sleep(1)  # Wait for React to render
            cards = self.driver.find_elements(*self.MOVIE_CARDS)
            count = len(cards)
            logger.info(f"Found {count} movie cards")
            return count
        except Exception as e:
            logger.error(f"Failed to get results count: {e}")
            return 0
    
    def are_results_displayed(self) -> bool:
        """
        Check if results are displayed
        
        Returns:
            bool: True if results present
        """
        try:
            time.sleep(1)  # Wait for React
            cards_count = self.get_results_count()
            is_displayed = cards_count > 0
            logger.info(f"Results displayed: {is_displayed}")
            return is_displayed
        except Exception as e:
            logger.warning(f"Error checking results: {e}")
            return False
    
    def get_all_movie_titles(self) -> list:
        """
        Scrape all movie titles from current page
        
        Returns:
            list: List of movie titles
        """
        logger.info("Scraping movie titles")
        try:
            time.sleep(1)  # Wait for React
            cards = self.driver.find_elements(*self.MOVIE_CARDS)
            titles = []
            
            for card in cards:
                try:
                    title_element = card.find_element(*self.MOVIE_TITLE)
                    title = title_element.text.strip()
                    if title:
                        titles.append(title)
                except NoSuchElementException:
                    logger.debug("Title not found in card")
                    continue
            
            logger.info(f"Scraped {len(titles)} movie titles")
            return titles
        except Exception as e:
            logger.error(f"Failed to scrape movie titles: {e}")
            return []
    
    def get_all_movie_genres(self) -> list:
        """
        Scrape all genres from movie info text (format: "Genre, Year")
        
        Returns:
            list: List of genres found in displayed movies
        """
        logger.info("Scraping movie genres from results")
        try:
            time.sleep(1)  # Wait for React
            cards = self.driver.find_elements(*self.MOVIE_CARDS)
            all_genres = []
            
            for card in cards:
                try:
                    info_element = card.find_element(*self.MOVIE_INFO)
                    info_text = info_element.text.strip()  # e.g., "Drama, 2025"
                    
                    # Split by comma and take first part (genre)
                    if ',' in info_text:
                        genre = info_text.split(',')[0].strip()
                        if genre:
                            all_genres.append(genre)
                except NoSuchElementException:
                    logger.debug("Info not found in card")
                    continue
            
            logger.info(f"Scraped {len(all_genres)} genre tags from results")
            return all_genres
        except Exception as e:
            logger.error(f"Failed to scrape movie genres: {e}")
            return []
    
    def get_all_movie_years(self) -> list:
        """
        Scrape all release years from movie info text (format: "Genre, Year")
        
        Returns:
            list: List of release years
        """
        logger.info("Scraping movie years")
        try:
            time.sleep(1)  # Wait for React
            cards = self.driver.find_elements(*self.MOVIE_CARDS)
            years = []
            
            for card in cards:
                try:
                    info_element = card.find_element(*self.MOVIE_INFO)
                    info_text = info_element.text.strip()  # e.g., "Drama, 2025"
                    
                    # Split by comma and take second part (year)
                    if ',' in info_text:
                        year_str = info_text.split(',')[1].strip()
                        # Extract 4-digit year
                        import re
                        year_match = re.search(r'\d{4}', year_str)
                        if year_match:
                            years.append(int(year_match.group()))
                except (NoSuchElementException, ValueError, IndexError):
                    logger.debug("Year not found or invalid in card")
                    continue
            
            logger.info(f"Scraped {len(years)} movie years")
            return years
        except Exception as e:
            logger.error(f"Failed to scrape movie years: {e}")
            return []
    
    def click_next_page(self):
        """Click next pagination button"""
        logger.info("Clicking next page button")
        try:
            next_button = self.wait.until(EC.element_to_be_clickable(self.PAGINATION_NEXT))
            next_button.click()
            self.wait_for_loading_complete(wait_time=3)
            logger.info("Next page clicked successfully")
        except Exception as e:
            logger.error(f"Failed to click next page: {e}")
            raise
    
    def click_previous_page(self):
        """Click previous pagination button"""
        logger.info("Clicking previous page button")
        try:
            prev_button = self.wait.until(EC.element_to_be_clickable(self.PAGINATION_PREV))
            prev_button.click()
            self.wait_for_loading_complete(wait_time=3)
            logger.info("Previous page clicked successfully")
        except Exception as e:
            logger.error(f"Failed to click previous page: {e}")
            raise
    
    def get_current_page_number(self) -> int:
        """
        Get current page number from selected pagination item
        
        Returns:
            int: Current page number
        """
        try:
            time.sleep(0.5)
            page_element = self.driver.find_element(*self.PAGINATION_SELECTED)
            page_text = page_element.text.strip()
            page_number = int(page_text)
            logger.info(f"Current page: {page_number}")
            return page_number
        except Exception as e:
            logger.warning(f"Could not determine page number: {e}")
            return -1
    
    def navigate_to_url(self, url: str):
        """
        Navigate to specific URL
        
        Args:
            url: URL to navigate to
        """
        logger.info(f"Navigating to URL: {url}")
        self.driver.get(url)
        time.sleep(2)  # Wait for React
        
    def get_last_page_number(self) -> int:
        """
        Get the last available page number (the one before 'Next' button)
        
        Returns:
            int: Last page number available
        """
        try:
            time.sleep(0.5)
            # Find the <li> element right before <li class="next">
            last_page_element = self.driver.find_element(
                By.XPATH, 
                "//li[@class='next']/preceding-sibling::li[1]//a"
            )
            
            # Extract the page number from aria-label (e.g., "Page 53533")
            aria_label = last_page_element.get_attribute('aria-label')
            if aria_label and 'Page' in aria_label:
                page_number = int(aria_label.split('Page')[-1].strip())
                logger.info(f"Last page number: {page_number}")
                return page_number
            else:
                # Fallback: try to get text content
                page_text = last_page_element.text.strip()
                if page_text.isdigit():
                    page_number = int(page_text)
                    logger.info(f"Last page number: {page_number}")
                    return page_number
            
            logger.warning("Could not determine last page number")
            return 0
            
        except Exception as e:
            logger.error(f"Failed to get last page number: {e}")
            return 0
    
    def click_last_page(self):
        """
        Click on the last page number (the one before 'Next' button)
        """
        logger.info("Clicking last page button")
        try:
            # Find the <li> element right before <li class="next">
            last_page_button = self.wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//li[@class='next']/preceding-sibling::li[1]//a")
                )
            )
            
            page_number = last_page_button.text.strip()
            logger.info(f"Clicking last page: {page_number}")
            
            last_page_button.click()
            self.wait_for_loading_complete(wait_time=3)
            logger.info("Last page clicked successfully")
            
        except Exception as e:
            logger.error(f"Failed to click last page: {e}")
            raise
        
    def reset_page(self):
        """
        Reset/refresh the page to clear any filters or state
        """
        logger.info("Resetting page")
        self.driver.get(BASE_URL)
        time.sleep(2)  # Give React time to load
        logger.info("Page loaded successfully")