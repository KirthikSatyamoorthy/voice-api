from fastapi import FastAPI, Header, HTTPException
import requests
import re

app = FastAPI()

API_KEY = "my_secret_key_123"


def get_direct_gdrive_url(url: str) -> str:
    """
    Converts Google Drive share URL to direct download URL
    """
    match = re.search(r"/d/([a-zA-Z0-9_-]+)", url)
    if not match:
        raise HTTPException(status_code=400, detail="Invalid Google Drive URL")

    file_id = match.group(1)
    return f"https://drive.google.com/uc?export=download&id={file_id}"


@app.post("/detect")
def detect_voice(
    data: dict,
    authorization: str = Header(None)
):
    # 🔐 Authorization
    if authorization != f"Bearer {API_KEY}":
        raise HTTPException(status_code=401, detail="Unauthorized")

    # 📥 Audio URL
    audio_url = data.get("audio_url")
    if not audio_url:
        raise HTTPException(status_code=400, detail="audio_url missing")

    # 🔁 Handle Google Drive
    if "drive.google.com" in audio_url:
        audio_url = get_direct_gdrive_url(audio_url)

    # 🌐 Download audio
    response = requests.get(audio_url, allow_redirects=True)
    if response.status_code != 200:
        raise HTTPException(status_code=400, detail="Failed to download audio")

    # ✅ Dummy detection response
    return {
        "label": "AI_GENERATED",
        "confidence": 0.75
    }
