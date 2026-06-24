import time
from abc import ABC, abstractmethod
from typing import List
from loguru import logger
from models.internship import Internship
from config import KEYWORDS, TARGET_CITIES

class BaseScraper(ABC):
    """Base class for all scrapers"""
    
    def __init__(self, platform_name: str):
        self.platform_name = platform_name
        self.internships = []
        logger.info(f"Initialized {platform_name} scraper")
    
    @abstractmethod
    def scrape(self) -> List[Internship]:
        """Main scraping method - implement in subclasses"""
        pass
    
    def check_keywords(self, text: str) -> List[str]:
        """Check if text contains any target keywords"""
        if not text:
            return []
        
        matched = []
        text_lower = text.lower()
        
        for keyword in KEYWORDS:
            if keyword.lower() in text_lower:
                matched.append(keyword)
        
        return matched
    
    def check_location(self, location: str) -> bool:
        """Check if location is in target cities"""
        if not location:
            return False
        
        for city in TARGET_CITIES:
            if city in location:
                return True
        
        return False
    
    def filter_internships(self, internships: List[Internship]) -> List[Internship]:
        """Filter internships by keywords and location"""
        filtered = []
        
        for internship in internships:
            # Check keywords
            keywords_matched = self.check_keywords(
                internship.job_description or "" + " " + internship.job_title or ""
            )
            
            if keywords_matched:
                internship.keywords_matched = keywords_matched
                filtered.append(internship)
            elif self.check_location(internship.location):
                filtered.append(internship)
        
        logger.info(f"Filtered {len(filtered)}/{len(internships)} internships")
        return filtered
    
    def delay(self, seconds: float = 1):
        """Add delay between requests"""
        time.sleep(seconds)
    
    def get_results(self) -> List[Internship]:
        """Get scraped internships"""
        return self.internships
