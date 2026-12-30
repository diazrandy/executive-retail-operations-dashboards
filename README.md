# Executive Retail Operations Dashboards

**English** · [Español](README.es.md)

A series of executive dashboards for retail operations management. Each tool presents only the required decision, up to four key indicators and the priority action on its first screen; supporting detail remains folded. A personal project by Randy Díaz focused on learning Python and data analysis applied to commercial operations.

## Published dashboards

| Dashboard | Decision supported |
|---|---|
| [KPI Lab](https://diazrandy.github.io/executive-retail-operations-dashboards/) | Trading-day performance against target and actions by time period |
| [Demand-Based Staffing Plan](https://diazrandy.github.io/executive-retail-operations-dashboards/planificador.html) | Required staffing in a large-format store (team of more than 60), including every operational function |
| [Stock and Replenishment Forecast](https://diazrandy.github.io/executive-retail-operations-dashboards/previsor.html) | Replenishment priorities, required units, excess inventory and supply lead times |
| [Conversion Loss Analysis](https://diazrandy.github.io/executive-retail-operations-dashboards/detector.html) | Estimated conversion loss by day and hour, financial impact and corrective action by cause |
| [Integrated Store and Digital Channel Operations](https://diazrandy.github.io/executive-retail-operations-dashboards/omnicanal.html) | Weekly adjustments to grow digital sales while protecting contribution margin, the collection commitment and team capacity |

The series is available in Spanish and English, with an independent language selector and light or dark mode. The language is clear and precise, with operational terminology defined where required.

## Charts with manager data and return in money

Each dashboard includes a chart module for the data a manager needs to analyse: paste category and value data — or the target-versus-actual comparison, with variance visible — choose bars, line or area, and a unit in euros, percentage, units or hours, with SVG download. The module quantifies the business investment in money: investment, expected return, return on investment, net benefit and payback period. The investment is not creating dashboards; it is the financial return on the decision each dashboard supports.

## How to read the series

1. **KPI Lab:** daily result against target.
2. **Demand-Based Staffing Plan:** staffing levels and allocation by function.
3. **Stock and Replenishment Forecast:** product availability and replenishment priorities.
4. **Conversion Loss Analysis:** causes of lost sales and corrective actions.
5. **Integrated Store and Digital Channel Operations:** balance across digital sales, margin, service and operating capacity.

## Scope

The project generates synthetic store data — traffic, conversion, average transaction value, units per transaction (UPT), and sales by department and weekday — and analyses it with Python. KPI Lab includes hourly tracking of the trading day: a target set at the same day last year plus 3%, cumulative result against target, required pace and actions by time period.

## Limitations and transparency

- No real company data is used. **All data is synthetic.**
- The repository contains no 42 Madrid project code.
- The project represents training in progress at 42 Madrid (Common Core, Rank 01 completed) and in Python; it is not presented as professional data experience.

## Analytical questions

1. How do traffic, conversion, average transaction value and UPT vary by weekday?
2. Which departments contribute most to sales, and which require additional staffing?
3. What inventory and sales forecast applies to the following week?
4. What staffing level does each time period require under forecast demand?
5. On which days and at which hours is conversion loss concentrated, and which action addresses each cause?
6. How do social-media campaigns, in-store campaigns and planned discounts affect orders, waiting time, contribution margin and daily operating workload?
7. How do back to school, Black Friday, seasonal transitions, sales periods and the post-Christmas period change daily targets, marketing weight and required staffing?
8. How many hours do annual inventory planning and monthly stock control require without compromising sales or the collection service?
9. What return in money does each decision generate against the required investment, and over what payback period?

## Structure

- `index.html` / `dashboard.html` — KPI Lab, with embedded synthetic data
- `planificador.html` — Demand-Based Staffing Plan
- `previsor.html` — Stock and Replenishment Forecast
- `detector.html` — Conversion Loss Analysis
- `omnicanal.html` — Integrated Store and Digital Channel Operations
- `src/generate_data.py` — reproducible synthetic-data generation with a fixed seed into `data/`
- `src/analyze.py` — daily and weekly indicator calculations
- `data/` — generated synthetic CSV files

## Running the project

```bash
python3 src/generate_data.py
python3 src/analyze.py
```

## Roadmap

- [x] Synthetic data and core indicators in Python
- [x] Interactive visual dashboard
- [x] Hourly tracking against the prior-year target, with actions by time period
- [x] Demand-based shift planner for a large-format store, including every function
- [x] Stock and Replenishment Forecast: priorities, sales at risk, units, excess, source and lead times
- [x] Conversion Loss Analysis: daily targets, hourly status, purchasing units and discount periods
- [x] Integrated Store and Digital Channel Operations: daily targets, digital and in-store campaigns, and planned discounts
- [x] Full series: annual commercial calendar, marketing weight measured by orders, daily targets, planned and unplanned variability, and annual inventory with monthly control
- [x] Clear, precise executive language across the full series, in Spanish and English
- [x] Charts with manager data across all five dashboards, with return on investment quantified in money
- [ ] Pandas version: moving averages and week-on-week comparison
- [ ] Charts with matplotlib
- [ ] Forecast using moving averages and linear regression developed from first principles
