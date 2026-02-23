def explain_rsi(rsi: float | None) -> str:
    if rsi is None:
        return "RSI non disponibile."
    if rsi > 70:
        return "Prezzo salito troppo velocemente: possibile rallentamento."
    if rsi < 30:
        return "Prezzo sceso molto: possibile rimbalzo, ma rischio alto."
    return "RSI in zona neutra: entrata più “pulita”."

def explain_orderbook(bid_pct: float) -> str:
    if bid_pct > 55:
        return "Più pressione in acquisto (bid) rispetto alla vendita."
    if bid_pct < 45:
        return "Più pressione in vendita (ask) rispetto all’acquisto."
    return "Order book bilanciato."
