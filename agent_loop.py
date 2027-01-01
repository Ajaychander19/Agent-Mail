from dotenv import load_dotenv
from google import genai
from google.genai import types
from gmail_connect import get_top_emails, read_email, send_email

load_dotenv()
TOOLS = {"get_top_emails": get_top_emails, "read_email": read_email, "send_email": send_email}
CONFIRM_TOOLS = {"send_email"}

def run_agent(prompt: str, max_steps: int = 5, model: str = "gemini-2.5-flash") -> str:
    client = genai.Client()
    config = types.GenerateContentConfig(tools=list(TOOLS.values()), automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True))
    contents = [types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
    for step in range(1, max_steps + 1):
        resp = client.models.generate_content(model=model, contents=contents, config=config)  # Think
        contents.append(resp.candidates[0].content)
        if not resp.function_calls:
            return resp.text or ""
        parts = []
        for call in resp.function_calls:  # Act
            print(f"[Step {step}] Act: {call.name}({call.args})")
            if call.name in CONFIRM_TOOLS and input(f"Approve {call.name}({call.args})? [y/N]: ").strip().lower() != "y":
                result = {"status": "cancelled_by_user"}
            else:
                result = TOOLS[call.name](**(call.args or {}))
            parts.append(types.Part.from_function_response(name=call.name, response={"result": result}))
        contents.append(types.Content(role="user", parts=parts))  # Observe
    return "Max steps reached."

if __name__ == "__main__":
    print(run_agent("Find my latest email and summarize what it says in 2 sentences."))
