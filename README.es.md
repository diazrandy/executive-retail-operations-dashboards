# Executive Retail Operations Dashboards

[English](README.md) · **Español**

Dashboards ejecutivos para managers de retail: la decisión primero, en segundos. Laboratorio personal de Randy Díaz para aprender Python y análisis de datos aplicado a operaciones retail.

## Dashboards en vivo

| Dashboard | Decisión que apoya |
|---|---|
| [KPI Lab](https://diazrandy.github.io/executive-retail-operations-dashboards/) | Cómo va el día comercial vs meta, y qué hacer por tramo horario |
| [Planificador de Turnos](https://diazrandy.github.io/executive-retail-operations-dashboards/planificador.html) | Cómo cubrir una tienda grande/flagship (equipo 60+) contando todas las tareas, no solo vender |
| [Previsor de Stock y Reposición](https://diazrandy.github.io/executive-retail-operations-dashboards/previsor.html) | Qué reponer hoy para no perder ventas: prioridades, unidades, exceso, tiempos |
| [Detector de Fugas de Conversión](https://diazrandy.github.io/executive-retail-operations-dashboards/detector.html) | Dónde se fuga la conversión por día y hora, en euros, y qué acción corrige cada causa |
| [Tienda e internet, juntos](https://diazrandy.github.io/executive-retail-operations-dashboards/omnicanal.html) | Qué cambiar esta semana para vender más por internet sin dañar la tienda, sin hacer esperar a la gente y sin cargar de más al equipo |

Todos bilingües ES/EN, con modo claro/oscuro, precisos y concisos para tomar acción en segundos.

## Cómo leer esta serie en 30 segundos

1. KPI Lab — cómo va el día. 2. Planificador — quién lo cubre. 3. Previsor — qué reponer. 4. Detector — dónde se fuga la venta y cómo corregirla. 5. Tienda e internet, juntos — qué cambiar para que tienda e internet se ayuden.

## Qué es

Un proyecto de aprendizaje, honesto y publicable: generar datos sintéticos de una tienda (tráfico, conversión, ticket medio, UPT, ventas por sección y día) y analizarlos con Python para practicar las preguntas que un jefe de sección se hace cada mañana. El KPI Lab añade seguimiento por hora del día comercial: meta según last year (+3%), acumulado vs meta, ritmo necesario y acciones aplicables por tramo horario.

## Qué NO es

- No usa datos reales de ninguna empresa. **Todos los datos son sintéticos.**
- No contiene código de proyectos de 42 Madrid.
- No pretende ser experiencia laboral en datos: es formación en curso, alineada con 42 Madrid (Common Core, Rank 01 completado) y Python.

## Preguntas que explora

1. ¿Cómo se mueven tráfico, conversión, ticket medio y UPT por día de semana?
2. ¿Qué secciones empujan la venta y cuáles necesitan refuerzo de equipo?
3. ¿Cómo se vería una previsión simple de stock/ventas para la semana siguiente?
4. ¿Cómo planificar turnos según demanda esperada por franja?
5. ¿Dónde se fuga la conversión por día y hora y qué acción corrige cada causa?
6. ¿Cómo afectan las campañas en redes, las campañas en tienda y los descuentos planificados a pedidos, espera, dinero que queda y carga del equipo, día a día?
7. ¿Cómo cambia el año comercial completo —vuelta a clases, Black Friday, cambios de estación, rebajas, post Navidad— los objetivos por día, el peso del marketing y las necesidades de equipo?
8. ¿Cuántas horas necesita la planificación anual del inventario y el control mensual del stock, sin dañar la venta ni la recogida?

## Estructura

- `index.html` / `dashboard.html` — KPI Lab (datos sintéticos incrustados)
- `planificador.html` — Planificador de Turnos
- `previsor.html` — Previsor de Stock y Reposición
- `detector.html` — Detector de Fugas de Conversión
- `omnicanal.html` — Tienda e internet, juntos
- `src/generate_data.py` — genera datos sintéticos reproducibles (semilla fija) en `data/`
- `src/analyze.py` — calcula KPIs diarios y semanales e imprime un resumen
- `data/` — CSV generados (sintéticos)

## Uso

```bash
python3 src/generate_data.py
python3 src/analyze.py
```

## Roadmap

- [x] Datos sintéticos + KPIs básicos en Python puro
- [x] Dashboard visual interactivo
- [x] Seguimiento por hora vs meta last year, con acciones por tramo
- [x] Planificador de turnos por demanda (tienda grande/flagship, todas las tareas)
- [x] Previsor de Stock y Reposición: referencias prioritarias, ventas en riesgo, unidades a reponer, exceso, origen y tiempos
- [x] Detector de Fugas de Conversión: objetivos por día, semáforo por hora, grupos y modo descuentos
- [x] Tienda e internet, juntos: objetivos por día, campañas en redes y en tienda, descuentos planificados (incluido post Navidad)
- [x] Serie completa: calendario del año comercial, peso del marketing por pedidos, objetivos por día, variabilidad planificada/no planificada e inventario anual con control mensual
- [ ] Versión con pandas: medias móviles, comparativa semana a semana
- [ ] Gráficos con matplotlib
- [ ] Previsión simple (media móvil / regresión lineal desde cero)
