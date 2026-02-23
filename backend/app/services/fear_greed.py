import httpx
from ..config import settings

async def get_fear_greed(client: httpx.AsyncClient) -> int | None:
    r = await client.get(settings.FEAR_GREED_URL, params={"limit": 1, "format": "json"})
    if r.status_code != 200:
        return None
    j = r.json()
    try:
        return int(j["data"][0]["value"])
    except Exception:
        return None
