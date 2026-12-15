"""Basic KPI analysis over the synthetic dataset (pure Python)."""
import csv
from collections import defaultdict
from pathlib import Path


def load_rows():
    path = Path(__file__).resolve().parent.parent / "data" / "daily_kpis.csv"
    with path.open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def main() -> None:
    rows = load_rows()
    by_section = defaultdict(lambda: {"traffic": 0, "transactions": 0, "sales": 0.0, "units": 0})
    by_weekday = defaultdict(lambda: {"traffic": 0, "transactions": 0, "sales": 0.0})
    for r in rows:
        s = by_section[r["section"]]
        s["traffic"] += int(r["traffic"])
        s["transactions"] += int(r["transactions"])
        s["sales"] += float(r["sales_eur"])
        s["units"] += int(r["units"])
        w = by_weekday[r["weekday"]]
        w["traffic"] += int(r["traffic"])
        w["transactions"] += int(r["transactions"])
        w["sales"] += float(r["sales_eur"])

    print("== KPIs por sección (90 días, datos sintéticos) ==")
    for section, s in sorted(by_section.items(), key=lambda kv: -kv[1]["sales"]):
        conv = s["transactions"] / s["traffic"] if s["traffic"] else 0
        ticket = s["sales"] / s["transactions"] if s["transactions"] else 0
        upt = s["units"] / s["transactions"] if s["transactions"] else 0
        print(f"{section:12s} ventas {s['sales']:>10,.0f} € | conversión {conv:5.1%} | "
              f"ticket {ticket:5.2f} € | UPT {upt:.2f}")

    print("\n== Ventas por día de semana ==")
    for day in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]:
        w = by_weekday[day]
        print(f"{day}: {w['sales']:>10,.0f} €  (tráfico {w['traffic']:,})")


if __name__ == "__main__":
    main()
