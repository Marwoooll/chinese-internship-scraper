import requests
from bs4 import BeautifulSoup
from loguru import logger
from typing import List
from models.internship import Internship
from scrapers.base_scraper import BaseScraper
from config import HEADERS, KEYWORDS, TARGET_CITIES

class BossScraper(BaseScraper):
    """Scraper for BOSS Direct (zhipin.com)"""
    
    def __init__(self):
        super().__init__("BOSS Direct")
        self.base_url = "https://www.zhipin.com"
        self.session = requests.Session()
        self.session.headers.update(HEADERS)
    
    def scrape(self) -> List[Internship]:
        """Scrape internship positions from BOSS Direct"""
        try:
            logger.info("Starting BOSS Direct scraper")
            
            for city in TARGET_CITIES:
                for keyword in KEYWORDS:
                    self._scrape_city_keyword(city, keyword)
            
            # Filter results
            self.internships = self.filter_internships(self.internships)
            logger.info(f"BOSS scraper completed: {len(self.internships)} internships found")
            
        except Exception as e:
            logger.error(f"Error in BOSS scraper: {e}")
        
        return self.internships
    
    def _scrape_city_keyword(self, city: str, keyword: str):
        """Scrape specific city and keyword combination"""
        try:
            # URL format for BOSS Direct search
            url = f"{self.base_url}/web/geek/search"
            
            params = {
                "query": keyword,
                "city": self._get_city_code(city),
                "workYearStart": 0,
                "workYearEnd": 3,
            }
            
            logger.info(f"Scraping: city={city}, keyword={keyword}")
            response = self.session.get(url, params=params, timeout=10)
            response.encoding = 'utf-8'
            
            if response.status_code == 200:
                self._parse_boss_page(response.text, city, keyword)
            else:
                logger.warning(f"Failed to fetch page for {city}: {response.status_code}")
            
            self.delay(2)
        
        except Exception as e:
            logger.error(f"Error scraping {city}/{keyword}: {e}")
    
    def _parse_boss_page(self, html: str, city: str, keyword: str):
        """Parse BOSS Direct HTML page"""
        try:
            soup = BeautifulSoup(html, 'html.parser')
            
            # Find job listings (adjust selectors based on actual HTML)
            job_items = soup.find_all('div', class_='job-item')
            
            logger.info(f"Found {len(job_items)} job items")
            
            for item in job_items:
                try:
                    internship = self._parse_job_item(item, city, keyword)
                    if internship:
                        self.internships.append(internship)
                except Exception as e:
                    logger.warning(f"Error parsing job item: {e}")
        
        except Exception as e:
            logger.error(f"Error parsing page: {e}")
    
    def _parse_job_item(self, item, city: str, keyword: str) -> Internship:
        """Parse individual job item from BOSS Direct"""
        try:
            job_title = item.find('div', class_='job-name')?.text.strip()
            company_name = item.find('div', class_='company-name')?.text.strip()
            location = item.find('div', class_='job-location')?.text.strip()
            salary = item.find('div', class_='salary')?.text.strip()
            job_url = item.find('a')?.get('href', '')
            job_description = item.find('div', class_='job-desc')?.text.strip()
            
            if not job_title or not company_name:
                return None
            
            internship = Internship(
                job_title=job_title,
                company_name=company_name,
                location=location or city,
                platform=self.platform_name,
                salary=salary,
                job_url=job_url,
                job_description=job_description,
                keywords_matched=[keyword]
            )
            
            return internship
        
        except Exception as e:
            logger.warning(f"Error parsing job item: {e}")
            return None
    
    def _get_city_code(self, city: str) -> str:
        """Get BOSS Direct city code"""
        city_codes = {
            "北京": "101010100",
            "上海": "101020100",
            "南京": "101190100",
            "广州": "101280100",
        }
        return city_codes.get(city, "")
