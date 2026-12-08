from jobfeed.feed import load, search, fresher_feed

JOBS = load()

def test_city_alias_and_query():
    r = search(JOBS, city="bangalore", role_contains="ANALYST")
    assert r and all(j["city"] == "Bengaluru" and "analyst" in j["title"].lower() for j in r)

def test_newest_first_and_fresher_only():
    r = search(JOBS)
    assert [j["posted_on"] for j in r] == sorted((j["posted_on"] for j in r), reverse=True)
    assert len(r) == len(fresher_feed(JOBS))

def test_fresher_only_false_returns_more():
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))
