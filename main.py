#!/usr/bin/env python3
"""
Main entry point for Chinese Internship Web Scraper
"""

from loguru import logger
from utils.logger import setup_logger
from utils.data_handler import DataHandler
from scrapers.boss_scraper import BossScraper
from scrapers.lagou_scraper import LagouScraper
from models.internship import Internship
from typing import List

# Setup logging
setup_logger()

def run_all_scrapers() -> List[Internship]:
    """Run all available scrapers"""
    
    all_internships = []
    
    # Initialize scrapers
    scrapers = [
        BossScraper(),
        LagouScraper(),
        # Add more scrapers here
    ]
    
    # Run each scraper
    for scraper in scrapers:
        try:
            logger.info(f"Starting {scraper.platform_name} scraper...")
            internships = scraper.scrape()
            all_internships.extend(internships)
            logger.info(f"{scraper.platform_name}: Found {len(internships)} internships")
        
        except Exception as e:
            logger.error(f"Error running {scraper.platform_name} scraper: {e}")
    
    return all_internships

def main():
    """Main execution function"""
    
    logger.info("="*60)
    logger.info("Chinese Internship Web Scraper Started")
    logger.info("="*60)
    
    # Run scrapers
    internships = run_all_scrapers()
    
    if not internships:
        logger.warning("No internships found")
        return
    
    # Deduplicate
    data_handler = DataHandler()
    internships = data_handler.deduplicate(internships)
    
    # Save results
    results = data_handler.save_internships(internships)
    
    logger.info("="*60)
    logger.info(f"Scraping completed: {len(internships)} total internships")
    logger.info(f"Results saved:")
    for format_type, filepath in results.items():
        logger.info(f"  - {format_type.upper()}: {filepath}")
    logger.info("="*60)
    
    # Print summary
    _print_summary(internships)

def _print_summary(internships: List[Internship]):
    """Print summary statistics"""
    
    logger.info("\n" + "="*60)
    logger.info("SUMMARY")
    logger.info("="*60)
    
    # By platform
    by_platform = {}
    for internship in internships:
        by_platform[internship.platform] = by_platform.get(internship.platform, 0) + 1
    
    logger.info("\nBy Platform:")
    for platform, count in by_platform.items():
        logger.info(f"  {platform}: {count}")
    
    # By location
    by_location = {}
    for internship in internships:
        by_location[internship.location] = by_location.get(internship.location, 0) + 1
    
    logger.info("\nBy Location:")
    for location, count in sorted(by_location.items(), key=lambda x: x[1], reverse=True):
        logger.info(f"  {location}: {count}")
    
    # With salary information
    with_salary = len([i for i in internships if i.salary])
    logger.info(f"\nWith salary info: {with_salary}/{len(internships)}")
    
    logger.info("="*60 + "\n")

if __name__ == "__main__":
    main()
