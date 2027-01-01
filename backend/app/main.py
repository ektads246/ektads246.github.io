from fastapi import FastAPI, HTTPException, UploadFile
from PIL import UnidentifiedImageError
from fastapi.middleware.cors import CORSMiddleware

from app.ocr import extract_text, UnreadableImageError

from pydantic import BaseModel, Field

from app.ai_scenario_generator import generate_scenarios

import time
from collections import deque

MAX_UPLOAD_BYTES = 5 * 1024 * 1024

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://ekta-agnihotri.com"],
    allow_methods=["GET", "POST"],
)


@app.get("/health")
def report_health():
    return {"status": "ok"}


@app.post("/ocr")
def read_screenshot(file: UploadFile):
    image_bytes = file.file.read(MAX_UPLOAD_BYTES + 1)
    if len(image_bytes) > MAX_UPLOAD_BYTES:
        raise HTTPException(413, "Image is larger than 5 MB")
    try:
        return {"text": extract_text(image_bytes)}
    except UnreadableImageError:
        raise HTTPException(415, "File is not a readable image")


## ------------------------------AI Scenario Generation------------------------------

class Requirement(BaseModel):
    text: str = Field(min_length=10, max_length=1000)


recent_requests = deque()
current_time_in_seconds = time.monotonic

def enforce_rate_limit():
    now = current_time_in_seconds()
    while recent_requests and now - recent_requests[0] > 60:
        recent_requests.popleft()
    if len(recent_requests) >= 5:
        raise HTTPException(429, "The demo is busy. Please try again in a minute.")
    recent_requests.append(now)


@app.post("/scenarios")
def suggest_scenarios(requirement: Requirement):
    enforce_rate_limit()
    scenarios = generate_scenarios(requirement.text)
    if not scenarios:
        raise HTTPException(422, "Please enter a software requirement.")
    return {"scenarios": scenarios}