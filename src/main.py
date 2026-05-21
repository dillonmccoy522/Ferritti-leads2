import time
from src.config import INDUSTRY_KEYWORDS, INDEED_LOCATION, INDEED_RADIUS, LEADS_PER_DAY
from src.scraper.indeed_scraper import scrape_indeed_companies
from src.scraper.google_search import find_company_website, find_linkedin_contacts, find_companies_by_industry
from src.enricher.contact_enricher import enrich_contact
from src.exporter.email_sender import send_leads_email

def build_leads() -> list:
    print("Scraping Indeed for companies...")
    companies = scrape_indeed_companies(INDUSTRY_KEYWORDS[:4], INDEED_LOCATION, INDEED_RADIUS)
    print(f"  Found {len(companies)} companies from Indeed")

    if not companies:
        print("  Indeed blocked — falling back to Google Custom Search...")
        companies = find_companies_by_industry(INDUSTRY_KEYWORDS[:4], INDEED_LOCATION)
        print(f"  Found {len(companies)} companies from Google")

    leads = []
    for company in companies:
        if len(leads) >= LEADS_PER_DAY:
            break

        name = company["company"]
        print(f"  Enriching: {name}")

        website = find_company_website(name, "Charlotte NC")
        time.sleep(1)
        linkedin_contacts = find_linkedin_contacts(name)
        time.sleep(1)

        contact_data = enrich_contact(website) if website else {}

        contact_name, title, linkedin_url = "", "", ""
        if linkedin_contacts:
            top = linkedin_contacts[0]
            contact_name = top.get("name", "")
            title = top.get("title", "")
            linkedin_url = top.get("linkedin_url", "")

        leads.append({
            "company": name,
            "contact_name": contact_name,
            "title": title,
            "email": contact_data.get("email", ""),
            "phone": contact_data.get("phone", ""),
            "linkedin_url": linkedin_url,
        })

    return leads[:LEADS_PER_DAY]

def main():
    print("Starting Ferritti lead generation...")
    leads = build_leads()
    if not leads:
        print("No leads found today — skipping email.")
        return
    print(f"Emailing {len(leads)} leads...")
    send_leads_email(leads)
    print("Done!")

if __name__ == "__main__":
    main()
