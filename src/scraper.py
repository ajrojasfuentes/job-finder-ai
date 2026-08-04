import time
import random
import logging
import pandas as pd
from typing import List, Optional
from jobspy import scrape_jobs
from .config import ScraperConfig

logger = logging.getLogger(__name__)

class JobScraper:
    def __init__(self, config: ScraperConfig):
        self.config = config

    def _sleep_with_jitter(self):
        """Sleeps for a configured delay plus some random jitter to prevent rate limiting."""
        delay = self.config.delay_between_requests + random.uniform(0, self.config.jitter)
        logger.debug(f"Sleeping for {delay:.2f} seconds...")
        time.sleep(delay)

    def run(self) -> pd.DataFrame:
        """
        Runs the scraper for all search terms.
        Returns a deduplicated pandas DataFrame of all found jobs.
        """
        all_jobs_dfs = []

        for term in self.config.search_terms:
            logger.info(f"Searching for: '{term}'")
            try:
                # Add delay before each search (except maybe the first, but doing it always is safer)
                self._sleep_with_jitter()
                
                # We can also add proxies to scrape_jobs if supported and provided
                scrape_kwargs = {
                    "site_name": self.config.sites,
                    "search_term": term,
                    "location": self.config.location,
                    "results_wanted": self.config.results_wanted,
                    "hours_old": self.config.hours_old,
                    "country_indeed": self.config.country_indeed,
                    "description_format": "markdown",
                    "google_search_term": f"{term} jobs {self.config.location}",
                }
                
                if self.config.proxies:
                    scrape_kwargs["proxies"] = self.config.proxies

                jobs_df = scrape_jobs(**scrape_kwargs)
                
                logger.info(f"Found {len(jobs_df)} jobs for '{term}'")
                if not jobs_df.empty:
                    all_jobs_dfs.append(jobs_df)
                    
            except Exception as e:
                logger.error(f"Error searching for '{term}': {e}")
                # We continue to the next term instead of failing completely
                continue

        if not all_jobs_dfs:
            logger.warning("No jobs found across all search terms.")
            return pd.DataFrame()

        # Combine all dataframes
        combined_df = pd.concat(all_jobs_dfs, ignore_index=True)
        
        # Deduplicate based on job URL
        before_dedup = len(combined_df)
        if "job_url" in combined_df.columns:
            combined_df = combined_df.drop_duplicates(subset=["job_url"], keep="first")
        
        logger.info(f"Combined jobs: {before_dedup} total -> {len(combined_df)} unique")
        return combined_df
