from dotenv import load_dotenv
from google import genai
from google.genai import types
from gmail_connect import get_top_emails, read_email

load_dotenv()

def ask_with_tools(prompt: str, model: str = "gemini-2.5-flash"):
    client = genai.Client()
    config = types.GenerateContentConfig(
        tools=[get_top_emails, read_email],
        automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
    )
    return client.models.generate_content(model=model, contents=prompt, config=config)

if __name__ == "__main__":
    resp = ask_with_tools("List my latest 3 emails.")
    for call in resp.function_calls or []:
        print(f"Tool chosen: {call.name}({call.args})")
