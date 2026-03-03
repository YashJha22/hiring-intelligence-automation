import csv
from datetime import datetime


def export_to_csv(jobs, filename="jobs_output.csv"):
    """
    Remove duplicate companies and export to CSV with timestamp.
    """

    if not jobs:
        print("No jobs to export.")
        return

    # Remove duplicate companies
    unique_companies = {}

    for job in jobs:
        company = job["company"]
        if company not in unique_companies:
            unique_companies[company] = job

    cleaned_jobs = list(unique_companies.values())

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["Company", "Title", "Location", "URL", "Timestamp"])

        for job in cleaned_jobs:
            writer.writerow([
                job["company"],
                job["title"],
                job["location"],
                job["url"],
                timestamp
            ])

    print(f"\nExported {len(cleaned_jobs)} unique jobs to {filename}")