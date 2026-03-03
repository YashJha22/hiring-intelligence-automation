from bs4 import BeautifulSoup


def parse_jobs(xml_data):
    """
    Parse RSS XML and extract structured job data.
    """

    soup = BeautifulSoup(xml_data, "xml")
    items = soup.find_all("item")

    jobs = []

    for item in items:
        title = item.title.text if item.title else ""
        link = item.link.text if item.link else ""

        # Company name is usually first part before colon
        if ":" in title:
            company, role = title.split(":", 1)
        else:
            company = "Unknown"
            role = title

        job = {
            "company": company.strip(),
            "title": title.strip(),
            "location": "Remote",  # RSS feed doesn't always include location
            "url": link.strip()
        }

        jobs.append(job)

    print(f"Structured jobs extracted: {len(jobs)}")

    return jobs