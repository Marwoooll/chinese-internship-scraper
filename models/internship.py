from dataclasses import dataclass, asdict, field
from datetime import datetime
from typing import List, Optional
import json

@dataclass
class Internship:
    """Data model for internship position"""
    
    job_title: str
    company_name: str
    location: str
    platform: str
    
    # Optional fields
    job_description: Optional[str] = None
    requirements: Optional[str] = None
    duration: Optional[str] = None
    salary: Optional[str] = None
    skills_required: Optional[List[str]] = field(default_factory=list)
    application_deadline: Optional[str] = None
    job_url: Optional[str] = None
    company_url: Optional[str] = None
    
    # Metadata
    scraped_at: str = field(default_factory=lambda: datetime.now().isoformat())
    keywords_matched: List[str] = field(default_factory=list)
    
    def to_dict(self):
        """Convert to dictionary"""
        return asdict(self)
    
    def to_json(self):
        """Convert to JSON string"""
        return json.dumps(self.to_dict(), ensure_ascii=False, indent=2)
    
    def __str__(self):
        return f"{self.company_name} - {self.job_title} ({self.location})"
