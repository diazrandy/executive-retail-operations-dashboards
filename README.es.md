# Executive Retail Operations Dashboards

[English](README.md) · **Español**

Serie de dashboards ejecutivos para la gestión de operaciones retail. Cada herramienta presenta en la primera pantalla únicamente la decisión requerida, hasta cuatro indicadores clave y la acción prioritaria; el detalle de soporte permanece plegado. Proyecto personal de Randy Díaz orientado al aprendizaje de Python y análisis de datos aplicado a operaciones comerciales.

## Dashboards publicados

| Dashboard | Decisión que sustenta |
|---|---|
| [KPI Lab](https://diazrandy.github.io/executive-retail-operations-dashboards/) | Situación del día comercial frente al objetivo y acciones por franja horaria |
| [Planificación de Dotación por Demanda](https://diazrandy.github.io/executive-retail-operations-dashboards/planificador.html) | Dotación requerida en una tienda de gran formato (equipo de más de 60 personas), con todas las funciones operativas incluidas |
| [Previsión de Stock y Reposición](https://diazrandy.github.io/executive-retail-operations-dashboards/previsor.html) | Prioridades de reposición, unidades requeridas, exceso de inventario y plazos de suministro |
| [Análisis de Pérdida de Conversión](https://diazrandy.github.io/executive-retail-operations-dashboards/detector.html) | Pérdida de conversión estimada por día y hora, impacto económico y acción correctiva por causa |
| [Operación integrada tienda y canal digital](https://diazrandy.github.io/executive-retail-operations-dashboards/omnicanal.html) | Ajustes semanales para incrementar la venta digital protegiendo el margen de contribución, el compromiso de recogida y la capacidad del equipo |

La serie está disponible en español e inglés, con selección de idioma independiente y modo claro u oscuro. El lenguaje es claro y preciso, con terminología operativa definida.

## Gráficos con datos del manager y retorno en dinero

Cada dashboard incorpora un módulo de gráficos con los datos que el manager necesite analizar: pegar datos por categoría y valor —o el comparativo objetivo frente a real, con desviación visible—, elegir barras, línea o área, y unidad en euros, porcentaje, unidades u horas, con descarga en SVG. El módulo cuantifica la inversión del negocio en dinero: inversión, retorno esperado, retorno de inversión, beneficio neto y plazo de recuperación. La inversión no consiste en crear dashboards, sino en el retorno económico de la decisión que cada dashboard sustenta.

## Secuencia de lectura de la serie

1. **KPI Lab:** resultado del día frente al objetivo.
2. **Planificación de Dotación por Demanda:** dotación y asignación por función.
3. **Previsión de Stock y Reposición:** disponibilidad de producto y prioridades de reposición.
4. **Análisis de Pérdida de Conversión:** causas de pérdida de venta y acciones correctivas.
5. **Operación integrada tienda y canal digital:** equilibrio entre venta digital, margen, servicio y capacidad operativa.

## Alcance

El proyecto genera datos sintéticos de tienda —tráfico, conversión, ticket medio, unidades por transacción (UPT), ventas por sección y día de la semana— y los analiza con Python. El KPI Lab incorpora seguimiento horario del día comercial: objetivo definido como el resultado del mismo día del año anterior más un 3 %, resultado acumulado frente al objetivo, ritmo requerido y acciones por franja horaria.

## Limitaciones y transparencia

- No se utilizan datos reales de ninguna empresa. **Todos los datos son sintéticos.**
- El repositorio no contiene código de proyectos de 42 Madrid.
- El proyecto constituye formación en curso en 42 Madrid (Common Core, Rank 01 completado) y Python; no se presenta como experiencia profesional en datos.

## Preguntas de análisis

1. ¿Cómo evolucionan el tráfico, la conversión, el ticket medio y el UPT según el día de la semana?
2. ¿Qué secciones concentran la contribución a ventas y cuáles requieren refuerzo de dotación?
3. ¿Qué previsión de inventario y ventas corresponde a la semana siguiente?
4. ¿Qué dotación requiere cada franja horaria según la demanda prevista?
5. ¿En qué días y horas se concentra la pérdida de conversión y qué acción corrige cada causa?
6. ¿Cómo afectan las campañas en redes sociales, las campañas en tienda y los descuentos planificados a los pedidos, el tiempo de espera, el margen de contribución y la carga operativa diaria?
7. ¿Cómo modifican la vuelta a clases, Black Friday, los cambios de temporada, las rebajas y el periodo posterior a Navidad los objetivos diarios, el peso del marketing y la dotación requerida?
8. ¿Cuántas horas requiere la planificación anual de inventario y el control mensual de existencias sin comprometer la venta ni el servicio de recogida?
9. ¿Qué retorno en dinero genera cada decisión frente a la inversión requerida, y en qué plazo se recupera?

## Estructura

- `index.html` / `dashboard.html` — KPI Lab, con datos sintéticos integrados
- `planificador.html` — Planificación de Dotación por Demanda
- `previsor.html` — Previsión de Stock y Reposición
- `detector.html` — Análisis de Pérdida de Conversión
- `omnicanal.html` — Operación integrada tienda y canal digital
- `src/generate_data.py` — generación reproducible de datos sintéticos con semilla fija en `data/`
- `src/analyze.py` — cálculo de indicadores diarios y semanales
- `data/` — archivos CSV sintéticos generados

## Ejecución

```bash
python3 src/generate_data.py
python3 src/analyze.py
```

## Hoja de ruta

- [x] Datos sintéticos e indicadores básicos en Python
- [x] Dashboard visual interactivo
- [x] Seguimiento horario frente al objetivo del año anterior, con acciones por franja
- [x] Planificador de turnos por demanda para tienda de gran formato, con todas las funciones incluidas
- [x] Previsión de Stock y Reposición: prioridades, ventas en riesgo, unidades, exceso, origen y plazos
- [x] Análisis de Pérdida de Conversión: objetivos por día, semáforo horario, unidades de compra y periodo de descuentos
- [x] Operación integrada tienda y canal digital: objetivos diarios, campañas digitales y en tienda, y descuentos planificados
- [x] Serie completa: calendario comercial anual, peso del marketing medido por pedidos, objetivos diarios, variabilidad planificada y no planificada, e inventario anual con control mensual
- [x] Lenguaje ejecutivo claro y preciso en toda la serie, en español e inglés
- [x] Gráficos con datos del manager en los cinco dashboards, con retorno de inversión cuantificado en dinero
- [ ] Versión con pandas: medias móviles y comparación semanal
- [ ] Gráficos con matplotlib
- [ ] Previsión mediante media móvil y regresión lineal desarrollada desde cero
