import requests
from bs4 import BeautifulSoup


def fetch_wework_html():
    url = "https://weworkremotely.com/remote-jobs"

    response = requests.get(
        url,
        headers={"User-Agent": "Mozilla/5.0"}
    )
    response.raise_for_status()

    return response.text


def parse_wework_html(html):
    soup = BeautifulSoup(html, "html.parser")

    jobs = []

    job_sections = soup.find_all("section", class_="jobs")

    for section in job_sections:
        job_posts = section.find_all("li")

        for post in job_posts:
            anchor = post.find("a", href=True)
            if not anchor:
                continue

            link = "https://weworkremotely.com" + anchor["href"]

            company = post.find("span", class_="company")
            title = post.find("span", class_="title")
            region = post.find("span", class_="region")

            job = {
                "company": company.text.strip() if company else "Unknown",
                "title": title.text.strip() if title else "Unknown",
                "location": region.text.strip() if region else "Remote",
                "url": link
            }

            jobs.append(job)

    print(f"HTML jobs extracted: {len(jobs)}")

    return jobs