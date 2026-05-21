import time
import requests
from bs4 import BeautifulSoup
from typing import List

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}

def scrape_indeed_companies(keywords: List[str], location: str, radius: int) -> List[dict]:
    companies = []
    seen = set()

    for keyword in keywords:
        params = {"q": keyword, "l": location, "radius": radius, "limit": 50}
        try:
            resp = requests.get("https://www.indeed.com/jobs", params=params, headers=HEADERS, timeout=10)
            resp.raise_for_status()
        except Exception as e:
            print(f"Indeed request failed for '{keyword}': {e}")
            continue

        soup = BeautifulSoup(resp.text, "lxml")
        for card in soup.find_all("div", {"class": "job_seen_beacon"}):
            name_el = card.find("span", {"data-testid": "company-name"})
            loc_el = card.find("div", {"data-testid": "text-location"})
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
