import logging
from typing import Optional, List
from googleapiclient.discovery import build
from src.config import GOOGLE_CSE_KEY, GOOGLE_CSE_ID

log = logging.getLogger(__name__)


def _cse_search(query: str, num: int = 5) -> list:
    try:
        service = build("customsearch", "v1", developerKey=GOOGLE_CSE_KEY)
        result = service.cse().list(q=query, cx=GOOGLE_CSE_ID, num=num).execute()
        return result.get("items", [])
    except Exception as e:
        log.warning("Google CSE error for '%s': %s", query, e)
        return []


def find_company_website(company: str, location: str) -> Optional[str]:
    query = f'"{company}" {location} official website'
    items = _cse_search(query, num=5)
    for item in items:
        url = item.get("link", "")
        if not any(skip in url for skip in ["linkedin.com", "indeed.com", "glassdoor.com", "facebook.com"]):
            return url
    return None


def find_companies_by_industry(keywords: List[str], location: str) -> List[dict]:
    companies = []
    seen = set()
    for keyword in keywords:
        query = f'{keyword} company "{location}"'
        items = _cse_search(query, num=10)
        for item in items:
            url = item.get("link", "")
            if any(skip in url for skip in ["indeed.com", "linkedin.com", "glassdoor.com", "ziprecruiter.com", "monster.com", "facebook.com"]):
                continue
            title = item.get("title", "")
            name = title.split(" - ")[0].split(" | ")[0].strip()
            if name and name not in seen:
                seen.add(name)
                companies.append({"company": name, "location": location, "source": "google"})
    return companies


def find_linkedin_contacts(company: str) -> List[dict]:
    query = f'site:linkedin.com/in "{company}" Charlotte (HR OR Finance OR Accounting OR Controller OR CFO OR "Human Resources")'
    items = _cse_search(query, num=5)
    contacts = []
    for item in items:
        url = item.get("link", "")
        if "linkedin.com/in/" not in url:
            continue
        name, title = _parse_linkedin_title(item.get("title", ""))
        contacts.append({"linkedin_url": url, "name": name, "title": title})
    return contacts


def _parse_linkedin_title(raw: str) -> tuple:
    raw = raw.replace("| LinkedIn", "").strip()
    if " - " in raw:
        parts = raw.split(" - ", 1)
        name = parts[0].strip()
        role_part = parts[1]
        title = role_part.split(" at ")[0].strip() if " at " in role_part else role_part.strip()
    else:
        name, title = raw, ""
    return name, title
