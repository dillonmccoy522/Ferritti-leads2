import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_CSE_KEY = os.environ["GOOGLE_CSE_KEY"]
GOOGLE_CSE_ID = os.environ["GOOGLE_CSE_ID"]
SENDER_EMAIL = os.environ["SENDER_EMAIL"]
SENDER_APP_PASSWORD = os.environ["SENDER_APP_PASSWORD"]
RECRUITER_EMAIL = os.environ["RECRUITER_EMAIL"]

INDEED_LOCATION = "Charlotte, NC"
INDEED_RADIUS = 25

INDUSTRY_KEYWORDS = [
    "finance director",
    "accounting manager",
    "HR manager",
    "human resources director",
    "CFO",
    "controller",
    "VP finance",
    "talent acquisition manager",
]

TARGET_TITLES = [
    "HR Manager", "Human Resources Manager", "HR Director",
    "Finance Manager", "Finance Director", "Controller",
    "Accounting Manager", "CFO", "VP Finance",
    "Director of HR", "VP of HR", "Talent Acquisition",
]

LEADS_PER_DAY = 25
