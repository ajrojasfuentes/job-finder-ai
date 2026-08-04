import os
import csv
import logging
import pandas as pd
from .config import ExportConfig

logger = logging.getLogger(__name__)

class JobExporter:
    def __init__(self, config: ExportConfig):
        self.config = config
        
        # Ensure output directory exists
        if self.config.formats:
            os.makedirs(self.config.output_dir, exist_ok=True)
            
    def _get_export_columns(self, df: pd.DataFrame) -> list:
        """Returns the list of columns to export, ensuring they exist in the DataFrame."""
        # Desired columns in order
        desired_columns = [
            "site", "title", "company", "location", "date_posted", 
            "job_type", "is_remote", "job_level", "relevance_score", 
            "job_url", "company_url", "description"
        ]
        return [col for col in desired_columns if col in df.columns]

    def export(self, df: pd.DataFrame) -> None:
        """Exports the DataFrame to the configured formats."""
        if df.empty:
            logger.warning("DataFrame is empty; skipping export.")
            return

        export_cols = self._get_export_columns(df)
        export_df = df[export_cols].copy()
        
        base_path = os.path.join(self.config.output_dir, self.config.filename_prefix)

        for fmt in self.config.formats:
            fmt = fmt.lower().strip()
            file_path = f"{base_path}.{fmt}"
            
            try:
                if fmt == "csv":
                    export_df.to_csv(
                        file_path, 
                        quoting=csv.QUOTE_NONNUMERIC,
                        escapechar="\\",
                        index=False
                    )
                    logger.info(f"Exported to {file_path}")
                elif fmt == "xlsx":
                    # Remove timezone info for Excel export compatibility
                    if "date_posted" in export_df.columns:
                        export_df["date_posted"] = pd.to_datetime(export_df["date_posted"]).dt.tz_localize(None)
                    export_df.to_excel(file_path, index=False)
                    logger.info(f"Exported to {file_path}")
                elif fmt == "json":
                    export_df.to_json(file_path, orient="records", indent=4, force_ascii=False)
                    logger.info(f"Exported to {file_path}")
                else:
                    logger.warning(f"Unsupported export format: {fmt}")
            except Exception as e:
                logger.error(f"Failed to export to {fmt}: {e}")
