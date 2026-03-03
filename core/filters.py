def filter_jobs(jobs, keyword="", location=""):
    """
    Filter jobs by keyword in title and location.
    """

    filtered = []

    for job in jobs:
        title_match = keyword.lower() in job["title"].lower() if keyword else True
        location_match = location.lower() in job["location"].lower() if location else True

        if title_match and location_match:
            filtered.append(job)

    return filtered