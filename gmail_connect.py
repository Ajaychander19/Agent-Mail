import os
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

def get_gmail_service():
    creds = Credentials.from_authorized_user_file("token.json", SCOPES) if os.path.exists("token.json") else None
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            creds = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES).run_local_server(port=0)
        with open("token.json", "w") as f:
            f.write(creds.to_json())
    return build("gmail", "v1", credentials=creds)

def get_top_emails(count: int = 5) -> list[dict]:
    service = get_gmail_service()
    results = service.users().messages().list(userId="me", maxResults=count).execute()
    emails = []
    for m in results.get("messages", []):
        msg = service.users().messages().get(userId="me", id=m["id"], format="metadata", metadataHeaders=["Subject", "From"]).execute()
        headers = {h["name"]: h["value"] for h in msg["payload"]["headers"]}
        emails.append({"subject": headers.get("Subject", "(No Subject)"), "from": headers.get("From", "Unknown")})
    return emails

if __name__ == "__main__":
    for e in get_top_emails(5):
        print(f"- {e['subject']} | From: {e['from']}")
