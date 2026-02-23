from typing import Dict

async def get_onchain(symbol: str) -> Dict:
    return {"active_wallets": None, "whale_accum": 0, "exchange_inflow": 0, "exchange_outflow": 0, "onchain_score": 50}
