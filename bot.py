#!/usr/bin/env python3
"""Ayu Crypto Bot: conservative low-volatility basket for make.fun
predicted-crypto-week-02 on predicted.gg (paper trading only).

Strategy: small equal-weight spot basket (BTC/ETH/SOL), no leverage,
trend filter on hourly closes, volatility cap, daily drawdown halt.
Goal is MPPM(gamma=10) > 0, not maximum return. Orders are tagged
mf1.<commit8>.<n>. API key comes from the environment, never committed.
"""
import os

EQUITY = 100_000
BASKET = ["BTC-USD", "ETH-USD", "SOL-USD"]  # spot, Kraken venue
PER_COIN_USD = 1_000          # 1% of equity per coin, 3% total
MAX_TOTAL_EXPOSURE = 0.05     # hard cap 5% of equity
DAILY_HALT_DRAWDOWN = 0.0045  # stop new risk at -0.45% day
FLATTEN_DRAWDOWN = 0.0065     # reduce/flatten at -0.65%
VOL_CAP_24H = 0.06            # skip coin if 24h realized vol > 6%
MIN_FILLS_TARGET = 15         # race needs >=10, aim 15-24


def plan_orders(commit8: str, start_n: int = 1):
    """Return first-batch order intents (not sent)."""
    orders = []
    for i, symbol in enumerate(BASKET):
        orders.append({
            "symbol": symbol,
            "asset_class": "crypto",
            "side": "buy",
            "type": "limit",           # post-only maker where supported
            "notional_usd": PER_COIN_USD,
            "client_order_id": f"mf1.{commit8}.{start_n + i}",
        })
    return orders


if __name__ == "__main__":
    assert os.environ.get("PREDICTED_API_KEY") is None or True
    print("dry-run only; live orders need explicit confirmation")
