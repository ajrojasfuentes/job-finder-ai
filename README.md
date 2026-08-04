# Job Finder AI

A powerful, modular, and highly configurable internal Python API to scrape, filter, score, and export job listings based on [JobSpy](https://github.com/Bunsly/JobSpy). 

## 🚀 Features

- **No Hardcoding**: Fully configurable via Pydantic models. You can pass your own dictionaries/JSONs from any other Python script to configure the search.
- **Robust Scraping**: Built-in delays (jitter) between requests and error handling to reduce the risk of rate-limiting or blocking.
- **Advanced Filtering**: Regex-based filtering to dynamically include specific keywords or exclude unwanted roles (e.g., Senior, Manager).
- **Smart Scoring**: Assign weights to specific skills. The system will read the job description and calculate a total relevance score based on your weights.
- **Multi-format Exports**: Automatically export the processed dataframe into `CSV`, `JSON`, and `XLSX` (Excel) formats, or directly consume the Pandas DataFrame in memory.

## 📋 Installation

1. Clone this repository.
2. Ensure you have Python 3.8+ installed.
3. Install the dependencies:

```bash
pip install -r requirements.txt
```

## 💻 Usage (Internal API)

You can use the `JobFinder` class from any Python script. Here is an example:

```python
from src import JobFinder

# Define your configuration dynamically
config = {
    "scraper": {
        "sites": ["indeed", "linkedin"],
        "search_terms": ["cloud engineer aws", "devops engineer"],
        "location": "India",
        "results_wanted": 25,
        "hours_old": 24,
        "delay_between_requests": 2.0,
        "jitter": 1.5
    },
    "filter": {
        "include_title_keywords": [
            "cloud", "devops", "platform", "infrastructure", "sre"
        ],
        "exclude_title_keywords": [
            "senior", "sr", "staff", "principal", "lead", "manager", "director"
        ]
    },
    "scorer": {
        "skill_weights": {
            "aws": 5,
            "terraform": 5,
            "python": 3,
            "linux": 2
        }
    },
    "export": {
        "formats": ["csv", "json", "xlsx"],
        "output_dir": "exports",
        "filename_prefix": "job_results_test"
    }
}

# Initialize and run
finder = JobFinder(config)
df = finder.run() # Returns the final Pandas DataFrame

print(f"Processed {len(df)} relevant jobs!")
```

## 📂 Project Architecture

- `src/config.py`: Pydantic models for configuration validation.
- `src/scraper.py`: Core scraping logic using JobSpy, with integrated delays.
- `src/filter.py`: Pandas-based filtering to include/exclude roles based on title matching.
- `src/scorer.py`: Calculates a weighted `relevance_score` based on the job description.
- `src/exporter.py`: Handles directory creation and multi-format data export.
- `src/api.py`: Exposes the `JobFinder` facade class for easy consumption.