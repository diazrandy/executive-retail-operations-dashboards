# Executive Retail Operations Dashboards

Laboratorio personal de Randy Díaz para aprender Python y análisis de datos aplicado a retail.
*Personal lab by Randy Díaz to learn Python and data analysis applied to retail.*

## Dashboards ejecutivos / Executive dashboards
**KPI Lab en vivo / Live:** https://diazrandy.github.io/executive-retail-operations-dashboards/
**Planificador de turnos / Shift planner:** https://diazrandy.github.io/executive-retail-operations-dashboards/planificador.html
**Previsor de Stock y Reposición / Stock Forecaster:** https://diazrandy.github.io/executive-retail-operations-dashboards/previsor.html

Todos bilingües ES/EN, con modo claro/oscuro, precisos y concisos para tomar acción en segundos. El planificador cuenta todas las tareas de una tienda grande/flagship (plantilla 60+), no solo vender.
*All bilingual ES/EN, light/dark mode, precise and concise for acting in seconds. The planner counts every task in a large/flagship store (60+ staff), not just selling.*

KPIs, filtros por sección y periodo, tendencia, pulso semanal, comparativas, insights comerciales y **seguimiento por hora del día comercial**: meta según last year (+3%), acumulado vs meta, ritmo necesario y acciones aplicables por tramo horario.
*KPIs, section/period filters, trend, weekly pulse, comparisons, commercial insights and **hourly tracking of the trading day**: target from last year (+3%), cumulative vs target, required pace and applicable actions by time slot.*

## Qué es / What it is
Un proyecto de aprendizaje, honesto y publicable: generar datos sintéticos de una tienda (tráfico, conversión, ticket medio, UPT, ventas por sección y día) y analizarlos con Python para practicar las preguntas que un jefe de sección se hace cada mañana.

*A honest, publishable learning project: generating synthetic store data (traffic, conversion, average ticket, UPT, sales by section and weekday) and analyzing it with Python to practice the questions a department manager asks every morning.*

## Qué NO es / What it is NOT
- No usa datos reales de ninguna empresa. / *No real company data.*
- No contiene código de proyectos de 42 Madrid. / *No 42 Madrid project code.*
- No pretende ser experiencia laboral en datos: es formación en curso, alineada con 42 Madrid (Common Core, Rank 01 completado) y Python. / *Not data work experience: training in progress, aligned with 42 Madrid (Common Core, Rank 01 done) and Python.*

## Preguntas que explora / Questions it explores
1. ¿Cómo se mueven tráfico, conversión, ticket medio y UPT por día de semana?
2. ¿Qué secciones empujan la venta y cuáles necesitan refuerzo de equipo?
3. ¿Cómo se vería una previsión simple de stock/ventas para la semana siguiente?
4. ¿Cómo planificar turnos según demanda esperada por franja?

## Estructura / Structure
- `dashboard.html` — dashboard visual interactivo (datos sintéticos incrustados).
- `src/generate_data.py` — genera datos sintéticos reproducibles (semilla fija) en `data/`.
- `src/analyze.py` — calcula KPIs diarios y semanales e imprime un resumen.
- `data/` — CSV generados (sintéticos).
- `notebooks/` — exploración futura con pandas/matplotlib cuando avance en Python.

## Uso / Usage
```bash
python3 src/generate_data.py
python3 src/analyze.py
```

## Roadmap
- [x] Datos sintéticos + KPIs básicos en Python puro
- [x] Dashboard visual interactivo
- [x] Seguimiento por hora vs meta last year, con acciones por tramo
- [x] Publicado en GitHub con README bilingüe
- [ ] Versión con pandas: medias móviles, comparativa semana a semana
- [ ] Gráficos con matplotlib
- [ ] Previsión simple (media móvil / regresión lineal desde cero)
- [x] Planificador de turnos por demanda (tienda grande/flagship, todas las tareas)

- [x] Previsor de Stock y Reposición: referencias prioritarias, ventas en riesgo, unidades a reponer, exceso, origen y tiempos (datos sintéticos)
