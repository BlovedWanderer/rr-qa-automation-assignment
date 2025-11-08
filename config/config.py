"""
Configuration file for test automation suite
"""
import os
from pathlib import Path

# Base Configuration
BASE_URL = "https://tmdb-discover.surge.sh/"
IMPLICIT_WAIT = 10
EXPLICIT_WAIT = 10
PAGE_LOAD_TIMEOUT = 15

# Browser Configuration
BROWSER = "chrome"  
HEADLESS = True

# API Configuration
TMDB_API_BASE = "https://api.themoviedb.org/3"

# Project Paths
PROJECT_ROOT = Path(__file__).parent.parent
REPORTS_DIR = PROJECT_ROOT / "reports"
LOGS_DIR = PROJECT_ROOT / "logs"

# Ensure directories exist
REPORTS_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)

# Test Data
CATEGORIES = {
    "popular": "/popular",
    "trending": "/trend",      
    "newest": "/new",          
    "top_rated": "/top"        
}