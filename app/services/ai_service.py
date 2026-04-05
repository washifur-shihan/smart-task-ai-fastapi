# def suggest_priority(title: str, description: str | None = None) -> str:
#     text = f"{title} {description or ''}".lower()

#     urgent_keywords = ["urgent", "asap", "immediately", "deadline", "production"]
#     medium_keywords = ["review", "update", "meeting", "follow up"]

#     if any(word in text for word in urgent_keywords):
#         return "high"
#     if any(word in text for word in medium_keywords):
#         return "medium"
#     return "low"

import google.generativeai as genai
from app.core.config import settings

genai.configure(api_key=settings.GEMINI_API_KEY)

# model = genai.GenerativeModel("gemini-pro")
# model = genai.GenerativeModel("gemini-1.5-flash")
model = genai.GenerativeModel("models/gemini-2.5-flash")


def analyze_task(title: str, description: str | None = None):
    prompt = f"""
    You are a productivity assistant.

    Task title: {title}
    Task description: {description or "None"}

    Do two things:
    1. Assign priority: low, medium, or high
    2. Give a short one-line summary

    Return in JSON format like:
    {{
        "priority": "...",
        "summary": "..."
    }}
    """

    response = model.generate_content(prompt)

    return response.text