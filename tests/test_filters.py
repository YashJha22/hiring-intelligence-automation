from core.filters import filter_jobs


def test_filter_jobs_by_keyword_and_location():
    jobs = [
        {"title": "Senior Python Engineer", "location": "Remote"},
        {"title": "Frontend React Developer", "location": "London"},
        {"title": "Python Data Engineer", "location": "India"},
    ]
    assert len(filter_jobs(jobs, keyword="python")) == 2
    assert len(filter_jobs(jobs, keyword="python", location="remote")) == 1
    assert len(filter_jobs(jobs)) == 3
