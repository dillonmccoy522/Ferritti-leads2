import logging
import time
import requests
from bs4 import BeautifulSoup
from typing import List

log = logging.getLogger(__name__)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}

# Indeed DOM selectors — these may break if Indeed updates their page structure.
# If scraping stops returning results, inspect the live page and update these selectors.
_CARD_CLASS = "job_seen_beacon"
_COMPANY_SELECTOR = {"data-testid": "company-name"}
_LOCATION_SELECTOR = {"data-testid": "text-location"}

def scrape_indeed_companies(keywords: List[str], location: str, radius: int) -> List[dict]:
    companies = []
    seen = set()

    for keyword in keywords:
        params = {"q": keyword, "l": location, "radius": radius, "limit": 50}
        try:
            resp = requests.get("https://www.indeed.com/jobs", params=params, headers=HEADERS, timeout=10)
            resp.raise_for_status()
        except Exception as e:
            log.warning("Indeed request failed for '%s': %s", keyword, e)
            continue

        soup = BeautifulSoup(resp.text, "lxml")
        for card in soup.find_all("div", {"class": _CARD_CLASS}):
            name_el = card.find("span", _COMPANY_SELECTOR)
            loc_el = card.find("div", _LOCATION_SELECTOR)
            if not name_el:
                continue
            name = name_el.get_text(strip=True)
            if name in seen:
                continue
            seen.add(name)
            companies.append({
                "company": name,
                "location": loc_el.get_text(strip=True) if loc_el else "",
                "source": "indeed",
            })

        time.sleep(2)

    return companies
