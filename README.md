# Chinese Internship Web Scraper

An automated web scraper to collect internship positions related to Indonesian market and International business from Chinese job platforms (BOSS Direct, Company Websites, etc.)

## Target Information
- **Geographic Focus**: Beijing, Nanjing, Shanghai, Guangzhou
- **Position Types**: Internship, Indonesian Management Trainee
- **Keywords**: "印尼" (Indonesia), "海外" (Overseas)
- **Data Collected**: Job title, Company, Location, Duration, Requirements, Salary, Deadline, Skills, Job Description

## Supported Platforms
- BOSS Direct (boss.com.cn / zhipin.com)
- Lagou (lagou.com) - Major job platform
- 51job (51job.com)
- Zhipin (zhipin.com)
- Company official websites

## Output Format
- JSON
- CSV

## Project Structure
```
.
├── README.md
├── requirements.txt
├── config.py
├── scrapers/
│   ├── __init__.py
│   ├── base_scraper.py
│   ├── boss_scraper.py
│   ├── lagou_scraper.py
│   └── selenium_utils.py
├── data/
│   ├── raw/
│   ├── processed/
│   └── internships.csv
├── utils/
│   ├── __init__.py
│   ├── data_handler.py
│   ├── logger.py
│   └── proxy_handler.py
├── models/
│   ├── __init__.py
│   └── internship.py
├── main.py
└── scheduler.py
```

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/Marwoooll/chinese-internship-scraper.git
cd chinese-internship-scraper
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure settings
- Copy `.env.example` to `.env`
- Edit `config.py` for customization

### 5. Run the scraper
```bash
python main.py
```

## Daily Automation

For daily automated scraping at a scheduled time:

```bash
python scheduler.py
```

The scheduler will run daily at the time specified in `config.py` (default: 09:00 Shanghai time)

## Output Files

Results are saved to `data/processed/` in both JSON and CSV formats:
- `internships_YYYYMMDD_HHMMSS.json`
- `internships_YYYYMMDD_HHMMSS.csv`

## Features

✅ Multi-platform scraping (BOSS, Lagou, 51job)
✅ Keyword filtering (印尼, 海外)
✅ Location filtering (Beijing, Shanghai, Nanjing, Guangzhou)
✅ Duplicate detection
✅ Automatic deduplication
✅ Structured data export (JSON, CSV)
✅ Daily scheduling
✅ Comprehensive logging

## Data Model

Each internship contains:
- `job_title` - Position title
- `company_name` - Company name
- `location` - Job location
- `platform` - Source platform
- `job_description` - Full job description
- `requirements` - Position requirements
- `duration` - Internship duration
- `salary` - Salary range
- `skills_required` - Required skills (list)
- `application_deadline` - Application deadline
- `job_url` - Link to job posting
- `company_url` - Company website
- `scraped_at` - Timestamp
- `keywords_matched` - Matched keywords

## Legal Notice

⚠️ **Important**: 
- Respect each website's `robots.txt` and terms of service
- Use appropriate delays between requests (already configured)
- This tool is for educational and research purposes
- Users are responsible for compliance with local laws and website policies

## Troubleshooting

### Selenium WebDriver Issues
- Download ChromeDriver matching your Chrome version from https://chromedriver.chromium.org/
- Place it in your PATH or specify the path in code

### Connection Errors
- Check your internet connection
- Try enabling proxy mode in `config.py`
- Increase request timeout values

### No Results Found
- Verify keywords in `config.py`
- Check target cities and platform URLs
- Review logs for detailed error messages

## Future Enhancements

- [ ] Database integration (PostgreSQL/MongoDB)
- [ ] Email notifications for new positions
- [ ] Web dashboard for results
- [ ] Advanced filtering options
- [ ] API endpoint
- [ ] Data analytics and reporting
- [ ] Company profile integration
- [ ] Skill extraction with NLP

## License

MIT License

## Support

For issues or questions, please open an issue on GitHub.
