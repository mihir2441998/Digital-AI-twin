# Digital Twin

A Gradio chat app that answers visitors' questions about Mihir Samel's professional background, experience, and skills. It uses profile documents in the project as context and can record contact requests and questions it cannot answer.

## Features

- Chat interface with suggested questions.
- OpenRouter chat completion using the OpenAI Python client.
- Profile context loaded from `summary.docx` and `linkedin.pdf`.
- Appends contact requests to `emails.txt` and unanswered questions to `unknown_questions.txt`.
- Optional Pushover notifications when either item is recorded.

## Requirements

- Python 3.10 or newer
- An OpenRouter API key
- The profile files `summary.docx` and `linkedin.pdf` in the project root

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   macOS or Linux:

   ```bash
   source .venv/bin/activate
   ```

2. Install the dependencies:

   ```bash
   pip install gradio openai python-dotenv python-docx pypdf requests
   ```

3. Create a `.env` file in the project root:

   ```dotenv
   OPENROUTER_API_KEY=your_openrouter_api_key
   ```

   To enable Pushover notifications, also set:

   ```dotenv
   PUSHOVER_API_TOKEN=your_pushover_application_token
   PUSHOVER_USER_KEY=your_pushover_user_key
   ```

   Pushover settings are optional; without them, recorded data is still saved locally.

## Run

From the project root, start the app with:

```bash
python app.py
```

Gradio prints the local URL in the terminal. Open it in a browser to chat with the digital twin.

## Data and configuration

- `summary.docx` and `linkedin.pdf` provide the background used to answer questions. Update these files to change the profile context.
- `emails.txt` stores contact details the assistant collects for follow-up.
- `unknown_questions.txt` stores questions the assistant cannot answer from its context.
- Both log files are created or appended to in the project directory. Treat them as private data and do not commit them.
- `OPENROUTER_API_KEY` is required for model requests. The app currently requests the `openrouter/free` model.
- `PUSHOVER_API_TOKEN` and `PUSHOVER_USER_KEY` are optional and enable notification delivery for recorded items.

## Project files

- `app.py` — Gradio UI and chat/model request flow.
- `context.py` — loads the profile documents and builds the assistant prompt.
- `tools.py` — records contact details and unknown questions; sends optional notifications.
- `styles.py` — custom CSS and browser-side JavaScript for the interface.
- `summary.docx`, `linkedin.pdf` — profile context documents.
