from unittest.mock import patch, MagicMock
from src.exporter.email_sender import send_leads_email

SAMPLE_LEADS = [
    {
        "company": "Acme Financial",
        "contact_name": "Sarah Johnson",
        "title": "Director of Finance",
        "email": "sarah@acme.com",
        "phone": "(704) 555-0123",
        "linkedin_url": "https://linkedin.com/in/sarahjohnson",
    }
]

@patch("src.exporter.email_sender.smtplib.SMTP_SSL")
def test_sends_email_via_smtp(mock_smtp_class):
    mock_server = MagicMock()
    mock_smtp_class.return_value.__enter__.return_value = mock_server
    send_leads_email(SAMPLE_LEADS)
    mock_server.login.assert_called_once()
    mock_server.sendmail.assert_called_once()

@patch("src.exporter.email_sender.smtplib.SMTP_SSL")
def test_email_contains_lead_company_name(mock_smtp_class):
    mock_server = MagicMock()
    mock_smtp_class.return_value.__enter__.return_value = mock_server
    send_leads_email(SAMPLE_LEADS)
    email_content = mock_server.sendmail.call_args[0][2]
    assert "Acme Financial" in email_content

@patch("src.exporter.email_sender.smtplib.SMTP_SSL")
def test_email_contains_lead_count_in_subject(mock_smtp_class):
    mock_server = MagicMock()
    mock_smtp_class.return_value.__enter__.return_value = mock_server
    send_leads_email(SAMPLE_LEADS)
    email_content = mock_server.sendmail.call_args[0][2]
    assert "1 lead" in email_content.lower() or "1)" in email_content
