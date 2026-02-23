import httpx
from typing import Dict
from ..config import settings

async def get_news_score(client: httpx.AsyncClient, symbol: str) -> Dict:
    if not settings.CRYPTOPANIC_KEY:
        return {"news_score": 50, "headline_count": 0, "summary": "News API non configurata (score neutro)."}
    return {"news_score": 50, "headline_count": 0, "summary": "TODO: integra CryptoPanic."}
