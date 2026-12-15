from __future__ import annotations

import os
import time
from collections import defaultdict, deque
from typing import Annotated

from fastapi import FastAPI, File, HTTPException, Request, UploadFile
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from backend.detection_engine.messages import analyze_message
from backend.detection_engine.urls import analyze_url

app = FastAPI(title="SafeCircle API", version="0.1.0", description="Local, explainable consumer safety checks. Submitted URLs are never fetched.")
app.add_middleware(CORSMiddleware, allow_origins=os.getenv("SAFECIRCLE_CORS_ORIGINS", "http://localhost:3000").split(","), allow_methods=["GET", "POST"], allow_headers=["Content-Type"])
WINDOW_SECONDS = 60
LIMIT = int(os.getenv("SAFECIRCLE_RATE_LIMIT_PER_MINUTE", "30"))
MAX_UPLOAD = int(os.getenv("SAFECIRCLE_MAX_UPLOAD_BYTES", str(5 * 1024 * 1024)))
_requests: dict[str, deque[float]] = defaultdict(deque)
_last_prune = time.monotonic()


@app.middleware("http")
async def local_rate_limit(request: Request, call_next):
    global _last_prune
    if request.url.path.startswith("/api/"):
        key = request.client.host if request.client else "unknown"
        now = time.monotonic()
        bucket = _requests[key]
        while bucket and now - bucket[0] > WINDOW_SECONDS:
            bucket.popleft()
        if now - _last_prune > WINDOW_SECONDS:
            stale = [address for address, entries in _requests.items() if not entries or now - entries[-1] > WINDOW_SECONDS]
            for address in stale:
                _requests.pop(address, None)
            _last_prune = now
        if len(bucket) >= LIMIT:
            return JSONResponse({"detail": "Too many checks. Please try again shortly."}, status_code=429, headers={"Retry-After": "60"})
        bucket.append(now)
    return await call_next(request)


@app.exception_handler(RequestValidationError)
async def safe_validation_error(_request: Request, exc: RequestValidationError):
    # Pydantic's default response includes rejected `input` values; avoid echoing private content.
    errors = [{"location": [str(part) for part in item["loc"]], "message": item["msg"], "type": item["type"]} for item in exc.errors()]
    return JSONResponse({"detail": errors}, status_code=422)


class URLRequest(BaseModel):
    url: str = Field(min_length=1, max_length=2048)


class MessageRequest(BaseModel):
    message: str = Field(min_length=1, max_length=12000)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/v1/analyze/url")
def check_url(payload: URLRequest):
    try:
        assessment = analyze_url(payload.url)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return assessment.to_dict()


@app.post("/api/v1/analyze/message")
def check_message(payload: MessageRequest):
    return analyze_message(payload.message).to_dict()


@app.post("/api/v1/analyze/screenshot")
async def check_screenshot(file: Annotated[UploadFile, File()]):
    allowed = {"image/png": b"\x89PNG\r\n\x1a\n", "image/jpeg": b"\xff\xd8\xff", "image/webp": b"RIFF"}
    if file.content_type not in allowed:
        raise HTTPException(status_code=415, detail="Upload a PNG, JPEG, or WebP image.")
    data = await file.read(MAX_UPLOAD + 1)
    if len(data) > MAX_UPLOAD:
        raise HTTPException(status_code=413, detail="This image is larger than the 5 MB limit.")
    signature = allowed[file.content_type]
    if not data.startswith(signature) or (file.content_type == "image/webp" and data[8:12] != b"WEBP"):
        raise HTTPException(status_code=415, detail="The file contents do not match the selected image type.")
    # Image bytes are discarded when this request finishes; no vision provider is configured.
    return {"outcome": "unavailable", "headline": "Image analysis is not available yet", "summary": "This image was checked for file type and size only. SafeCircle has not read its contents.", "evidence": [], "next_steps": ["You can paste text from the message into the message checker."], "checks_performed": ["Validated image format and size"], "limitations": ["No image text extraction or vision provider is configured."], "analyzed_type": "screenshot"}
