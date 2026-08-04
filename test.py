from src import JobFinder

# Example Configuration
config = {
    "scraper": {
        "sites": ["indeed", "linkedin"],
        "search_terms": ["cloud engineer aws", "devops engineer"],
        "location": "India",
        "results_wanted": 5, # Low amount for testing
        "hours_old": 24,
        "delay_between_requests": 2.0,
        "jitter": 1.5
    },
    "filter": {
        "include_title_keywords": [
            "cloud", "devops", "platform", "infrastructure", "sre"
        ],
        "exclude_title_keywords": [
            "senior", "sr", "staff", "principal", "lead", "manager",
            "director", "architect", "intern"
        ]
    },
    "scorer": {
        "skill_weights": {
            "aws": 5,
            "ec2": 2,
            "s3": 2,
            "lambda": 3,
            "kubernetes": 4,
            "k8s": 4,
            "docker": 3,
            "terraform": 5,
            "python": 3,
            "linux": 2,
            "jenkins": 3,
            "datadog": 2
        }
    },
    "export": {
        "formats": ["csv", "json", "xlsx"],
        "output_dir": "exports",
        "filename_prefix": "job_results_test"
    }
}

if __name__ == "__main__":
    print("Initializing Job Finder API...")
    finder = JobFinder(config)
    
    print("Running Pipeline...")
    final_df = finder.run()
    
    print("\nPipeline Execution Finished.")
    print(f"Total jobs found and processed: {len(final_df)}")
    if not final_df.empty:
        print("\nTop 5 Results:")
        cols = ["title", "company", "relevance_score", "date_posted"]
        print(final_df[[c for c in cols if c in final_df.columns]].head(5).to_string(index=False))
