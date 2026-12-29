from dotenv import load_dotenv
from google import genai
from gmail_connect import get_top_emails, read_email

load_dotenv()

def ask_gemini(prompt: str, model: str = "gemini-2.5-flash") -> str:
    client = genai.Client()
    return client.models.generate_content(model=model, contents=prompt).text

if __name__ == "__main__":
    top = read_email(get_top_emails(1)[0]["id"])
    prompt = f"Summarize this email in 2 short lines:\nSubject: {top['subject']}\nFrom: {top['from']}\n\n{top['body'][:2000]}"
    print(ask_gemini(prompt))
