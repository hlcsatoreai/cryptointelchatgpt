from typing import Dict, Tuple
from .config import settings

def clamp(x: float, lo=0.0, hi=100.0) -> float:
    return max(lo, min(hi, x))

def technical_score(rsi: float | None, ema_trend: bool, macd_trend: bool, vol_spike: float, ob_bid_pct: float) -> Tuple[float, Dict]:
    rsi_score = 50
    if rsi is not None:
        if 35 <= rsi <= 55:
            rsi_score = 85
        elif 25 <= rsi < 35:
            rsi_score = 70
        elif 55 < rsi <= 65:
            rsi_score = 60
        elif rsi > 65:
            rsi_score = 35
        elif rsi < 25:
            rsi_score = 55

    trend_score = 80 if ema_trend else 35
    macd_score = 75 if macd_trend else 40
    volume_score = clamp(50 + (vol_spike - 1.0) * 25)
    ob_score = clamp(ob_bid_pct)

    score = (rsi_score * 0.35 + trend_score * 0.25 + macd_score * 0.15 + volume_score * 0.15 + ob_score * 0.10)
    reasons = {
        "rsi_score": rsi_score,
        "trend_score": trend_score,
        "macd_score": macd_score,
        "volume_score": volume_score,
        "orderbook_score": ob_score,
    }
    return clamp(score), reasons

def fundamental_score(market_cap: float | None, circ_supply: float | None, total_supply: float | None, unlock_30d_pct: float | None, liquidity_proxy: float) -> Tuple[float, Dict]:
    cap_score = 50
    if market_cap:
        if 2e8 <= market_cap <= 5e9:
            cap_score = 80
        elif market_cap < 2e8:
            cap_score = 65
        else:
            cap_score = 55

    supply_score = 50
    if circ_supply and total_supply and total_supply > 0:
        ratio = circ_supply / total_supply
        supply_score = 70 if ratio > 0.7 else 55

    unlock_score = 70
    if unlock_30d_pct is not None:
        unlock_score = 80 if unlock_30d_pct < 1 else 55 if unlock_30d_pct < 5 else 35

    liq_score = clamp(liquidity_proxy)

    score = cap_score * 0.35 + supply_score * 0.2 + unlock_score * 0.25 + liq_score * 0.2
    reasons = {"cap_score": cap_score, "supply_score": supply_score, "unlock_score": unlock_score, "liquidity_score": liq_score}
    return clamp(score), reasons

def sentiment_score(news_score: float, social_score: float, mention_spike: float) -> Tuple[float, Dict]:
    spike_bonus = clamp(50 + mention_spike * 10)
    score = news_score * 0.5 + social_score * 0.35 + spike_bonus * 0.15
    return clamp(score), {"news_score": news_score, "social_score": social_score, "spike_bonus": spike_bonus}

def onchain_score(onchain_base: float) -> Tuple[float, Dict]:
    return clamp(onchain_base), {"onchain_base": onchain_base}

def final_score(tech: float, fund: float, sent: float, onc: float) -> float:
    return clamp(tech * 0.4 + fund * 0.3 + sent * 0.15 + onc * 0.15)

def anti_fomo_filter(change_24h_pct: float) -> Tuple[bool, str]:
    if change_24h_pct >= settings.ANTI_FOMO_24H_PCT:
        return False, "Entrata tardiva (Anti-FOMO): +40%/24h. Attendere pullback."
    return True, "OK"
