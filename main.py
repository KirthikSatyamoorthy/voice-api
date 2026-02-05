from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests

app = FastAPI()

class AudioRequest(BaseModel):
    audio_url: str

@app.post("/detect")
def detect_voice(data: AudioRequest):
    audio_url = data.audio_url

    # Download audio
    try:
        response = requests.get(audio_url, timeout=20)
        if response.status_code != 200:
            raise HTTPException(status_code=400, detail="Audio download failed")
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    # Dummy AI logic (mock result)
    return {
        "label": "HUMAN_VOICE",
        "confidence": 0.82
    }
