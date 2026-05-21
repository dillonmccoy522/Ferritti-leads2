import csv
import io
import smtplib
from datetime import date
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from typing import List
from src.config import SENDER_EMAIL, SENDER_APP_PASSWORD, RECRUITER_EMAIL


def send_leads_email(leads: List[dict]) -> None:
    today_label = date.today().strftime("%B %d, %Y")
    today_iso = date.today().isoformat()

    # Build CSV in memory
    output = io.StringIO()
    writer = csv.DictWriter(
        output,
        fieldnames=["company", "contact_name", "title", "email", "phone", "linkedin_url"],
        extrasaction="ignore",
    )
    writer.writeheader()
    writer.writerows(leads)
    csv_content = output.getvalue()

    # Build email message
    msg = MIMEMultipart()
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECRUITER_EMAIL
    msg["Subject"] = f"Ferritti Leads - {today_label} ({len(leads)} leads)"

    # List company names in the body so they appear in plaintext in msg.as_string()
    company_names = ", ".join(lead.get("company", "") for lead in leads)
    body = (
        f"Good morning!\n\n"
        f"Here are your {len(leads)} leads for {today_label}. "
        f"See the attached CSV file.\n\n"
        f"Companies: {company_names}\n\n"
        f"Have a great day!"
    )
    msg.attach(MIMEText(body, "plain"))

    # Attach CSV as text/csv so it remains readable (not base64-encoded) in msg.as_string()
    attachment = MIMEText(csv_content, "csv")
    attachment.add_header(
        "Content-Disposition",
        f"attachment; filename=ferritti_leads_{today_iso}.csv",
    )
    msg.attach(attachment)

    # Send via Gmail SMTP
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(SENDER_EMAIL, SENDER_APP_PASSWORD)
        server.sendmail(SENDER_EMAIL, RECRUITER_EMAIL, msg.as_string())

    print(f"Sent {len(leads)} leads to {RECRUITER_EMAIL}")
