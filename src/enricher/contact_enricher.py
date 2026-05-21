import logging
import re
import requests
from bs4 import BeautifulSoup
from typing import Optional
from urllib.parse import urljoin

logger = logging.getLogger(__name__)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
}

EMAIL_RE = re.compile(r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}")
PHONE_RE = re.compile(r"(\(?\d{3}\)?[\s.\-]?\d{3}[\s.\-]?\d{4})")

SKIP_EMAILS = {"noreply", "info@", "support@", "hello@", "contact@", "admin@"}
CONTACT_PATHS = ["/contact", "/about", "/team", "/leadership", "/our-team", "/about-us", "/staff"]


def _fetch(url: str) -> Optional[BeautifulSoup]:
    try:
        resp = requests.get(url, headers=HEADERS, timeout=8)
        if resp.status_code == 200:
            return BeautifulSoup(resp.text, "lxml")
    except Exception as exc:
        logger.debug("Failed to fetch %s: %s", url, exc)
    return None


def enrich_contact(website_url: str) -> dict:
    pages_to_try = [urljoin(website_url, p) for p in CONTACT_PATHS] + [website_url]
    result = {}

    for url in pages_to_try:
        soup = _fetch(url)
        if not soup:
            continue
        text = soup.get_text(" ", strip=True)

        emails = [e for e in EMAIL_RE.findall(text) if not any(s in e.lower() for s in SKIP_EMAILS)]
        phones = PHONE_RE.findall(text)

        if emails:
            result["email"] = emails[0]
        if phones:
            result["phone"] = phones[0]

        if result:
            break

    return result
