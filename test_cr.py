from src import JobFinder

config = {
    "scraper": {
        "sites": ["indeed", "linkedin", "google"],
        "search_terms": ["developer", "software engineer", "desarrollador"],
        "location": "Costa Rica",
        "results_wanted": 15, # Total 15 * 3 = 45 per site -> likely to get > 30 unique
        "hours_old": 72, # Looking 3 days back to ensure enough results
        "country_indeed": "Costa Rica",
        "delay_between_requests": 3.0,
        "jitter": 2.0
    },
    "filter": {
        "include_title_keywords": [
            "developer", "software", "engineer", "desarrollador", "programador", "backend", "frontend", "fullstack"
        ],
        "exclude_title_keywords": [
            "manager", "director", "architect", "lead", "gerente", "jefe", "vp"
        ]
    },
    "scorer": {
        "skill_weights": {
            "python": 3,
            "javascript": 2,
            "typescript": 2,
            "react": 3,
            "node": 2,
            "sql": 1,
            "aws": 2,
            "azure": 2
        }
    },
    "export": {
        "formats": ["csv"],
        "output_dir": "exports",
        "filename_prefix": "jobs_costa_rica"
    }
}

if __name__ == "__main__":
    print("Iniciando Job Finder API para Costa Rica...")
    finder = JobFinder(config)
    
    final_df = finder.run()
    
    print(f"\nSe encontraron y procesaron {len(final_df)} trabajos.")
    
    if not final_df.empty:
        # Analisis basico
        print("\n--- ANALISIS BASICO ---")
        
        # Desglose por sitio
        if "site" in final_df.columns:
            print("\nDesglose por plataforma:")
            print(final_df["site"].value_counts().to_string())
            
        # Top empleadores
        if "company" in final_df.columns:
            print("\nTop 5 empleadores:")
            print(final_df["company"].value_counts().head(5).to_string())
            
        # Modalidad
        if "is_remote" in final_df.columns:
            print("\nTrabajos remotos vs presenciales:")
            print(final_df["is_remote"].value_counts(dropna=False).to_string())
            
        print("\nTop 5 Mejores Resultados (Score):")
        cols = ["title", "company", "relevance_score", "site"]
        print(final_df[[c for c in cols if c in final_df.columns]].head(5).to_string(index=False))
