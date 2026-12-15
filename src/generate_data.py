"""Generate synthetic retail data for learning purposes.

No real company data. Fixed seed for reproducibility.
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)

SECTIONS = ["Mujer", "Hombre", "Belleza", "Hogar", "Accesorios"]
START = date(2026, 9, 1)
DAYS = 90

# Base traffic/conversion profiles per section (synthetic)
PROFILE = {
    "Mujer":      {"traffic": 420, "conversion": 0.24, "ticket": 38.0, "upt": 1.9},
    "Hombre":     {"traffic": 300, "conversion": 0.27, "ticket": 44.0, "upt": 1.7},
    "Belleza":    {"traffic": 260, "conversion": 0.31, "ticket": 27.0, "upt": 2.3},
    "Hogar":      {"traffic": 180, "conversion": 0.19, "ticket": 52.0, "upt": 1.5},
    "Accesorios": {"traffic": 210, "conversion": 0.22, "ticket": 21.0, "upt": 1.6},
}

# Weekday factor: Mon=0 ... Sun=6 (weekend peak)
WEEKDAY_FACTOR = [0.82, 0.85, 0.92, 1.0, 1.18, 1.45, 1.05]


def main() -> None:
    out = Path(__file__).resolve().parent.parent / "data" / "daily_kpis.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for offset in range(DAYS):
        day = START + timedelta(days=offset)
        factor = WEEKDAY_FACTOR[day.weekday()]
        campaign = 1.25 if 45 <= offset < 59 else 1.0  # synthetic campaign window
        for section in SECTIONS:
            p = PROFILE[section]
            traffic = int(p["traffic"] * factor * campaign * random.uniform(0.85, 1.15))
            conversion = max(0.05, min(0.6, p["conversion"] * random.uniform(0.85, 1.15)))
            transactions = int(traffic * conversion)
            ticket = round(p["ticket"] * random.uniform(0.9, 1.1), 2)
            upt = round(p["upt"] * random.uniform(0.9, 1.1), 2)
            sales = round(transactions * ticket, 2)
            units = int(transactions * upt)
            rows.append({
                "date": day.isoformat(),
                "weekday": day.strftime("%a"),
                "section": section,
                "traffic": traffic,
                "transactions": transactions,
                "conversion_rate": round(conversion, 4),
                "avg_ticket_eur": ticket,
                "upt": upt,
                "units": units,
                "sales_eur": sales,
            })
    with out.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {out}")


if __name__ == "__main__":
    main()
