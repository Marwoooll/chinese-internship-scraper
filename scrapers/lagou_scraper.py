import requests
from bs4 import BeautifulSoup
from loguru import logger
from typing import List
from models.internship import Internship
from scrapers.base_scraper import BaseScraper
from config import HEADERS, KEYWORDS, TARGET_CITIES

class LagouScraper(BaseScraper):
    """Scraper for Lagou (lagou.com)"""
    
    def __init__(self):
        super().__init__("Lagou")
        self.base_url = "https://www.lagou.com"
        self.session = requests.Session()
        self.session.headers.update(HEADERS)
    
    def scrape(self) -> List[Internship]:
        """Scrape internship positions from Lagou"""
        try:
            logger.info("Starting Lagou scraper")
            
            for city in TARGET_CITIES:
                for keyword in KEYWORDS:
                    self._scrape_city_keyword(city, keyword)
            
            self.internships = self.filter_internships(self.internships)
            logger.info(f"Lagou scraper completed: {len(self.internships)} internships found")
        
        except Exception as e:
            logger.error(f"Error in Lagou scraper: {e}")
        
        return self.internships
    
    def _scrape_city_keyword(self, city: str, keyword: str):
        """Scrape specific city and keyword combination"""
        try:
            url = f"{self.base_url}/jobs/list_{keyword}"
            
            params = {
                "city": city,
                "needAddtionalResult": False,
            }
            
            logger.info(f"Scraping Lagou: city={city}, keyword={keyword}")
            response = self.session.get(url, params=params, timeout=10)
            response.encoding = 'utf-8'
            
            if response.status_code == 200:
                self._parse_lagou_page(response.text, city, keyword)
            else:
                logger.warning(f"Failed to fetch Lagou page: {response.status_code}")
            
            self.delay(3)
        
        except Exception as e:
            logger.error(f"Error scraping Lagou {city}/{keyword}: {e}")
    
    def _parse_lagou_page(self, html: str, city: str, keyword: str):
        """Parse Lagou HTML page"""
        try:
            soup = BeautifulSoup(html, 'html.parser')
            job_items = soup.find_all('li', class_='clear')
            
            logger.info(f"Found {len(job_items)} Lagou job items")
            
            for item in job_items:
                try:
                    internship = self._parse_job_item(item, city, keyword)
                    if internship:
                        self.internships.append(internship)
                except Exception as e:
                    logger.warning(f"Error parsing Lagou job item: {e}")
        
        except Exception as e:
            logger.error(f"Error parsing Lagou page: {e}")
    
    def _parse_job_item(self, item, city: str, keyword: str) -> Internship:
        """Parse individual job item from Lagou"""
        try:
            job_title = item.find('h2')?.text.strip()
            company_name = item.find('a', class_='company')?.text.strip()
            location = item.find('span', class_='city')?.text.strip()
            salary = item.find('span', class_='salary')?.text.strip()
            job_url = item.find('h2', class_='positionName')?.find('a')?.get('href', '')
            
            if not job_title or not company_name:
                return None
            
            internship = Internship(
                job_title=job_title,
                company_name=company_name,
                location=location or city,
                platform=self.platform_name,
                salary=salary,
                job_url=job_url,
                keywords_matched=[keyword]
            )
            
            return internship
        
        except Exception as e:
            logger.warning(f"Error parsing Lagou job item: {e}")
            return None
