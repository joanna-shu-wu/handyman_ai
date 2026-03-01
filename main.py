import os
import json
import anthropic
import whisper
from fastapi import FastAPI, File, UploadFile, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

app = FastAPI()
templates = Jinja2Templates(directory="templates")


def transcribe_video(video_path: str) -> str:
    """Transcribe a video file using OpenAI Whisper."""
    model = whisper.load_model("base")
    result = model.transcribe(video_path)
    return result["text"]


def generate_course_info(transcript: str) -> dict:
    """Send transcript to Claude and get structured course info."""
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

    prompt = f"""You are helping structure an online handyman course. Based on the transcript below, generate:
1. A clear professional course title
2. A concise course description
3. A bullet list of tools required

Transcript: {transcript}

Respond ONLY with a JSON object in this exact format (no markdown, no extra text):
{{
  "title": "...",
  "description": "...",
  "tools": ["tool1", "tool2", "tool3"]
}}"""

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}]
    )

    raw = message.content[0].text.strip()
    return json.loads(raw)


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/upload", response_class=HTMLResponse)
async def upload(request: Request, video: UploadFile = File(...)):
    try:
        # Save uploaded file
        video_path = os.path.join(UPLOAD_DIR, video.filename)
        with open(video_path, "wb") as f:
            f.write(await video.read())

        # Transcribe
        transcript = transcribe_video(video_path)

        # Generate course info
        course = generate_course_info(transcript)

        return templates.TemplateResponse("result.html", {
            "request": request,
            "title": course.get("title", "N/A"),
            "description": course.get("description", "N/A"),
            "tools": course.get("tools", []),
            "transcript": transcript[:500] + "..." if len(transcript) > 500 else transcript
        })

    except Exception as e:
        return templates.TemplateResponse("index.html", {
            "request": request,
            "error": str(e)
        })
