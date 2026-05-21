import responses
from src.scraper.indeed_scraper import scrape_indeed_companies

MOCK_URL = "https://www.indeed.com/jobs"

SAMPLE_HTML = """
<html><body>
<div class="job_seen_beacon">
    <span data-testid="company-name">Acme Financial</span>
    <div data-testid="text-location">Charlotte, NC</div>
</div>
<div class="job_seen_beacon">
    <span data-testid="company-name">Charlotte HR Group</span>
    <div data-testid="text-location">Huntersville, NC</div>
</div>
<div class="job_seen_beacon">
    <span data-testid="company-name">Acme Financial</span>
    <div data-testid="text-location">Charlotte, NC</div>
</div>
</body></html>
"""

@responses.activate
def test_returns_unique_companies():
    responses.add(responses.GET, MOCK_URL, body=SAMPLE_HTML, status=200)
    result = scrape_indeed_companies(["finance director"], "Charlotte, NC", 25)
    names = [c["company"] for c in result]
    assert "Acme Financial" in names
    assert "Charlotte HR Group" in names
    assert names.count("Acme Financial") == 1

@responses.activate
def test_returns_company_location_and_source():
    responses.add(responses.GET, MOCK_URL, body=SAMPLE_HTML, status=200)
    result = scrape_indeed_companies(["finance director"], "Charlotte, NC", 25)
    acme = next(c for c in result if c["company"] == "Acme Financial")
    assert acme["location"] == "Charlotte, NC"
    assert acme["source"] == "indeed"

@responses.activate
def test_handles_request_failure_gracefully():
    responses.add(responses.GET, MOCK_URL, status=403)
    result = scrape_indeed_companies(["finance director"], "Charlotte, NC", 25)
    assert result == []
