import re
import logging
import pandas as pd
from .config import ScorerConfig

logger = logging.getLogger(__name__)

class JobScorer:
    def __init__(self, config: ScorerConfig):
        self.config = config
        
        # Compile a regex for each skill to search efficiently in descriptions
        self.skill_regexes = {}
        for skill, weight in self.config.skill_weights.items():
            # Escape the skill to be safe, then make it a word boundary match
            pattern = r"\b(" + re.escape(skill) + r")\b"
            self.skill_regexes[skill] = {
                "regex": re.compile(pattern, re.IGNORECASE),
                "weight": weight
            }

    def _calculate_score(self, description: str) -> int:
        """Calculates the score based on skill occurrences in the description."""
        if pd.isna(description) or not isinstance(description, str):
            return 0
            
        score = 0
        # If we want to count occurrences instead of just presence, we can use len(findall)
        # But usually just presence of a skill in a JD is what matters most
        for skill, data in self.skill_regexes.items():
            if data["regex"].search(description):
                score += data["weight"]
        
        return score

    def apply(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Calculates the relevance_score for each job and sorts the dataframe.
        """
        if df.empty or "description" not in df.columns:
            logger.warning("Empty DataFrame or missing 'description' column; skipping scoring.")
            # Ensure relevance_score exists even if empty
            if not df.empty:
                df["relevance_score"] = 0
            return df
            
        # Apply score calculation
        df["relevance_score"] = df["description"].apply(self._calculate_score)
        
        # Sort by relevance_score descending, then date_posted descending
        if "date_posted" in df.columns:
            df = df.sort_values(
                by=["relevance_score", "date_posted"],
                ascending=[False, False],
                na_position="last"
            )
        else:
            df = df.sort_values(by=["relevance_score"], ascending=False)
            
        return df.copy()
