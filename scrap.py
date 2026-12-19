import time
from jobspy import scrape_jobs
import pandas as pd

search_terms = [
    "Software Engineer Trainee",
    "AI ML Intern",
    "Junior Data Analyst",
    "Junior Cloud DevOps Engineer",
    "NLP Intern",
    "Graduate Engineer Trainee",
    "Junior Embedded Developer",
    "Design Engineer Trainee",

]

locations = ["Mumbai, India", "Pune, India", "India"]

all_dfs = []
for term in search_terms:
  for loc in locations:
    print(f"Scraping: '{term}' in {loc}...")
    try:
      df = scrape_jobs(
          site_name=["indeed", "naukri"],
          search_term=term,
          location=loc,
          results_wanted=40,
          country_indeed="India",
          fetch_description=True,
      )
      if not df.empty:
        df["search_term"] = term
        all_dfs.append(df)
    except Exception as e:
      print(f"Skipped ({term} / {loc}): {e}")
    time.sleep(3)  # Polite delay to avoid rate limits

if all_dfs:
  combined = pd.concat(all_dfs, ignore_index=True)
  combined = combined.drop_duplicates(subset=["job_url"])
  combined.to_csv("NewScrappedjobs.csv", index=False)
  print(f"Done! Saved {len(combined)} unique jobs to all_entry_level_jobs.csv")
else:
  print("No jobs fetched.")