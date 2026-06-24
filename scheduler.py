#!/usr/bin/env python3
"""
Scheduler for daily internship scraping
"""

import schedule
import time
from datetime import datetime
from loguru import logger
from utils.logger import setup_logger
from main import run_all_scrapers
from utils.data_handler import DataHandler
from config import SCHEDULE_TIME, TIMEZONE

# Setup logging
setup_logger()

def scheduled_scrape():
    """Scheduled scraping job"""
    
    logger.info(f"Scheduled scraping started at {datetime.now()}")
    
    try:
        # Run scrapers
        internships = run_all_scrapers()
        
        if internships:
            # Deduplicate and save
            data_handler = DataHandler()
            internships = data_handler.deduplicate(internships)
            results = data_handler.save_internships(internships)
            
            logger.info(f"Scheduled scraping completed: {len(internships)} internships found")
            logger.info(f"Results: {results}")
        else:
            logger.warning("No internships found in scheduled scrape")
    
    except Exception as e:
        logger.error(f"Error in scheduled scraping: {e}")

def start_scheduler():
    """Start the scheduler"""
    
    logger.info(f"Scheduler started. Task scheduled for {SCHEDULE_TIME} daily ({TIMEZONE})")
    
    # Schedule daily task
    schedule.every().day.at(SCHEDULE_TIME).do(scheduled_scrape)
    
    # Keep scheduler running
    try:
        while True:
            schedule.run_pending()
            time.sleep(60)  # Check every minute
    
    except KeyboardInterrupt:
        logger.info("Scheduler stopped by user")

if __name__ == "__main__":
    start_scheduler()
