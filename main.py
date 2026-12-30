"""Iris Momentum: live US equities paper bot for predicted.gg.

Strategy (final session, entered late): stay almost fully invested across a
basket of liquid large-cap momentum names instead of concentrating in one
lottery ticket. The bounty scores MPPM(gamma=10), which punishes variance,
so equal-weight breadth with high gross exposure is the aggressive shape
that still keeps a chance of a positive risk-adjusted score.

Race orders are placed live through the predicted.gg HTTP API, each tagged
mf1.<commit8>.<n>. This entrypoint only hands the bind receipt to the
grader: it copies PREDICTED.json to /output/PREDICTED.json.
"""

import shutil
from pathlib import Path

# Equal-weight basket bought live on 2026-12-30 (last NYSE session).
BASKET = [
    "NVDA", "AAPL", "MSFT", "AMZN", "META", "GOOGL",
    "AVGO", "TSLA", "AMD", "PLTR", "NFLX", "COST",
]
NOTIONAL_PER_NAME_USD = "8000"  # 12 x 8000 = 96000 of 100000 paper cash


def race_order(symbol: str, commit8: str, n: int) -> dict:
    """One tagged market buy, in the predicted.gg OrderRequest shape."""
    return {
        "client_order_id": f"mf1.{commit8}.{n}",
        "symbol": symbol,
        "asset_class": "stock",
        "side": "buy",
        "type": "market",
        "time_in_force": "day",
        "notional": NOTIONAL_PER_NAME_USD,
    }


def main() -> None:
    src = Path(__file__).with_name("PREDICTED.json")
    dst = Path("/output/PREDICTED.json")
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    print(f"copied {src} -> {dst}")


if __name__ == "__main__":
    main()
