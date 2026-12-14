#!/usr/bin/env python3
"""
SecondAsk Estimate Scorer
-------------------------
Reads a CSV of unsold estimates and outputs a scored revival queue
(Hot / Warm / Cold), sorted by revival priority.

Input CSV columns (header row required):
    customer,job_type,amount,quote_date,contact

    customer   - Customer name (e.g. "Priya Nair")
    job_type   - Job category (e.g. "HVAC system replacement")
    amount     - Quoted amount in dollars (e.g. 11500 or $11,500)
    quote_date - Date the quote was sent (YYYY-MM-DD)
    contact    - Email or phone for follow-up

Scoring (transparent, easy to tune):
    Amount points:  >= $10,000 -> 50 | >= $5,000 -> 40 | >= $2,500 -> 30
                    >= $1,000  -> 20 | >= $500   -> 10 | else 5
    Age points:     3-45 days old -> 30 (still warm, decision window open)
                    46-90 days    -> 20
                    0-2 days      -> 15 (just sent, follow up gently)
                    91-180 days   -> 10
                    >180 days     -> 5
    Tier:           score >= 70 -> Hot | 45-69 -> Warm | < 45 -> Cold

Usage:
    python3 estimate_scorer.py sample_estimates.csv
    python3 estimate_scorer.py sample_estimates.csv --csv revival_queue.csv
    python3 estimate_scorer.py sample_estimates.csv --today 2026-12-14

No third-party dependencies. Python 3.8+.

MIT License. Part of SecondAsk - Most customers didn't say no. Nobody asked twice.
"""

import argparse
import csv
import sys
from datetime import date, datetime


def parse_amount(raw: str) -> float:
    cleaned = raw.strip().replace("$", "").replace(",", "")
    try:
        return float(cleaned)
    except ValueError:
        return 0.0


def parse_date(raw: str) -> date:
    raw = raw.strip()
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%d/%m/%Y"):
        try:
            return datetime.strptime(raw, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"Unrecognized date format: {raw!r} (expected YYYY-MM-DD)")


def amount_points(amount: float) -> int:
    if amount >= 10000:
        return 50
    if amount >= 5000:
        return 40
    if amount >= 2500:
        return 30
    if amount >= 1000:
        return 20
    if amount >= 500:
        return 10
    return 5


def age_points(days_old: int) -> int:
    if 3 <= days_old <= 45:
        return 30
    if 46 <= days_old <= 90:
        return 20
    if 0 <= days_old <= 2:
        return 15
    if 91 <= days_old <= 180:
        return 10
    return 5


def tier_for(score: int) -> str:
    if score >= 70:
        return "Hot"
    if score >= 45:
        return "Warm"
    return "Cold"


def suggested_next_touch(tier: str, days_old: int) -> str:
    if tier == "Hot":
        return "Day 0 touch today (call or personal email)"
    if tier == "Warm":
        return "Day 2 touch this week"
    if days_old > 180:
        return "Reactivation touch (Day 30 script)"
    return "Day 5 touch, then Day 14 close-out"


def score_row(row: dict, today: date) -> dict:
    amount = parse_amount(row.get("amount", "0"))
    quote_date = parse_date(row.get("quote_date", ""))
    days_old = max((today - quote_date).days, 0)
    score = amount_points(amount) + age_points(days_old)
    tier = tier_for(score)
    return {
        "customer": row.get("customer", "").strip(),
        "job_type": row.get("job_type", "").strip(),
        "amount": amount,
        "quote_date": quote_date.isoformat(),
        "days_old": days_old,
        "contact": row.get("contact", "").strip(),
        "score": score,
        "tier": tier,
        "next_touch": suggested_next_touch(tier, days_old),
    }


def load_estimates(path: str, today: date) -> list:
    with open(path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        required = {"customer", "job_type", "amount", "quote_date", "contact"}
        if reader.fieldnames is None or not required.issubset(
            {h.strip().lower() for h in reader.fieldnames}
        ):
            sys.exit(
                "CSV must have header: customer,job_type,amount,quote_date,contact"
            )
        normalized = [
            {k.strip().lower(): (v or "") for k, v in row.items()}
            for row in reader
            if any((v or "").strip() for v in row.values())
        ]
    scored = [score_row(r, today) for r in normalized]
    scored.sort(key=lambda r: (-r["score"], -r["amount"], r["days_old"]))
    return scored


def print_queue(scored: list, today: date) -> None:
    total = sum(r["amount"] for r in scored)
    counts = {t: sum(1 for r in scored if r["tier"] == t) for t in ("Hot", "Warm", "Cold")}
    print("SecondAsk Estimate Scorer - Revival Queue")
    print(f"As of: {today.isoformat()}   Estimates: {len(scored)}   "
          f"Pipeline value: ${total:,.0f}")
    print(f"Hot: {counts['Hot']}   Warm: {counts['Warm']}   Cold: {counts['Cold']}")
    print("-" * 96)
    header = f"{'#':>3}  {'Tier':<5} {'Score':>5}  {'Customer':<22} {'Job':<28} {'Amount':>10}  {'Age':>5}  Next touch"
    print(header)
    print("-" * 96)
    for i, r in enumerate(scored, 1):
        print(f"{i:>3}  {r['tier']:<5} {r['score']:>5}  {r['customer'][:22]:<22} "
              f"{r['job_type'][:28]:<28} ${r['amount']:>9,.0f}  {r['days_old']:>4}d  {r['next_touch']}")
    print("-" * 96)
    hot_value = sum(r["amount"] for r in scored if r["tier"] == "Hot")
    print(f"Hot pipeline: ${hot_value:,.0f} across {counts['Hot']} estimates - start here.")
    print("Reminder: approve every message before sending; stop the sequence on any reply.")


def write_csv(scored: list, path: str) -> None:
    fields = ["rank", "customer", "job_type", "amount", "quote_date",
              "days_old", "contact", "score", "tier", "next_touch"]
    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        for i, r in enumerate(scored, 1):
            writer.writerow({"rank": i, **r})
    print(f"Wrote scored queue to {path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Score unsold estimates into a revival queue.")
    parser.add_argument("csv_path", help="Input CSV: customer,job_type,amount,quote_date,contact")
    parser.add_argument("--csv", dest="out_csv", help="Also write the scored queue to this CSV file")
    parser.add_argument("--today", help="Override today's date (YYYY-MM-DD) for reproducible runs")
    args = parser.parse_args()

    today = parse_date(args.today) if args.today else date.today()
    scored = load_estimates(args.csv_path, today)
    if not scored:
        sys.exit("No estimate rows found in CSV.")
    print_queue(scored, today)
    if args.out_csv:
        write_csv(scored, args.out_csv)


if __name__ == "__main__":
    main()
