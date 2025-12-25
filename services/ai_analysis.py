import requests

GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent"

def analyze_market(sector: str, news: list):
    prompt = f"""
Analyze the Indian {sector} sector using the following information:
{news}

Provide:
- Market Overview
- Current Trends
- Trade Opportunities
- Risks
"""

    response = requests.post(
        f"{URL}?key={GEMINI_API_KEY}",
        json={
            "contents": [{"parts": [{"text": prompt}]}]
        }
    )
    return response.json()["candidates"][0]["content"]["parts"][0]["text"]
