from fastapi import FastAPI, Depends, HTTPException, Header
from auth import verify_token, create_token
from rate_limiter import check_rate_limit
from services.search import get_market_news
from services.ai_analysis import analyze_market

app = FastAPI(title="Trade Opportunities API")

@app.post("/login")
def login(username: str):
    return {"token": create_token(username)}

@app.get("/analyze/{sector}")
def analyze(sector: str, authorization: str = Header(...)):
    token = authorization.replace("Bearer ", "")
    user = verify_token(token)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid token")

    if not check_rate_limit(user):
        raise HTTPException(status_code=429, detail="Rate limit exceeded")

    news = get_market_news(sector)
    ai_report = analyze_market(sector, news)

    markdown_report = f"""
# 📊 Trade Analysis Report – {sector.capitalize()}

## 📰 Market Overview
{ai_report}
"""

    return {"report": markdown_report}
