from duckduckgo_search import DDGS

def get_market_news(sector: str):
    query = f"India {sector} market news"
    results = []
    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=5):
            results.append(r["body"])
    return results
