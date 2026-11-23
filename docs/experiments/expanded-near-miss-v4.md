# Evaluación exploratoria ampliada con reparación v4

Estado: cerrada en 2,976 intentos, 11 éxitos y cinco grafos certificados,
con cuatro interrupciones; 924 combinaciones no ejecutadas, sin continuación. Usa las seis familias
optimizadas en este checkout. No sustituye los resultados del informe ni la
evaluación anterior. Es una selección dirigida sobre instancias ya utilizadas;
no constituye una evaluación independiente de generalización.

## Selección

Se toma la unión de los grafos con mejor costo 1, 2 o 3 del consolidado
`team-evaluation-consolidated-20261117/by-graph.csv` y los que el otro equipo
reportó resueltos en los dos archivos `exito_por_instancia*.csv` proporcionados.
Se excluyen los grafos ya resueltos por nosotros, incluyendo los ciclos de
`graph4` y `graph35` encontrados en la exploración anterior. Sus dos certificados
se volvieron a auditar antes de excluirlos; se conserva una copia de las auditorías.

| Motivo y mejor costo en el consolidado | Grafos pendientes |
| --- | ---: |
| Costo 1 | 41 |
| Costo 2 | 15 |
| Costo 3 | 7 |
| Éxito reportado por el otro equipo, costo nuestro 4 (`graph99`) o 5 (`graph85`) | 2 |
| Total sin duplicados | 65 |

Los éxitos externos son reportes de sus CSV; no se recibieron rutas para
certificarlos. Se comprobó que sus dimensiones correspondan al catálogo.
La tabla completa, con costo previo y motivo por grafo, está en
[selection.csv](../../experiments/configs/near-miss-expanded-v4/selection.csv).
Las fuentes preservadas y sus hashes están junto al
[plan](../../experiments/configs/near-miss-expanded-v4/plan.json).

El orden da prioridad a `graph1, graph8, graph39, graph43, graph47, graph52,
graph78, graph67, graph99, graph85`, pendientes que el otro equipo reportó
resueltos; después sigue el resto por costo previo y número de instancia.

## Protocolo y tiempo estimado

- GA, SA, AS, ABC, DE y PSO, con los parámetros v4 ya preparados:
  `repair_steps=64`, `repair_threshold=3`, `neutral_limit=20` en ABC/DE.
- Semillas 2001–2010: diez intentos por familia e instancia. Se reutilizan
  para facilitar comparaciones con la exploración previa, sin mezclar registros.
- Hasta 30 segundos de búsqueda por intento, incluyendo inicialización y
  validación del solver; sin límite de evaluaciones ni iteraciones. Encontrar
  un ciclo puede terminar el intento antes. Se completan las demás semillas.
- Cuatro procesos independientes, un hilo nativo y una CPU física por proceso;
  solo un intento simultáneo del mismo grafo. CPUs verificadas: 0, 2, 4 y 6.
- 3,900 intentos: 32.5 horas de búsqueda acumuladas si todos agotan su tiempo.
  Con cuatro procesos, el reparto por grafo ocupa alrededor de 8.5 horas
  antes de sobrecostos; reservar aproximadamente **8–10 horas** en esta laptop.
  Es una estimación, no un tiempo medido de la campaña. No es garantía de éxito.
- El límite externo de 90 s protege frente a procesos bloqueados e incluye
  arranque/carga; no añade tiempo de búsqueda al presupuesto de 30 s.

## Comandos conservados del protocolo Linux

Conectar a corriente antes de iniciar. Comprobar sin ejecutar solvers:

```bash
cd /home/arturo/projects/FHCP-Challenge/.tools/solver-repair-v4
/home/arturo/projects/FHCP-Challenge/.venv/bin/python scripts/run_parallel_exploration.py --plan experiments/configs/near-miss-expanded-v4/plan.json --check
```

Iniciar o reanudar pendientes con el mismo comando:

```bash
cd /home/arturo/projects/FHCP-Challenge/.tools/solver-repair-v4
systemd-inhibit --what=sleep:idle --mode=block --why="FHCP evaluacion ampliada v4" \
  /home/arturo/projects/FHCP-Challenge/.venv/bin/python -u scripts/run_parallel_exploration.py \
  --plan experiments/configs/near-miss-expanded-v4/plan.json
```

El apagado de pantalla no detiene los procesos; el comando solicita bloquear
la suspensión por inactividad. Mantener abierta la terminal, la laptop ventilada
y la tapa abierta. El coordinador pausa al detectar desconexión de corriente,
menos de 4 GiB de RAM disponible o menos de 1 GiB de disco libre.

`Ctrl+C` detiene nuevas admisiones y conserva lo guardado. Los hijos que reciban
la interrupción quedan registrados como errores; no se repiten silenciosamente.
Repetir el comando continúa pendientes de este mismo plan. No ejecutar otra
campaña al mismo tiempo ni modificar fuentes o configuración durante el lote.

## Resultados y verificaciones de la preparación

Directorio creado al iniciar:

`experiments/results/near-miss-expanded-v4-ee2c634a-f402-486a-959c-44792cca616c/`

Cada corrida conserva intención, stdout con RunRecord y mejor ruta, stderr,
salida, datos del proceso y auditoría independiente. Se actualizan resúmenes
JSON/CSV/Markdown después de cada intento; además quedan `terminal.log`,
sesiones, plan, entorno y snapshot de fuentes. Un éxito exige validar todas
las aristas y el cierre, independientemente del fitness.

Comprobaciones realizadas sin lanzar algoritmos:

```bash
/home/arturo/projects/FHCP-Challenge/.venv/bin/python -m pytest -q tests/test_parallel_exploration.py tests/test_expanded_exploration.py
```

Pasaron 11 pruebas de selección, deduplicación, exclusión de éxitos, validación
de dimensiones/conteos externos, límite de concurrencia, pausa, reanudación y
destinos de resultados. Pasaron los `--check` del plan nuevo y del anterior de
12 grafos. Los hashes de los solvers siguen siendo los de la entrega v4
previamente probada; esta preparación no altera los algoritmos.

## Reproducir la preparación

El generador no inicia solvers y exige un directorio de salida nuevo:

```bash
/home/arturo/projects/FHCP-Challenge/.venv/bin/python scripts/prepare_expanded_exploration.py \
  --team-table /home/arturo/projects/FHCP-Challenge/experiments/results/team-evaluation-consolidated-20261117/by-graph.csv \
  --peer-table /home/arturo/Downloads/exito_por_instancia.csv \
  --peer-table '/home/arturo/Downloads/exito_por_instancia (1).csv' \
  --prior-plan /home/arturo/projects/FHCP-Challenge/experiments/configs/near-miss-12-parallel-10x30.json \
  --prior-results /home/arturo/projects/FHCP-Challenge/experiments/results/near-miss-12-8d8c7fdd-0754-4515-ab98-e14548c63ae6 \
  --prior-root /home/arturo/projects/FHCP-Challenge \
  --output-dir experiments/configs/near-miss-expanded-v4-reproduction
```

Este comando generaría otro UUID; para iniciar o reanudar la campaña preparada
se usa su `plan.json` existente, sin regenerarlo.
