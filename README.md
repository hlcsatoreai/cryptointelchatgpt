# Crypto Intelligence PRO (GitHub-ready)

MVP PRO con dati reali Binance + scheduler ogni 5 minuti + dashboard semplice.

## Avvio locale (Docker)
```bash
docker compose up --build
```

Apri:
- Frontend: http://localhost:3000/dashboard
- Backend docs: http://localhost:8000/docs

## Deploy
- Backend + DB: Render / Railway
- Frontend: Vercel (env: NEXT_PUBLIC_API_BASE)

## Note
Questo è un MVP: la parte di analisi tecnica avanzata (RSI/EMA/MACD su candles) è predisposta ma al momento è placeholder.
