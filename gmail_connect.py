import base64
import os
from email.mime.text import MIMEText
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.exceptions import RefreshError
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.send",
]

def get_gmail_service():
    creds = Credentials.from_authorized_user_file("token.json", SCOPES) if os.path.exists("token.json") else None
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
            except RefreshError:
                creds = None
        if not creds or not creds.valid:
            creds = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES).run_local_server(port=0)
        with open("token.json", "w") as f:
            f.write(creds.to_json())
    return build("gmail", "v1", credentials=creds)

def get_top_emails(count: int = 5) -> list[dict]:
    """List the most recent emails with id, subject, and sender."""
    service = get_gmail_service()
    results = service.users().messages().list(userId="me", maxResults=count).execute()
    emails = []
    for m in results.get("messages", []):
        msg = service.users().messages().get(userId="me", id=m["id"], format="metadata", metadataHeaders=["Subject", "From"]).execute()
        headers = {h["name"]: h["value"] for h in msg["payload"]["headers"]}
        emails.append({"id": m["id"], "subject": headers.get("Subject", "(No Subject)"), "from": headers.get("From", "Unknown")})
    return emails

def _decode_body(payload: dict) -> str:
    if data := payload.get("body", {}).get("data"):
        return base64.urlsafe_b64decode(data).decode("utf-8", errors="replace")
    for part in payload.get("parts", []):
        if part.get("mimeType") == "text/plain" and (text := _decode_body(part)):
            return text
    for part in payload.get("parts", []):
        if text := _decode_body(part):
            return text
    return ""

def read_email(message_id: str) -> dict:
    """Fetch full email subject, sender, and body for a message_id."""
    service = get_gmail_service()
    msg = service.users().messages().get(userId="me", id=message_id, format="full").execute()
    headers = {h["name"]: h["value"] for h in msg["payload"]["headers"]}
    return {"id": message_id, "subject": headers.get("Subject", "(No Subject)"), "from": headers.get("From", "Unknown"), "body": _decode_body(msg["payload"])}

def send_email(to: str, subject: str, body: str) -> dict:
    """Send an email via Gmail."""
    msg = MIMEText(body)
    msg["To"], msg["Subject"] = to, subject
    raw = base64.urlsafe_b64encode(msg.as_bytes()).decode("utf-8")
    sent = get_gmail_service().users().messages().send(userId="me", body={"raw": raw}).execute()
    return {"id": sent["id"], "status": "sent"}

if __name__ == "__main__":
    emails = get_top_emails(5)
    for e in emails:
        print(f"- [{e['id']}] {e['subject']} | From: {e['from']}")
    if emails:
        first = read_email(emails[0]["id"])
        print(f"\n--- Preview: {first['subject']} ---\n{first['body'][:300]}")
