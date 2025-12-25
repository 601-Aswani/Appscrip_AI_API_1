# Trade Opportunities API

## Setup Instructions

1. Install dependencies
   pip install -r requirements.txt

2. Add your Gemini API key in ai_analysis.py

3. Run the server
   uvicorn main:app --reload

## Authentication
POST /login?username=test

Use token in headers:
Authorization: Bearer <token>

## API Endpoint
GET /analyze/{sector}

Example:
GET /analyze/pharmaceuticals

## Output
Returns structured Markdown market analysis report
