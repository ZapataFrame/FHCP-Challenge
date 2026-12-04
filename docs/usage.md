# Uso y arquitectura

## Entorno

El proyecto fija CPython 3.14.10 estándar de 64 bits y NumPy en `requirements.txt`.
`requirements-analysis.txt` añade exportación de tablas y figuras con Matplotlib;
`requirements-dev.txt` incluye ambas capas y pytest. No es necesario activar el entorno.

Comprobar dependencias y ejecutar las pruebas desde la raíz:

```bash
.venv/bin/python -m pip check
.venv/bin/python -m pytest -q -W error
.venv/bin/python -m src.cli --help
```

En PowerShell, sustituir `.venv/bin/python` por `.\.venv\Scripts\python.exe`.
La instalación se describe en el [README](../README.md#instalación).

## Una ejecución

La CLI admite `ga`, `sa`, `as`, `abc`, `de` y `pso`. Los parámetros obligatorios
varían por familia; los nombres y resolutores se definen en
[src/cli/variants.py](../src/cli/variants.py). Para una ejecución corta de ABC:

```bash
.venv/bin/python -m src.cli --instance graph2 --algorithm abc --seed 1001 \
  --source-count 10 --limit 20 --max-evaluations 1000
```

Debe indicarse al menos un límite positivo: `--max-evaluations`,
`--max-iterations` o `--max-elapsed-ns` (nanosegundos). La semilla es un entero
sin signo de 64 bits. Los presupuestos temporales son cooperativos.

Por defecto se carga la selección original de nueve grafos. Para usar cualquier
instancia del catálogo completo, añadir `--catalog docs/decisions/fhcp-catalog.json`.
Los catálogos conservan procedencia, dimensiones y SHA-256 de los archivos originales.

`--output-dir RUTA` conserva cada registro en `RUTA/<run_id>/run.json` sin
reemplazar intentos. La salida incluye configuración efectiva, semilla, versión,
entorno, ruta, costo, validación, contadores y tiempos. El código de salida 0
permite un agotamiento normal: consultar `result.status` para distinguirlo de un éxito.

Las políticas opcionales incluyen inicialización voraz, movimientos guiados,
costo incremental en SA/ABC, recalentamiento de SA y feromonas por arista en AS.
Sus combinaciones reproducibles están en
[search-enhanced-v3-presets.json](../experiments/configs/search-enhanced-v3-presets.json).
No se deben mezclar sus resultados con los de las variantes base.

## Estructura

| Ruta | Función |
| --- | --- |
| `src/graphs/` | Grafo CSR inmutable, lectores HCP/TOUR y carga con verificación de hashes. |
| `src/algorithms/` | Solvers, operadores y control de presupuestos. |
| `src/evaluation/` | Costo, certificación independiente y análisis. |
| `src/cli/` | Ejecuciones individuales, lotes, campañas y exportación. |
| `data/raw/` | Grafos y certificados originales; no se modifican. |
| `experiments/configs/` | Parámetros y planes versionados. |
| `experiments/results/` | Manifiestos, registros, auditorías, tablas y figuras. |
| `docs/latex/` | Fuentes LaTeX y bibliografía del informe final. |

## Contratos del núcleo

El grafo es simple, no dirigido y sin pesos. Las rutas internas son permutaciones
de índices `0..n-1` con cierre implícito; los lectores conservan un mapeo reversible
con las etiquetas externas. El costo cuenta las aristas ausentes, incluido el cierre.

`validate_cycle(graph, route)` comprueba por separado tamaño del grafo,
legalidad de la permutación, aristas consecutivas y cierre. Un fitness cero
necesita esa certificación. Los tours conocidos se cargan por separado para
verificación y no alimentan los algoritmos.

Cada solver recibe grafo, parámetros, semilla y presupuesto; devuelve estado,
mejor candidato disponible, costo, contadores y tiempos. Las fases parciales
quedan registradas. Con presupuesto de evaluaciones y la misma semilla se puede
contrastar reproducibilidad; los límites temporales dependen también del equipo.

| Familia | Variante base |
| --- | --- |
| GA | Generacional, torneo, OX, intercambio y elitismo. |
| SA | Intercambios con enfriamiento geométrico. |
| AS | Ant System con penalización de pares ausentes. |
| ABC | Empleadas, observadoras y exploración sobre permutaciones. |
| DE | DE/rand/1/bin sobre claves reales. |
| PSO | Topología global sobre claves reales. |

La decodificación de claves reales ordena por clave y desempata por índice.
La API ejecutable y sus casos límite están en el código y `tests/`.
La bibliografía para el informe está en
[references.bib](latex/bibliography/references.bib).
