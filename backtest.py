"""Replay annual S&P 500 winners with no new deposits or withdrawals."""
import argparse
import csv
from datetime import date
from decimal import Decimal
from pathlib import Path

DATA = Path(__file__).with_name("annual.csv")


def read_rows(path=DATA):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def simulate(rows, initial=10000):
    balance = benchmark = Decimal(str(initial))
    if not balance.is_finite() or balance <= 0:
        raise ValueError("Initial investment must be finite and positive")
    history = []
    for row in rows:
        buy = date.fromisoformat(row["buy_date"])
        sell = date.fromisoformat(row["sell_date"])
        year = buy.year
        if not (int(row["signal_year"]) == year - 1 and buy < sell
                and buy.month == 1 and sell.month == 12 and sell.year == year):
            raise ValueError(f"Invalid signal or holding period for {year}")
        if history and year != history[-1]["year"] + 1:
            raise ValueError("Duplicate, unordered or missing year")
        op, close, low, spy_op, spy_close = [
            Decimal(row[key]) for key in ("open", "close", "low", "spy_open", "spy_close")
        ]
        if any(not x.is_finite() or x <= 0 for x in (op, close, low, spy_op, spy_close)):
            raise ValueError(f"Invalid price for {year}")
        if low > min(op, close) or not row["ticker"].strip():
            raise ValueError(f"Check the ticker and low for {year}")
        start = balance
        balance = start * close / op
        benchmark = benchmark * spy_close / spy_op
        history.append(dict(year=year, ticker=row["ticker"], start=start,
                            pnl=balance-start, holding_return=close/op-1,
                            low_vs_entry=low/op-1, end=balance, spy_end=benchmark))
    if not history:
        raise ValueError("No annual observations")
    return history


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--initial", type=Decimal, default=Decimal("10000"))
    parser.add_argument("--data", type=Path, default=DATA)
    args = parser.parse_args()
    trades = simulate(read_rows(args.data), args.initial)
    print("Year  Ticker        Start     Return          P&L           End       SPY end")
    for r in trades:
        print(f"{r['year']}  {r['ticker']:<6} {r['start']:>13,.2f} {r['holding_return']:>9.2%}"
              f" {r['pnl']:>13,.2f} {r['end']:>13,.2f} {r['spy_end']:>13,.2f}")
    end = trades[-1]["end"]
    cagr = (end / args.initial) ** (Decimal(1) / len(trades)) - 1
    print(f"Final USD {end:,.2f} | Net profit {end-args.initial:,.2f} | CAGR {cagr:.2%}")


if __name__ == "__main__":
    main()
