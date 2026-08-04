import logging
import pandas as pd
from typing import Dict, Any

from .config import JobFinderConfig
from .scraper import JobScraper
from .filter import JobFilter
from .scorer import JobScorer
from .exporter import JobExporter

# Setup basic logging for the API
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class JobFinder:
    """
    Main API class to programmatically run the job search, filtering, scoring, and exporting.
    """
    def __init__(self, config_dict: Dict[str, Any]):
        """
        Initializes the JobFinder with a configuration dictionary.
        Validates the configuration using Pydantic models.
        """
        try:
            self.config = JobFinderConfig(**config_dict)
            logger.info("Configuration loaded and validated successfully.")
        except Exception as e:
            logger.error(f"Configuration validation failed: {e}")
            raise ValueError(f"Invalid configuration: {e}")

        self.scraper = JobScraper(self.config.scraper)
        self.filter = JobFilter(self.config.filter)
        self.scorer = JobScorer(self.config.scorer)
        self.exporter = JobExporter(self.config.export)

    def run(self) -> pd.DataFrame:
        """
        Executes the full pipeline: Scrape -> Filter -> Score -> Export.
        Returns the final processed DataFrame.
        """
        logger.info("Starting Job Finder pipeline...")
        
        # 1. Scrape jobs
        jobs_df = self.scraper.run()
        if jobs_df.empty:
            logger.warning("Pipeline finished early. No jobs found.")
            return jobs_df

        # 2. Filter jobs
        filtered_df = self.filter.apply(jobs_df)
        if filtered_df.empty:
            logger.warning("Pipeline finished early. No jobs remaining after filtering.")
            return filtered_df

        # 3. Score and Sort jobs
        scored_df = self.scorer.apply(filtered_df)
        
        # 4. Export jobs
        self.exporter.export(scored_df)
        
        logger.info("Job Finder pipeline completed successfully.")
        return scored_df
