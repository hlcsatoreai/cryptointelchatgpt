import os

class Settings:
    DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2://postgres:postgres@db:5432/cryptointel")
    BINANCE_BASE = "https://api.binance.com"
    COINGECKO_BASE = "https://api.coingecko.com/api/v3"
    FEAR_GREED_URL = "https://api.alternative.me/fng/"
    CRYPTOPANIC_BASE = "https://cryptopanic.com/api/v1"
    CRYPTOPANIC_KEY = os.getenv("CRYPTOPANIC_KEY", "")

    TOP_N = int(os.getenv("TOP_N", "10"))
    PICK_N = int(os.getenv("PICK_N", "4"))
    MIN_SCORE = float(os.getenv("MIN_SCORE", "68"))
    ANTI_FOMO_24H_PCT = float(os.getenv("ANTI_FOMO_24H_PCT", "40"))

settings = Settings()
