import os
from dotenv import load_dotenv

load_dotenv()

# ============= SCRAPER CONFIGURATION =============

# Target Cities
TARGET_CITIES = [
    "北京",      # Beijing
    "南京",      # Nanjing
    "上海",      # Shanghai
    "广州"       # Guangzhou
]

# Keywords to search
KEYWORDS = [
    "印尼",      # Indonesia
    "海外",      # Overseas
    "印度尼西亚" # Indonesia (alternative)
]

# Position types
POSITION_TYPES = [
    "实习",      # Internship
    "管理培训生", # Management Trainee
    "校招",      # Campus recruitment
]

# ============= PLATFORM CONFIGURATION =============

PLATFORMS = {
    "zhipin": {
        "enabled": True,
        "base_url": "https://www.zhipin.com",
        "delay": 2,
    },
    "lagou": {
        "enabled": True,
        "base_url": "https://www.lagou.com",
        "delay": 3,
    },
    "51job": {
        "enabled": True,
        "base_url": "https://www.51job.com",
        "delay": 2,
    },
}

# ============= OUTPUT CONFIGURATION =============

OUTPUT_FORMAT = ["json", "csv"]  # Both formats
DATA_DIR = "data/"
RAW_DATA_DIR = os.path.join(DATA_DIR, "raw/")
PROCESSED_DATA_DIR = os.path.join(DATA_DIR, "processed/")

# Output filenames with timestamp
OUTPUT_FILENAME = "internships_{timestamp}"

# ============= SCHEDULING =============

SCHEDULE_TIME = "09:00"  # Daily at 9 AM
TIMEZONE = "Asia/Shanghai"

# ============= SELENIUM CONFIGURATION =============

USE_HEADLESS = True
BROWSER_TIMEOUT = 30
PAGE_LOAD_WAIT = 10

# ============= PROXY CONFIGURATION =============

USE_PROXY = False
PROXY_LIST = [
    # Add proxy URLs here if needed
]

# ============= LOGGING =============

LOG_LEVEL = "INFO"
LOG_FILE = "logs/scraper.log"

# ============= REQUEST HEADERS =============

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
}

# ============= DATABASE (Optional) =============

USE_DATABASE = False
DATABASE_URL = os.getenv("DATABASE_URL", "")
