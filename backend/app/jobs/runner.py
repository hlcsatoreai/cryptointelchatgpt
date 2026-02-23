import httpx
from sqlalchemy.orm import Session
from typing import Dict, List
from ..db import SessionLocal
from ..models import Score, MarketRisk
from ..services.binance import list_usdt_bases, get_price_eur_for_symbol, get_24h_stats, get_orderbook_pressure
from ..services.cryptopanic import get_news_score
from ..services.sentiment import get_social_sentiment
from ..services.fear_greed import get_fear_greed
from ..services.onchain import get_onchain
from ..scoring import technical_score, fundamental_score, sentiment_score, onchain_score, final_score, anti_fomo_filter
from ..beginner_explain import explain_rsi, explain_orderbook
from ..config import settings

async def run_scan():
    db: Session = SessionLocal()
    async with httpx.AsyncClient(timeout=20) as client:
        bases = await list_usdt_bases(client, max_assets=500)

        fg = await get_fear_greed(client)
        risk_level = "MED"
        if fg is not None:
            risk_level = "HIGH" if fg >= 75 else "LOW" if fg <= 30 else "MED"
        db.add(MarketRisk(risk_level=risk_level, fear_greed_value=fg, btc_dominance=None, notes={"method": "MVP"}))

        results: List[Dict] = []

        for base in bases:
            price_eur, price_usdt, used_pair = await get_price_eur_for_symbol(client, base)
            if not used_pair:
                continue

            stats = await get_24h_stats(client, used_pair)
            change_24h = stats["priceChangePercent"]
            ok_fomo, fomo_msg = anti_fomo_filter(change_24h)

            ob = await get_orderbook_pressure(client, used_pair, limit=50)
            bid_pct = ob["bid_pct"]

            # ===== TA placeholders (MVP) =====
            rsi = None
            ema_trend = True
            macd_trend = True
            vol_spike = 1.0
            # ================================

            tech, tech_r = technical_score(rsi, ema_trend, macd_trend, vol_spike, bid_pct)

            market_cap = None
            circ_supply = None
            total_supply = None
            unlock_30d_pct = None
            liquidity_proxy = 60.0 if stats["quoteVolume"] > 1_000_000 else 45.0
            fund, fund_r = fundamental_score(market_cap, circ_supply, total_supply, unlock_30d_pct, liquidity_proxy)

            news = await get_news_score(client, base)
            social = await get_social_sentiment(base)
            sent, sent_r = sentiment_score(news.get("news_score", 50), social.get("social_score", 50), social.get("mention_spike", 0))

            oc = await get_onchain(base)
            onc, onc_r = onchain_score(oc.get("onchain_score", 50))

            total = final_score(tech, fund, sent, onc)

            signal = "WAIT"
            if total >= settings.MIN_SCORE and ok_fomo:
                signal = "BUY"
            elif total >= settings.MIN_SCORE and not ok_fomo:
                signal = "WATCH"
            elif total < 55:
                signal = "AVOID"

            reasons = {
                "pair": used_pair,
                "price_eur": price_eur,
                "price_usdt": price_usdt,
                "change_24h_pct": change_24h,
                "anti_fomo": fomo_msg,
                "orderbook": ob,
                "beginner": {
                    "rsi": explain_rsi(rsi),
                    "orderbook": explain_orderbook(bid_pct)
                },
                "breakdown": {
                    "technical": tech_r,
                    "fundamental": fund_r,
                    "sentiment": sent_r,
                    "onchain": onc_r
                }
            }

            results.append({
                "symbol": base,
                "total": total,
                "signal": signal,
                "tech": tech,
                "fund": fund,
                "sent": sent,
                "onc": onc,
                "reasons": reasons
            })

        results.sort(key=lambda x: x["total"], reverse=True)
        top = results[:settings.TOP_N]

        for r in top:
            db.add(Score(
                symbol=r["symbol"],
                total=r["total"],
                signal=r["signal"],
                technical=r["tech"],
                fundamental=r["fund"],
                sentiment=r["sent"],
                onchain=r["onc"],
                reasons_json=r["reasons"],
            ))

        db.commit()
    db.close()
