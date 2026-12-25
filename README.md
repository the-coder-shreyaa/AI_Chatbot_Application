# HelpBot — AI Chatbot Application

A beginner-friendly Python chatbot project created for **Task 6 (Advanced)**. It provides a clean chat interface, processes user messages, selects an intent using lightweight NLP-style text matching, and returns an appropriate response.

## Features
- Responsive web-based chat interface
- Python Flask backend and JSON API
- Text normalization and similarity scoring
- Intent-based response generation with fallback replies
- SQLite conversation history storage
- Input validation and error handling
- Health-check endpoint at `/health`

## Project structure
```text
AI_Chatbot_Application/
├── app.py
├── chatbot.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Run locally
1. Install Python 3.9 or newer.
2. Open a terminal in this project folder.
3. (Recommended) Create and activate a virtual environment:
   - Windows: `python -m venv venv` then `venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv venv` then `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Start the app: `python app.py`
6. Open `http://127.0.0.1:5000` in your browser.

The SQLite database `chat_history.db` is created automatically when the app starts.

## How it works
1. The browser sends the user's message to `/api/chat`.
2. The Python engine converts text to lowercase, removes punctuation, and normalizes spaces.
3. It compares the message with known intent patterns using sequence similarity and token overlap.
4. The best matching intent returns a response when its score meets the confidence threshold; otherwise a fallback response is shown.
5. The exchange is saved to SQLite.

## Customization
Open `chatbot.py` and add more intent dictionaries to `self.intents`. Each intent should contain a `tag`, a list of `patterns`, and a list of `responses`.

## Note
This is an educational demo using a local rule/intent engine. It does not connect to a hosted large language model or provide live external information. The confidence score is a simple matching score, not a calibrated probability.
