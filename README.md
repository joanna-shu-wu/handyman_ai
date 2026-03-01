# 🔧 Handyman AI

Upload a handyman tutorial video and get an AI-generated course outline — title, description, and tools list.

---

## Project Structure

```
handyman_ai/
├── main.py
├── requirements.txt
├── templates/
│   ├── index.html
│   └── result.html
└── uploads/          ← created automatically on first run
```

---

## Setup & Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

> **Note:** Whisper also requires `ffmpeg`. Install it with:
> - macOS: `brew install ffmpeg`
> - Ubuntu/Debian: `sudo apt install ffmpeg`
> - Windows: Download from https://ffmpeg.org/download.html

### 2. Set your API key

```bash
export ANTHROPIC_API_KEY=your_key_here
```

On Windows (Command Prompt):
```cmd
set ANTHROPIC_API_KEY=your_key_here
```

### 3. Start the server

```bash
uvicorn main:app --reload
```

### 4. Open in browser

Go to: **http://localhost:8000**

Upload any handyman tutorial video (MP4, MOV, etc.) and click **Upload & Analyze**.

---

## How It Works

1. Video is saved to the `uploads/` folder
2. OpenAI Whisper transcribes the audio locally (no API key needed)
3. The transcript is sent to Claude via the Anthropic API
4. Claude returns a structured JSON with title, description, and tools
5. Results are displayed on a clean HTML page

---

## Notes

- Whisper's `base` model is used for speed. For better accuracy, change it to `small`, `medium`, or `large` in `main.py`
- No database, no auth — purely file-based and stateless
- The `uploads/` folder will accumulate files; clear it manually as needed
