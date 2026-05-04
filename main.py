"""
smart-autobot / main.py
FastAPI application — REST API for all automation tasks.

Run:  uvicorn main:app --reload --port 8000
Docs: http://127.0.0.1:8000/docs
"""

from fastapi import FastAPI, HTTPException, Request, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional
import uvicorn

from config import APP_HOST, APP_PORT, DEBUG, WA_VERIFY_TOKEN

app = FastAPI(
    title="Smart Autobot",
    description="Python automation API — WhatsApp, AI tasks, data processing",
    version="1.0.0"
)

# ── Pydantic models ───────────────────────────────────────────────────────

class TextMessage(BaseModel):
    to: str
    body: str

class ReservationMessage(BaseModel):
    to: str
    name: str
    date: str
    time: str
    guests: int

class SmartReplyRequest(BaseModel):
    message: str
    business_context: Optional[str] = "small Italian business"

class SummarizeRequest(BaseModel):
    text: str
    max_words: Optional[int] = 80

class SentimentRequest(BaseModel):
    reviews: list[str]

class ExtractReservationRequest(BaseModel):
    message: str

class CsvReportRequest(BaseModel):
    csv_path: str
    output_path: Optional[str] = None

# ── Health check ──────────────────────────────────────────────────────────

@app.get("/", tags=["Health"])
def root():
    return {"status": "ok", "app": "smart-autobot", "version": "1.0.0"}

@app.get("/health", tags=["Health"])
def health():
    return {"status": "healthy"}

# ── WhatsApp routes ───────────────────────────────────────────────────────

@app.get("/webhook/whatsapp", tags=["WhatsApp"])
def verify_webhook(
    hub_mode: str = Query(None, alias="hub.mode"),
    hub_challenge: str = Query(None, alias="hub.challenge"),
    hub_verify_token: str = Query(None, alias="hub.verify_token")
):
    """WhatsApp webhook verification endpoint."""
    if hub_mode == "subscribe" and hub_verify_token == WA_VERIFY_TOKEN:
        return int(hub_challenge)
    raise HTTPException(status_code=403, detail="Verification failed")


@app.post("/webhook/whatsapp", tags=["WhatsApp"])
async def receive_webhook(request: Request):
    """Receive and process incoming WhatsApp messages."""
    try:
        from tasks.whatsapp import parse_incoming
        payload = await request.json()
        messages = parse_incoming(payload)
        # Here you can add logic: save to DB, trigger AI reply, etc.
        return {"received": len(messages), "messages": messages}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/whatsapp/send", tags=["WhatsApp"])
def send_whatsapp(msg: TextMessage):
    """Send a plain text WhatsApp message."""
    try:
        from tasks.whatsapp import send_text
        result = send_text(msg.to, msg.body)
        return {"status": "sent", "result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/whatsapp/reservation", tags=["WhatsApp"])
def send_reservation(res: ReservationMessage):
    """Send a formatted reservation confirmation via WhatsApp."""
    try:
        from tasks.whatsapp import send_reservation_confirm
        result = send_reservation_confirm(res.to, res.name, res.date, res.time, res.guests)
        return {"status": "sent", "result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ── AI routes ─────────────────────────────────────────────────────────────

@app.post("/ai/reply", tags=["AI"])
def ai_smart_reply(req: SmartReplyRequest):
    """Generate a smart WhatsApp reply using GPT-4o-mini."""
    try:
        from tasks.ai_tasks import smart_reply
        reply = smart_reply(req.message, req.business_context)
        return {"reply": reply}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ai/summarize", tags=["AI"])
def ai_summarize(req: SummarizeRequest):
    """Summarize a block of text."""
    try:
        from tasks.ai_tasks import summarize_text
        summary = summarize_text(req.text, req.max_words)
        return {"summary": summary}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ai/sentiment", tags=["AI"])
def ai_sentiment(req: SentimentRequest):
    """Analyze sentiment of customer reviews."""
    try:
        from tasks.ai_tasks import analyze_sentiment
        result = analyze_sentiment(req.reviews)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ai/extract-reservation", tags=["AI"])
def ai_extract_reservation(req: ExtractReservationRequest):
    """Extract reservation details from a natural language message."""
    try:
        from tasks.ai_tasks import extract_reservation
        result = extract_reservation(req.message)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ── Data routes ───────────────────────────────────────────────────────────

@app.post("/data/csv-report", tags=["Data"])
def data_csv_report(req: CsvReportRequest):
    """Generate a statistical report from a CSV file."""
    try:
        from tasks.data_tasks import csv_to_report
        report = csv_to_report(req.csv_path, req.output_path)
        return report
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ── Entry point ───────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 55)
    print("  Smart Autobot — FastAPI server")
    print(f"  http://{APP_HOST}:{APP_PORT}")
    print(f"  Docs → http://127.0.0.1:{APP_PORT}/docs")
    print("=" * 55)
    uvicorn.run("main:app", host=APP_HOST, port=APP_PORT, reload=DEBUG)
