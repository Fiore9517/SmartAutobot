"""
smart-autobot / tasks/ai_tasks.py
OpenAI-powered automation tasks:
  - Smart reply generation for WhatsApp messages
  - CSV/text summarization
  - Sentiment analysis on customer reviews
"""
import json
from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)
MODEL  = "gpt-4o-mini"


def smart_reply(customer_message: str, business_context: str = "") -> str:
    """
    Generate a professional WhatsApp reply for a customer message.
    business_context: short description of the business (e.g. "Italian restaurant in Bari").
    """
    system = (
        "You are a helpful assistant for a small business. "
        "Write short, friendly, professional replies in the same language as the customer. "
        f"Business context: {business_context or 'small Italian business'}."
    )
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system",  "content": system},
            {"role": "user",    "content": customer_message}
        ],
        max_tokens=200,
        temperature=0.7
    )
    return resp.choices[0].message.content.strip()


def summarize_text(text: str, max_words: int = 80) -> str:
    """Summarize any block of text to a short paragraph."""
    prompt = f"Summarize the following text in max {max_words} words, in the same language:

{text}"
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=150,
        temperature=0.3
    )
    return resp.choices[0].message.content.strip()


def analyze_sentiment(reviews: list[str]) -> dict:
    """
    Analyze sentiment of a list of customer reviews.
    Returns: {positive, negative, neutral, summary}
    """
    joined = "\n".join(f"- {r}" for r in reviews)
    prompt = (
        "Analyze the sentiment of the following customer reviews. "
        "Return a JSON object with keys: positive (int), negative (int), neutral (int), summary (string, max 50 words). "
        "Respond ONLY with valid JSON.\n\n" + joined
    )
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=200,
        temperature=0.2,
        response_format={"type": "json_object"}
    )
    return json.loads(resp.choices[0].message.content)


def extract_reservation(message: str) -> dict:
    """
    Extract reservation details from a natural language WhatsApp message.
    Returns: {name, date, time, guests, notes}
    """
    prompt = (
        "Extract reservation info from this message. "
        "Return JSON with keys: name, date (DD/MM/YYYY or null), time (HH:MM or null), "
        "guests (int or null), notes (string or null). "
        "Respond ONLY with valid JSON.\n\n" + message
    )
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=150,
        temperature=0.1,
        response_format={"type": "json_object"}
    )
    return json.loads(resp.choices[0].message.content)
