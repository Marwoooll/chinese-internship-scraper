import pandas as pd
import json
from pathlib import Path
from datetime import datetime
from loguru import logger
from typing import List
from models.internship import Internship
from config import OUTPUT_FORMAT, PROCESSED_DATA_DIR, RAW_DATA_DIR

class DataHandler:
    """Handle data export and processing"""
    
    def __init__(self):
        self._ensure_directories()
    
    def _ensure_directories(self):
        """Ensure output directories exist"""
        Path(PROCESSED_DATA_DIR).mkdir(parents=True, exist_ok=True)
        Path(RAW_DATA_DIR).mkdir(parents=True, exist_ok=True)
    
    def save_internships(self, internships: List[Internship]) -> dict:
        """Save internships to CSV and/or JSON"""
        results = {}
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if not internships:
            logger.warning("No internships to save")
            return results
        
        # Convert to dictionaries
        data = [internship.to_dict() for internship in internships]
        
        # Save as JSON
        if "json" in OUTPUT_FORMAT:
            json_file = self._save_json(data, timestamp)
            results["json"] = json_file
        
        # Save as CSV
        if "csv" in OUTPUT_FORMAT:
            csv_file = self._save_csv(data, timestamp)
            results["csv"] = csv_file
        
        logger.info(f"Saved {len(internships)} internships")
        return results
    
    def _save_json(self, data: list, timestamp: str) -> str:
        """Save data as JSON"""
        try:
            filename = f"internships_{timestamp}.json"
            filepath = Path(PROCESSED_DATA_DIR) / filename
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            
            logger.info(f"Saved JSON: {filepath}")
            return str(filepath)
        
        except Exception as e:
            logger.error(f"Error saving JSON: {e}")
            return ""
    
    def _save_csv(self, data: list, timestamp: str) -> str:
        """Save data as CSV"""
        try:
            filename = f"internships_{timestamp}.csv"
            filepath = Path(PROCESSED_DATA_DIR) / filename
            
            df = pd.DataFrame(data)
            df.to_csv(filepath, index=False, encoding='utf-8-sig')
            
            logger.info(f"Saved CSV: {filepath}")
            return str(filepath)
        
        except Exception as e:
            logger.error(f"Error saving CSV: {e}")
            return ""
    
    def load_json(self, filepath: str) -> List[Internship]:
        """Load internships from JSON file"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            internships = [Internship(**item) for item in data]
            return internships
        
        except Exception as e:
            logger.error(f"Error loading JSON: {e}")
            return []
    
    def load_csv(self, filepath: str) -> List[Internship]:
        """Load internships from CSV file"""
        try:
            df = pd.read_csv(filepath)
            
            internships = []
            for _, row in df.iterrows():
                internship = Internship(**row.to_dict())
                internships.append(internship)
            
            return internships
        
        except Exception as e:
            logger.error(f"Error loading CSV: {e}")
            return []
    
    def deduplicate(self, internships: List[Internship]) -> List[Internship]:
        """Remove duplicate internships"""
        seen = set()
        unique = []
        
        for internship in internships:
            key = (internship.job_title, internship.company_name, internship.location)
            
            if key not in seen:
                seen.add(key)
                unique.append(internship)
        
        logger.info(f"Deduplicated: {len(unique)} unique internships from {len(internships)}")
        return unique
