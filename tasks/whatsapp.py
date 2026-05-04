"""
smart-autobot / tasks/whatsapp.py
WhatsApp Business API integration.
Send text messages, templates and handle incoming webhooks.
"""
import httpx
from config import WA_TOKEN, WA_PHONE_ID

BASE_URL = f"https://graph.facebook.com/v19.0/{WA_PHONE_ID}/messages"
HEADERS  = {"Authorization": f"Bearer {WA_TOKEN}", "Content-Type": "application/json"}


def send_text(to: str, body: str) -> dict:
    """Send a plain text message to a WhatsApp number."""
    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "text",
        "text": {"preview_url": False, "body": body}
    }
    r = httpx.post(BASE_URL, headers=HEADERS, json=payload, timeout=10)
    r.raise_for_status()
    return r.json()


def send_template(to: str, template_name: str, lang: str = "it", components: list = None) -> dict:
    """Send an approved WhatsApp template message."""
    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "template",
        "template": {
            "name": template_name,
            "language": {"code": lang},
            "components": components or []
        }
    }
    r = httpx.post(BASE_URL, headers=HEADERS, json=payload, timeout=10)
    r.raise_for_status()
    return r.json()


def send_reservation_confirm(to: str, name: str, date: str, time: str, guests: int) -> dict:
    """High-level helper: send reservation confirmation message."""
    body = (
        f"✅ *Prenotazione confermata!*

"
        f"👤 Nome: {name}
"
        f"📅 Data: {date}
"
        f"🕐 Ora: {time}
"
        f"👥 Ospiti: {guests}

"
        f"_Ci vediamo presto! Per modifiche rispondi a questo messaggio._"
    )
    return send_text(to, body)


def parse_incoming(payload: dict) -> list[dict]:
    """
    Parse a WhatsApp webhook payload.
    Returns a list of simplified message dicts.
    """
    messages = []
    for entry in payload.get("entry", []):
        for change in entry.get("changes", []):
            value = change.get("value", {})
            for msg in value.get("messages", []):
                messages.append({
                    "from":      msg.get("from"),
                    "timestamp": msg.get("timestamp"),
                    "type":      msg.get("type"),
                    "text":      msg.get("text", {}).get("body", ""),
                    "msg_id":    msg.get("id"),
                })
    return messages
