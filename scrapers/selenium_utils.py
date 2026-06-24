from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from loguru import logger
from config import USE_HEADLESS, BROWSER_TIMEOUT, PAGE_LOAD_WAIT, HEADERS

class SeleniumDriver:
    """Utility class for Selenium operations"""
    
    def __init__(self):
        self.driver = None
    
    def initialize(self):
        """Initialize Chrome WebDriver"""
        chrome_options = Options()
        
        if USE_HEADLESS:
            chrome_options.add_argument("--headless")
        
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument(f"user-agent={HEADERS['User-Agent']}")
        
        try:
            self.driver = webdriver.Chrome(options=chrome_options)
            self.driver.set_page_load_timeout(PAGE_LOAD_WAIT)
            logger.info("Selenium WebDriver initialized")
        except Exception as e:
            logger.error(f"Failed to initialize WebDriver: {e}")
            raise
    
    def get_page(self, url: str):
        """Load a page with Selenium"""
        try:
            logger.info(f"Loading page: {url}")
            self.driver.get(url)
            return self.driver
        except Exception as e:
            logger.error(f"Failed to load page {url}: {e}")
            raise
    
    def wait_for_element(self, by: By, value: str, timeout: int = BROWSER_TIMEOUT):
        """Wait for element to be present"""
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located((by, value))
            )
            return element
        except Exception as e:
            logger.error(f"Element not found: {by} = {value}")
            return None
    
    def close(self):
        """Close WebDriver"""
        if self.driver:
            self.driver.quit()
            logger.info("WebDriver closed")
