import argparse
from scraper.fetcher import fetch_jobs_page
from scraper.parser import parse_jobs
from scraper.wework_html import fetch_wework_html, parse_wework_html
from core.filters import filter_jobs
from core.exporter import export_to_csv
from core.emailer import send_email_report


def main():
    parser = argparse.ArgumentParser(description="Hiring Intelligence Automation Tool")

    parser.add_argument("--keyword", type=str, default="", help="Filter by job keyword")
    parser.add_argument("--location", type=str, default="", help="Filter by location")
    parser.add_argument("--output", type=str, default="jobs_output.csv", help="Output CSV file")

    parser.add_argument("--email", type=str, default="", help="Recipient email")
    parser.add_argument("--sender", type=str, default="", help="Sender email")
    parser.add_argument("--password", type=str, default="", help="Sender app password")

    args = parser.parse_args()

    # -------- RSS SOURCE --------
    print("Fetching RSS jobs...")
    rss_xml = fetch_jobs_page()
    rss_jobs = parse_jobs(rss_xml)
    print(f"Structured jobs extracted: {len(rss_jobs)}")

    # -------- HTML SOURCE --------
    print("Fetching HTML jobs...")
    html_content = fetch_wework_html()
    html_jobs = parse_wework_html(html_content)
    print(f"HTML jobs extracted: {len(html_jobs)}")

    # -------- MERGE --------
    all_jobs = rss_jobs + html_jobs
    print(f"Total jobs before filtering: {len(all_jobs)}")

    # -------- FILTER --------
    filtered_jobs = filter_jobs(all_jobs, args.keyword, args.location)
    print(f"Total jobs after filtering: {len(filtered_jobs)}")

    # -------- EXPORT --------
    export_to_csv(filtered_jobs, args.output)

    # -------- OPTIONAL EMAIL --------
    if args.email and args.sender and args.password:
        send_email_report(
            sender_email=args.sender,
            sender_password=args.password,
            recipient_email=args.email,
            attachment_path=args.output
        )


if __name__ == "__main__":
    main()