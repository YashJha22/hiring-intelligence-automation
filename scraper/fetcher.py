import requests


def fetch_jobs_page():
    """
    Fetch job RSS feed (no login required).
    Using WeWorkRemotely RSS feed.
    """
    url = "https://weworkremotely.com/categories/remote-programming-jobs.rss"

    response = requests.get(url)
    response.raise_for_status()

    return response.text