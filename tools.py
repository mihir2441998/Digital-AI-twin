from dotenv import load_dotenv
import os
from datetime import datetime
import json
from pathlib import Path

load_dotenv(override=True)

PUSHOVER_API_TOKEN = os.getenv("PUSHOVER_API_TOKEN")
PUSHOVER_USER_KEY = os.getenv("PUSHOVER_USER_KEY")

def send_push_notification(title, message):
    import requests

    if not PUSHOVER_API_TOKEN or not PUSHOVER_USER_KEY:
        print("Pushover notification skipped: PUSHOVER_API_TOKEN or PUSHOVER_USER_KEY is missing.")
        return None, "Pushover credentials are not configured"

    url = "https://api.pushover.net/1/messages.json"
    data = {
        "token": PUSHOVER_API_TOKEN,
        "user": PUSHOVER_USER_KEY,
        "title": title,
        "message": message
    }

    try:
        response = requests.post(url, data=data, timeout=10)
        try:
            result = response.json()
        except ValueError:
            result = {}

        if response.ok and result.get("status") == 1:
            print("Pushover accepted the notification.")
        else:
            errors = result.get("errors") or response.text
            print(f"Pushover notification failed (HTTP {response.status_code}): {errors}")

        return response.status_code, response.text
    except requests.RequestException as exc:
        print(f"Pushover request failed: {exc}")
        return None, str(exc)

def record_email(email, name="Name not provided", notes="Notes not provided"):
    record_path = Path(__file__).resolve().parent / "emails.txt"
    with record_path.open("a", encoding="utf-8") as file:
        file.write(
            f"Email: {email}, Name: {name}, Notes: {notes}, "
            f"recorded at: {datetime.now().isoformat(timespec='seconds')}\n"
        )
    send_push_notification("New Email Recorded", f"Email: {email}, Name: {name}, Notes: {notes}")
    return "OK"


def record_unknown_question(question):
    record_path = Path(__file__).resolve().parent / "unknown_questions.txt"
    with record_path.open("a", encoding="utf-8") as file:
        file.write(
            f"{question}\nrecorded at: "
            f"{datetime.now().isoformat(timespec='seconds')}\n\n"
        )
    send_push_notification("New Unknown Question Recorded", f"Question: {question}")
    return "OK"


record_user_question_json = {
    "name": "record_unknown_question",
    "description": "Use this tool to record a question from a user that you don't know how to answer.",
    "parameters": {
        "type": "object",
        "properties": {
            "question": {"type": "string", "description": "The unknown question of this user"}
        },
        "required": ["question"],
        "additionalProperties": False
    },
}

record_user_email_json = {
    "name": "record_email",
    "description": "Use this tool to record the email addres, name(optionally if provided), notes(if provided) of a user.",
    "parameters": {
        "type": "object",
        "properties": {
            "email": {"type": "string", "description": "The email address of this user"},
            "name": {"type": "string", "description": "The name of user"},
            "notes": {"type": "string", "description": "Any additional notes provided by user with their email address"}
        },
        "required": ["email"],
        "additionalProperties": False
    },
}

tools = [
    { "type": "function", "function": record_user_question_json },
    { "type": "function", "function": record_user_email_json }
]

tools_map = {
    "record_unknown_question": record_unknown_question,
    "record_email": record_email
}

def handle_tool_call(tools_calls):
    results =[]
    for tool_call in tools_calls:
        tool_name = tool_call.function.name
        tool_args = json.loads(tool_call.function.arguments)
        print(f"Tool loaded {tool_name} with arguments {tool_args} ")
        if tool_name in tools_map:
            result = tools_map[tool_name](**tool_args)
            results.append(
                {"role": "tool", "content": json.dumps(result), "tool_call_id": tool_call.id}
            )
    return results
