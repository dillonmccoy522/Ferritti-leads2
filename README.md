# Ferritti Lead Generator

Automated daily lead generation for Ferritti Search. Runs at 7:30 AM EST Monday–Friday and emails 25 leads as a CSV attachment to the recruiter.

## What it does

1. Scrapes Indeed for Charlotte-area companies actively hiring in Finance, HR, Accounting, or Management
2. Finds company websites and public LinkedIn profiles via Google Custom Search
3. Extracts contact emails and phone numbers from company websites
4. Emails 25 leads as a CSV file to the recruiter each morning

## Setup

Add these secrets to GitHub → Settings → Secrets and variables → Actions:

| Secret | Description |
|--------|-------------|
| `GOOGLE_CSE_KEY` | Google API key |
| `GOOGLE_CSE_ID` | Custom Search Engine ID |
| `SENDER_EMAIL` | Gmail address to send from |
| `SENDER_APP_PASSWORD` | Gmail App Password (16 chars) |
| `RECRUITER_EMAIL` | Recruiter's Gmail to deliver leads |

## Running manually

```bash
pip install -r requirements.txt
cp .env.example .env  # fill in your real values
python -m src.main
```

## Schedule

GitHub Actions runs automatically at 7:30 AM EST (12:30 PM UTC) Monday–Friday. To trigger manually: Actions tab → Daily Lead Generation → Run workflow.
