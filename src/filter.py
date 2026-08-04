import re
import logging
import pandas as pd
from .config import FilterConfig

logger = logging.getLogger(__name__)

class JobFilter:
    def __init__(self, config: FilterConfig):
        self.config = config
        
        # Compile regex patterns for better performance
        # Ensure we have non-empty patterns
        include_pattern_str = r"\b(" + "|".join(self.config.include_title_keywords) + r")\b" if self.config.include_title_keywords else r""
        exclude_pattern_str = r"\b(" + "|".join(self.config.exclude_title_keywords) + r")\b" if self.config.exclude_title_keywords else r""
        
        self.include_regex = re.compile(include_pattern_str, re.IGNORECASE) if self.config.include_title_keywords else None
        self.exclude_regex = re.compile(exclude_pattern_str, re.IGNORECASE) if self.config.exclude_title_keywords else None

    def apply(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Applies include and exclude filters to the DataFrame's 'title' column.
        """
        if df.empty or "title" not in df.columns:
            logger.warning("Empty DataFrame or missing 'title' column; skipping filtering.")
            return df

        before_count = len(df)
        
        # Apply include filter
        if self.include_regex:
            df = df[df["title"].apply(lambda t: bool(self.include_regex.search(str(t))))]
            
        # Apply exclude filter
        if self.exclude_regex:
            df = df[~df["title"].apply(lambda t: bool(self.exclude_regex.search(str(t))))]

        after_count = len(df)
        logger.info(f"Filtering complete: {before_count} total -> {after_count} relevant roles (excluded {before_count - after_count})")
        
        return df.copy()
