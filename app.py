import gradio
from context import TWIN_SYSTEM_PROMPT
from tools import tools, handle_tool_call
from openai import OpenAI
import os
from dotenv import load_dotenv
from styles import CSS, JS
from openai import RateLimitError

load_dotenv()

open_router_api_key = os.getenv("OPENROUTER_API_KEY")

system_prompt = [{"role": "system", "content": TWIN_SYSTEM_PROMPT}]
openai_client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=open_router_api_key
    )

def call_llm(messages, tool):
    try:
        response = openai_client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=tool,
            )
            
        return response
    except RateLimitError:
        return "The model is busy or rate-limited right now. Please try again shortly."


def chat(message, history):
    messages = system_prompt + history + [{"role": "user", "content": message}]
    response = call_llm(messages, tools)
    while response.choices[0].finish_reason == "tool_calls":
        message = response.choices[0].message
        tool_calls = message.tool_calls
        tools_result = handle_tool_call(tool_calls)
        messages.append(message)
        messages.extend(tools_result)
        response = call_llm(messages, tools)
    return response.choices[0].message.content


demo = gradio.ChatInterface(
    fn=chat,
    title="Mihir Samel's Digital Twin",
    description="Ask about my background, experience, and skills.",
    examples=[
        "What experience do you have?",
        "What are your strongest skills?",
        "Tell me about your career background.",
        "How can I get in touch?",
    ]
)

if __name__ == "__main__":
    demo.launch(js=JS, css=CSS,theme=gradio.themes.Base())
