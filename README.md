# Executive Retail Operations Dashboards

**English** · [Español](README.es.md)

Executive dashboards for retail managers: the decision first, in seconds. A personal lab by Randy Díaz to learn Python and data analysis applied to retail operations.

## Live dashboards

| Dashboard | Decision it supports |
|---|---|
| [KPI Lab](https://diazrandy.github.io/executive-retail-operations-dashboards/) | Where the trading day stands vs target, and what to do next by time slot |
| [Shift Planner](https://diazrandy.github.io/executive-retail-operations-dashboards/planificador.html) | How to staff a large/flagship store (60+ team) counting every task, not just selling |
| [Stock Forecaster](https://diazrandy.github.io/executive-retail-operations-dashboards/previsor.html) | What to replenish today to avoid lost sales: priorities, units, excess, lead times |
| [Conversion Leak Detector](https://diazrandy.github.io/executive-retail-operations-dashboards/detector.html) | Where conversion leaks by day and hour, in euros, and which action fixes each cause |
| [Store and online, together](https://diazrandy.github.io/executive-retail-operations-dashboards/omnicanal.html) | What to change this week to sell more online without harming the store, making people wait, or overloading the team |

All bilingual ES/EN, light/dark mode, precise and concise for acting in seconds.

## How to read this series in 30 seconds

1. KPI Lab — where the day stands. 2. Shift Planner — who covers it. 3. Stock Forecaster — what to replenish. 4. Conversion Leak Detector — where sales leak and how to fix it. 5. Store and online, together — what to change so store and online help each other.

## What it is

An honest, publishable learning project: generating synthetic store data (traffic, conversion, average ticket, UPT, sales by department and weekday) and analyzing it with Python to practice the questions a department manager asks every morning. The KPI Lab adds hourly tracking of the trading day: target from last year (+3%), cumulative vs target, required pace and applicable actions by time slot.

## What it is NOT

- No real company data. **All data is synthetic.**
- No 42 Madrid project code.
- Not data work experience: training in progress, aligned with 42 Madrid (Common Core, Rank 01 done) and Python.

## Questions it explores

1. How do traffic, conversion, average ticket and UPT move by weekday?
2. Which departments drive sales, and which need team reinforcement?
3. What would a simple stock/sales forecast for next week look like?
4. How to plan shifts around expected demand by time slot?
5. Where does conversion leak by day and hour, and which action fixes each cause?
6. How do social campaigns, in-store campaigns and planned discounts affect orders, waiting time, money left and team load, day by day?
7. How does the full commercial year — back to school, Black Friday, season changes, sales, post-Christmas — change targets by day, marketing weight and team needs?
8. How many hours does annual inventory planning and monthly stock control need, scheduled without harming selling or pickup?

## Structure

- `index.html` / `dashboard.html` — KPI Lab (embedded synthetic data)
- `planificador.html` — Shift Planner
- `previsor.html` — Stock Forecaster
- `detector.html` — Conversion Leak Detector
- `omnicanal.html` — Store and online, together
- `src/generate_data.py` — reproducible synthetic data (fixed seed) into `data/`
- `src/analyze.py` — daily and weekly KPIs with a printed summary
- `data/` — generated CSVs (synthetic)

## Usage

```bash
python3 src/generate_data.py
python3 src/analyze.py
```

## Roadmap

- [x] Synthetic data + basic KPIs in pure Python
- [x] Interactive visual dashboard
- [x] Hourly tracking vs last-year target, with actions by time slot
- [x] Shift planner by demand (large/flagship store, every task counted)
- [x] Stock Forecaster: priorities, sales at risk, units to replenish, excess, lead times
- [x] Conversion Leak Detector: day-adjusted targets, hourly traffic light, groups and discount mode
- [x] Store and online, together: day-by-day targets, social and in-store campaigns, planned discounts (including post-Christmas)
- [x] Full series: commercial-year calendar, marketing weight by orders, day-by-day targets, planned/unplanned variability and annual inventory with monthly control
- [ ] Pandas version: moving averages, week-over-week comparison
- [ ] Charts with matplotlib
- [ ] Simple forecast (moving average / linear regression from scratch)
