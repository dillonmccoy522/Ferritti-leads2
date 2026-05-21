from unittest.mock import patch, MagicMock
from src.scraper.google_search import find_company_website, find_linkedin_contacts

MOCK_WEBSITE_RESULT = {
    "items": [
        {"link": "https://acmefinancial.com", "title": "Acme Financial - Charlotte NC", "snippet": "Finance company"},
    ]
}

MOCK_LINKEDIN_RESULT = {
    "items": [
        {"link": "https://linkedin.com/in/sarahjohnson", "title": "Sarah Johnson - Director of Finance at Acme | LinkedIn", "snippet": "Charlotte, NC"},
        {"link": "https://linkedin.com/in/mikebrown", "title": "Mike Brown - HR Manager at Acme | LinkedIn", "snippet": "Charlotte, NC"},
    ]
}

@patch("src.scraper.google_search.build")
def test_find_company_website_returns_url(mock_build):
    mock_service = MagicMock()
    mock_build.return_value = mock_service
    mock_service.cse.return_value.list.return_value.execute.return_value = MOCK_WEBSITE_RESULT
    result = find_company_website("Acme Financial", "Charlotte NC")
    assert result == "https://acmefinancial.com"

@patch("src.scraper.google_search.build")
def test_find_company_website_returns_none_when_no_results(mock_build):
    mock_service = MagicMock()
    mock_build.return_value = mock_service
    mock_service.cse.return_value.list.return_value.execute.return_value = {"items": []}
    result = find_company_website("Unknown Co", "Charlotte NC")
    assert result is None

@patch("src.scraper.google_search.build")
def test_find_linkedin_contacts_parses_name_and_title(mock_build):
    mock_service = MagicMock()
    mock_build.return_value = mock_service
    mock_service.cse.return_value.list.return_value.execute.return_value = MOCK_LINKEDIN_RESULT
    result = find_linkedin_contacts("Acme Financial")
    assert len(result) == 2
    assert result[0]["linkedin_url"] == "https://linkedin.com/in/sarahjohnson"
    assert result[0]["name"] == "Sarah Johnson"
    assert result[0]["title"] == "Director of Finance"
