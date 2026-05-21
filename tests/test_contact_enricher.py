import responses
from src.enricher.contact_enricher import enrich_contact

SAMPLE_HTML_WITH_CONTACTS = """
<html><body>
<div class="team-member">
    <h3>Sarah Johnson</h3>
    <p>Director of Finance</p>
    <p>sarah.johnson@acmefinancial.com</p>
    <p>(704) 555-0123</p>
</div>
</body></html>
"""

SAMPLE_HTML_NO_CONTACTS = "<html><body><p>Welcome to our company.</p></body></html>"

@responses.activate
def test_extracts_email_from_contact_page():
    responses.add(responses.GET, "https://acmefinancial.com/contact", body=SAMPLE_HTML_WITH_CONTACTS, status=200)
    result = enrich_contact("https://acmefinancial.com")
    assert result["email"] == "sarah.johnson@acmefinancial.com"

@responses.activate
def test_extracts_phone_from_contact_page():
    responses.add(responses.GET, "https://acmefinancial.com/contact", body=SAMPLE_HTML_WITH_CONTACTS, status=200)
    result = enrich_contact("https://acmefinancial.com")
    assert result["phone"] == "(704) 555-0123"

@responses.activate
def test_returns_empty_dict_when_no_contacts_on_any_page():
    contact_pages = ["/contact", "/about", "/team", "/leadership", "/our-team", "/about-us", "/staff"]
    for page in contact_pages:
        responses.add(responses.GET, f"https://nocontact.com{page}", body=SAMPLE_HTML_NO_CONTACTS, status=200)
    responses.add(responses.GET, "https://nocontact.com", body=SAMPLE_HTML_NO_CONTACTS, status=200)
    result = enrich_contact("https://nocontact.com")
    assert result.get("email") is None
    assert result.get("phone") is None
