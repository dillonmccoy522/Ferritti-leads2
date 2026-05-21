import os

# Set fake env vars before any module imports touch os.environ
os.environ.setdefault("GOOGLE_CSE_KEY", "test-api-key")
os.environ.setdefault("GOOGLE_CSE_ID", "test-cx-id")
os.environ.setdefault("SENDER_EMAIL", "sender@gmail.com")
os.environ.setdefault("SENDER_APP_PASSWORD", "test-app-password")
os.environ.setdefault("RECRUITER_EMAIL", "recruiter@gmail.com")

import pytest

@pytest.fixture
def sample_indeed_html():
    return """
    <html><body>
    <div class="job_seen_beacon">
        <span data-testid="company-name">Acme Financial Group</span>
        <div data-testid="text-location">Charlotte, NC</div>
    </div>
    <div class="job_seen_beacon">
        <span data-testid="company-name">Charlotte HR Solutions</span>
        <div data-testid="text-location">Huntersville, NC</div>
    </div>
    <div class="job_seen_beacon">
        <span data-testid="company-name">Acme Financial Group</span>
        <div data-testid="text-location">Charlotte, NC</div>
    </div>
    </body></html>
    """
