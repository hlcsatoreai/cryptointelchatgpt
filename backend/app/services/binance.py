import httpx
from typing import Dict, List, Tuple, Optional
from ..config import settings

async def _ticker_price(client: httpx.AsyncClient, pair: str) -> Optional[float]:
    r = await client.get(f"{settings.BINANCE_BASE}/api/v3/ticker/price", params={"symbol": pair})
    if r.status_code != 200:
        return None
    return float(r.json()["price"])

async def get_price_eur_for_symbol(client: httpx.AsyncClient, base_symbol: str) -> Tuple[Optional[float], Optional[float], str]:
    eur_pair = f"{base_symbol}EUR"
    usdt_pair = f"{base_symbol}USDT"

    price_eur = await _ticker_price(client, eur_pair)
    if price_eur is not None:
        return price_eur, None, eur_pair

    price_usdt = await _ticker_price(client, usdt_pair)
    if price_usdt is None:
        return None, None, ""

    eurusdt = await _ticker_price(client, "EURUSDT")
    if eurusdt is not None and eurusdt > 0:
        return (price_usdt / eurusdt), price_usdt, usdt_pair

    return None, price_usdt, usdt_pair

async def get_24h_stats(client: httpx.AsyncClient, pair: str) -> Dict:
    r = await client.get(f"{settings.BINANCE_BASE}/api/v3/ticker/24hr", params={"symbol": pair})
    r.raise_for_status()
    j = r.json()
    return {
        "priceChangePercent": float(j["priceChangePercent"]),
        "quoteVolume": float(j["quoteVolume"]),
        "volume": float(j["volume"]),
        "highPrice": float(j["highPrice"]),
        "lowPrice": float(j["lowPrice"]),
        "lastPrice": float(j["lastPrice"]),
    }

async def get_orderbook_pressure(client: httpx.AsyncClient, pair: str, limit: int = 50) -> Dict:
    r = await client.get(f"{settings.BINANCE_BASE}/api/v3/depth", params={"symbol": pair, "limit": limit})
    r.raise_for_status()
    j = r.json()
    bids = sum(float(p) * float(q) for p, q in j["bids"])
    asks = sum(float(p) * float(q) for p, q in j["asks"])
    total = bids + asks
    if total <= 0:
        return {"bid_pct": 50.0, "ask_pct": 50.0, "spread": None}

    bid_pct = 100.0 * bids / total
    ask_pct = 100.0 * asks / total

    best_bid = float(j["bids"][0][0]) if j["bids"] else None
    best_ask = float(j["asks"][0][0]) if j["asks"] else None
    spread = None
    if best_bid and best_ask and best_ask > 0:
        spread = (best_ask - best_bid) / best_ask * 100.0
    return {"bid_pct": bid_pct, "ask_pct": ask_pct, "spread": spread}

async def list_usdt_bases(client: httpx.AsyncClient, max_assets: int = 500) -> List[str]:
    r = await client.get(f"{settings.BINANCE_BASE}/api/v3/exchangeInfo")
    r.raise_for_status()
    j = r.json()
    bases = []
    for s in j["symbols"]:
        if s.get("status") == "TRADING" and s.get("quoteAsset") == "USDT":
            bases.append(s["baseAsset"])
    bases = sorted(list(set(bases)))
    return bases[:max_assets]
