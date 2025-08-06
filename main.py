
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from gtts import gTTS
import uuid
import os
from fastapi.responses import FileResponse

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class TTSRequest(BaseModel):
    text: str
    lang: str = "ko"

@app.post("/tts")
async def tts(request: TTSRequest):
    filename = f"tts_{uuid.uuid4().hex}.mp3"
    tts = gTTS(text=request.text, lang=request.lang)
    tts.save(filename)
    return {"audio_url": f"/audio/{filename}"}

@app.get("/audio/{filename}")
async def get_audio(filename: str):
    file_path = os.path.join(".", filename)
    if os.path.exists(file_path):
        return FileResponse(file_path, media_type="audio/mpeg")
    return {"error": "File not found"}
