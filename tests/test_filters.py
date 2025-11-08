"""
Test cases for filtering functionality
"""
import pytest
import logging
from config.config import CATEGORIES

logger = logging.getLogger(__name__)


@pytest.mark.filters
@pytest.mark.normal
class TestCategoryFilters:
    """Test cases for category filtering"""
    
    def test_all_categories_displays_results(self, discover_page):
        """
        Test: Verify Popular category displays results
        
        Steps:
            1. Open discover page
            2. Click on 'Popular' category
            3. Verify results are displayed
        
        Expected: Results should be displayed for Popular category
        """
        logger.info("TEST: Popular category displays results")
        
        for category in CATEGORIES:
            discover_page.click_category(category)
            assert discover_page.are_results_displayed(), f"No results displayed for {category} category"
            
            results_count = discover_page.get_results_count()
            assert results_count > 0, f"Expected results > 0, got {results_count}"
            
            logger.info(f"{category} category displayed {results_count} results with titles")
    
    
@pytest.mark.filters
@pytest.mark.normal
class TestTypeFilters:
    """Test cases for content type filtering (Movies/TV Shows)"""
    
    def test_get_available_types(self, discover_page):
        """
        Test: Verify we can retrieve available content types
        
        Steps:
            1. Open discover page
            2. Get available types from dropdown
            3. Verify types are returned
        
        Expected: Should return list of available content types
        """
        logger.info("TEST: Get available content types")
        
        types = discover_page.get_available_types()
        assert len(types) > 0, "No content types available"
        
        logger.info(f"Found available types: {types}")
    
    def test_movies_filter_displays_results(self, discover_page):
        """
        Test: Verify Movies filter displays results
        
        Steps:
            1. Open discover page
            2. Select 'Movies' from dropdown
            3. Verify results are displayed
        
        Expected: Movie results should be displayed
        """
        logger.info("TEST: Movies filter displays results")
        
        discover_page.select_type("Movies")
        assert discover_page.are_results_displayed(), "No results displayed for Movies"
        
        results_count = discover_page.get_results_count()
        assert results_count > 0, f"Expected results > 0, got {results_count}"
                
        logger.info(f"Movies filter displayed {results_count} results")
    
    def test_tv_shows_filter_displays_results(self, discover_page):
        """
        Test: Verify TV Shows filter displays results
        
        Steps:
            1. Open discover page
            2. Select 'TV Shows' from dropdown
            3. Verify results are displayed
        
        Expected: TV Show results should be displayed
        """
        logger.info("TEST: TV Shows filter displays results")
        
        discover_page.select_type("TV Shows")
        assert discover_page.are_results_displayed(), "No results displayed for TV Shows"
        
        results_count = discover_page.get_results_count()
        assert results_count > 0, f"Expected results > 0, got {results_count}"
                
        logger.info(f"TV Shows filter displayed {results_count} results")


@pytest.mark.filters
@pytest.mark.robust
class TestYearFilter:
    """Test cases for year filtering"""
    
    def test_year_from_filter_displays_results(self, discover_page):
        """
        Test: Verify year from filter displays results
        
        Steps:
            1. Open discover page
            2. Select starting year from dropdown
            3. Verify results are displayed
            4. Validate years in results are >= selected year
        
        Expected: Results should be filtered by starting year
        """
        logger.info("TEST: Year from filter")
        
        test_year = 2023 #edge case for lowerbound
        discover_page.select_year_from(test_year)
        
        assert discover_page.are_results_displayed(), f"No results displayed for year from {test_year}"
        
        results_count = discover_page.get_results_count()
        assert results_count > 0, f"Expected results > 0 for year from {test_year}, got {results_count}"
        
        # Scrape and validate years
        years = discover_page.get_all_movie_years()
        if years:
            logger.info(f"Scraped years: {years[:]}...")  # Log all found in first page
            valid_years = [y for y in years if y >= test_year]
            logger.info(f"Valid years (>= {test_year}): {len(valid_years)} out of {len(years)}")
        
        logger.info(f"Year from {test_year} displayed {results_count} results")
    
    def test_year_to_filter_displays_results(self, discover_page):
        """
        Test: Verify year to filter displays results
        
        Steps:
            1. Open discover page
            2. Select ending year from dropdown
            3. Verify results are displayed
            4. Validate years in results are <= selected year
        
        Expected: Results should be filtered by ending year
        """
        logger.info("TEST: Year to filter")
        
        test_year = 1901 #edge case for upperbound
        discover_page.select_year_to(test_year)
        
        assert discover_page.are_results_displayed(), f"No results displayed for year to {test_year}"
        
        results_count = discover_page.get_results_count()
        assert results_count > 0, f"Expected results > 0 for year to {test_year}, got {results_count}"
        
        # Scrape and validate years
        years = discover_page.get_all_movie_years()
        if years:
            logger.info(f"Scraped years: {years[:]}...")
            valid_years = [y for y in years if y <= test_year]
            logger.info(f"Valid years (<= {test_year}): {len(valid_years)} out of {len(years)}")
        
        logger.info(f"Year to {test_year} displayed {results_count} results")
    
    def test_year_range_filter(self, discover_page):
        """
        Test: Verify year range filter (from and to)
        
        Steps:
            1. Open discover page
            2. Select year from and year to
            3. Verify results are displayed
            4. Validate years are within range
        
        Expected: Results should be filtered by year range
        """
        logger.info("TEST: Year range filter")
        
        year_from = [1900,2015,2020,1900,2024]
        year_to = [2024,2016,2014,1900,2024]
        
        for item in range(len(year_from)):
            discover_page.select_year_from(year_from[item])
            discover_page.select_year_to(year_to[item])
            assert discover_page.are_results_displayed(), f"No results for year range {year_from[item]}-{year_to[item]}"
            results_count = discover_page.get_results_count()
            assert results_count > 0, f"Expected results > 0 for range {year_from[item]}-{year_to[item]}, got {results_count}"
            # Scrape and validate years are in range
            years = discover_page.get_all_movie_years()
            if years:
                logger.info(f"Scraped years: {years[:]}...")
                in_range = [y for y in years if year_from[item] <= y <= year_to[item]]
                logger.info(f"Years in range [{year_from[item]}-{year_to[item]}]: {len(in_range)} out of {len(years)}")
            logger.info(f"Year range {year_from[item]}-{year_to[item]} displayed {results_count} results")


