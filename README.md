# retail-kpi-lab

Laboratorio personal de Randy Díaz para aprender Python y análisis de datos aplicado a retail.

## Qué es
Un proyecto de aprendizaje, honesto y publicable: generar datos sintéticos de una tienda (tráfico, conversión, ticket medio, UPT, ventas por sección y día) y analizarlos con Python para practicar las preguntas que un jefe de sección se hace cada mañana.

## Qué NO es
- No usa datos reales de ninguna empresa.
- No contiene código de proyectos de 42 Madrid.
- No pretende ser experiencia laboral en datos: es formación en curso, alineada con 42 Madrid (Common Core, Rank 01 completado) y Python.

## Preguntas que explora
1. ¿Cómo se mueven tráfico, conversión, ticket medio y UPT por día de semana?
2. ¿Qué secciones empujan la venta y cuáles necesitan refuerzo de equipo?
3. ¿Cómo se vería una previsión simple de stock/ventas para la semana siguiente?
4. ¿Cómo planificar turnos según demanda esperada por franja?

## Estructura
- `src/generate_data.py` — genera datos sintéticos reproducibles (semilla fija) en `data/`.
- `src/analyze.py` — calcula KPIs diarios y semanales e imprime un resumen.
- `data/` — CSV generados (sintéticos).
- `notebooks/` — exploración futura con pandas/matplotlib cuando avance en Python.

## Uso
```bash
python3 src/generate_data.py
python3 src/analyze.py
```

## Roadmap
- [x] Datos sintéticos + KPIs básicos en Python puro
- [ ] Versión con pandas: medias móviles, comparativa semana a semana
- [ ] Gráficos con matplotlib
- [ ] Previsión simple (media móvil / regresión lineal desde cero)
- [ ] Planificador de turnos por demanda
- [ ] Publicar en GitHub con README en inglés
