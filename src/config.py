from typing import List, Dict, Optional
from pydantic import BaseModel, Field

class ScraperConfig(BaseModel):
    sites: List[str] = Field(default=["indeed", "linkedin", "google"], description="Job boards to scrape")
    search_terms: List[str] = Field(..., description="List of job titles/terms to search for")
    location: str = Field(default="India", description="Location to search in")
    results_wanted: int = Field(default=25, description="Number of results per search term")
    hours_old: int = Field(default=24, description="Filter jobs by how recent they are in hours")
    country_indeed: str = Field(default="India", description="Country for Indeed searches")
    proxies: Optional[List[str]] = Field(default=None, description="Optional list of proxy strings")
    delay_between_requests: float = Field(default=2.0, description="Base delay between requests in seconds")
    jitter: float = Field(default=1.0, description="Random jitter to add to delay")

class FilterConfig(BaseModel):
    include_title_keywords: List[str] = Field(default_factory=list, description="Keywords that must be in the title")
    exclude_title_keywords: List[str] = Field(default_factory=list, description="Keywords to exclude from the title")

class ScorerConfig(BaseModel):
    skill_weights: Dict[str, int] = Field(..., description="Dictionary of skills and their relevance weight")

class ExportConfig(BaseModel):
    formats: List[str] = Field(default=["csv"], description="List of formats to export: 'csv', 'json', 'xlsx'")
    output_dir: str = Field(default="exports", description="Directory to save exported files")
    filename_prefix: str = Field(default="jobs", description="Prefix for the output files")

class JobFinderConfig(BaseModel):
    scraper: ScraperConfig
    filter: FilterConfig
    scorer: ScorerConfig
    export: ExportConfig