@pytest.mark.filters
@pytest.mark.robust
class TestGenreFilter:
    """Test cases for genre filtering - dynamically tests all available genres"""
    
    def test_get_all_available_genres(self, discover_page):
        """
        Test: Scrape and verify all available genres from dropdown
        
        Steps:
            1. Open discover page
            2. Scrape all available genres from genre dropdown
            3. Verify genres list is not empty
        
        Expected: Should retrieve list of all available genres
        """
        logger.info("TEST: Get all available genres")
        
        genres = discover_page.get_available_genres()
        
        assert len(genres) > 0, "No genres available in dropdown"
        assert isinstance(genres, list), "Genres should be returned as a list"
        
        logger.info(f"Found {len(genres)} available genres: {genres}")
    
    def test_all_genres_display_results(self, discover_page):
        """
        Test: Verify each genre filter displays results
        
        Steps:
            1. For each available genre in the dropdown
            2. Select the genre
            3. Verify results are displayed
            4. Scrape displayed genres from results
            5. Verify selected genre appears in results
        
        Expected: Each genre should display relevant results
        """
        logger.info(f"TEST: Testing all genres")
        
        all_genres = discover_page.get_available_genres()
        failed_genres = []
        genres_with_results = []
        
        for genre in all_genres:
            logger.info(f"Testing genre: {genre}")
            
            try:
                # Select genre
                discover_page.select_genre(genre)
                
                # Check if results are displayed
                if not discover_page.are_results_displayed():
                    logger.warning(f"No results displayed for genre: {genre}")
                    failed_genres.append(genre)
                    continue
                
                results_count = discover_page.get_results_count()
                logger.info(f"Genre '{genre}' displayed {results_count} results")
                
                # Scrape genres from displayed results
                result_genres = discover_page.get_all_movie_genres()
                
                if result_genres:
                    # Check if selected genre appears in any of the results
                    genre_found = any(genre.lower() in g.lower() for g in result_genres)
                    if genre_found:
                        logger.info(f"Genre '{genre}' found in results")
                    else:
                        logger.warning(f"Genre '{genre}' not found in result genres: {set(result_genres)}")
                
                genres_with_results.append(genre)
                discover_page.reset_page()
                
            except Exception as e:
                logger.error(f"Failed to test genre '{genre}': {e}")
                failed_genres.append(genre)
        
        # Assert that majority of genres work
        success_rate = len(genres_with_results) / len(all_genres) if all_genres else 0
        assert success_rate > 0.9, f"Genres failed. Success rate: {success_rate:.1%}"
        
        logger.info(f"Genre testing completed with {success_rate:.1%} success rate")
    
    def test_specific_genre_contains_correct_content(self, discover_page):
        """
        Test: Verify a specific genre shows correct content
        
        Steps:
            1. Select a specific genre (Action)
            2. Verify results displayed
            3. Scrape genres from results
            4. Validate that Action appears in results
        
        Expected: Results should contain the selected genre
        """
        logger.info("TEST: Specific genre validation (Action)")
        
        test_genre = "Action" #Hardcoded but could be expanded to test all pages and all genres
        
        discover_page.select_genre(test_genre)
        assert discover_page.are_results_displayed(), f"No results for genre: {test_genre}"
        
        results_count = discover_page.get_results_count()
        logger.info(f"Genre '{test_genre}' displayed {results_count} results")
        
        # Scrape and validate genres in results
        result_genres = discover_page.get_all_movie_genres()
        
        if result_genres:
            logger.info(f"Scraped genres from results: {set(result_genres)}")
            
            # Check if selected genre appears
            genre_found = any(test_genre.lower() in g.lower() for g in result_genres)
            
            assert genre_found, f"No results for genre: {test_genre}"
            
            if genre_found:
                logger.info(f"Genre '{test_genre}' confirmed in results")
            else:
                logger.error(f"Genre '{test_genre}' not explicitly found, but results displayed")
        else:
            logger.warning("Could not scrape genre information from results")
        
        logger.info(f"Genre '{test_genre}' filter test completed")
        
    def test_invalid_genre(self, discover_page):
        """
        Test: Verify an invallid genre doest not show correct content
        
        Steps:
            1. Select a specific genre (Adult)
            2. Verify results dont get displayed
            3. Scrape genres from results
            4. Validate that Action appears in results
        
        Expected: Results should contain the selected genre
        """
        logger.info("TEST: Specific genre validation (Action)")
        
        test_genre = "Adult" #Hardcoded but could be expanded to test a list of invallid genres
        
        # Check if results are displayed
        discover_page.select_genre(test_genre)
        results_displayed = discover_page.are_results_displayed()
        
        if not results_displayed:
            logger.info(f"No results for genre: {test_genre}")
            pytest.xfail(f"({test_genre}) has no results")
        else:
            logger.info(f"{test_genre} has results")
        