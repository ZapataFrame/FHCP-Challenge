# Evaluación y resultados

## Entrega final

El [informe final](../deliverables/fhcp-final-delivery/fhcp-report.pdf) y las
[fuentes LaTeX](latex/README.md) se conservan junto con la evidencia publicada.
La evaluación consolidada registra 345 éxitos en 8,806 intentos y 15 grafos
resueltos. Las exploraciones cerradas amplían la unión a 22 grafos certificados;
son protocolos distintos y no se mezclan sus tasas ni tiempos.
Consultar el [corte consolidado](experiments/distributed-evaluation-consolidated.md)
y el [alcance de cierre](decisions/distributed-evaluation-cutoff.md).

## Evaluación distribuida

Las cinco asignaciones originales se cerraron con entregas parciales. Las recetas
siguientes describen el ejecutador y la recuperación histórica; no son una
indicación de reabrir esas campañas. Una evaluación nueva requiere otro plan.

El [plan 10×60](../experiments/configs/distributed-fhcp-10x60.json) reparte los
1,001 grafos entre cinco integrantes. Cada grafo tiene seis algoritmos y diez
semillas (1001–1010), con hasta 60 s de solver por intento y 120 s de cupo externo.
El objetivo es reunir 60 grafos distintos con ciclo certificado; el plan por sí
solo no acredita haberlo conseguido. No es obligatorio agotar toda la cola.

La evaluación existente fija el código en `19ac5eaa46fbacc5a034dae6d14befbf171928db`,
el UUID de campaña `45f464ae-50be-441b-b7ff-a261fba5028e` y el digest canónico del plan
`348df5525871354ff25a60b22ccb8da8d6aba9884de9a3a9b4026feafc0db250`.
Para reanudarla, conservar su checkout, entorno y directorio originales. La
limpieza de documentación no cambia las fuentes del ejecutador, pero tampoco
sustituye la revisión fijada por una revisión nueva de `main`.

Sustituir `ZapataFrame` por el login asignado. Comprobar sin iniciar solvers:

```bash
.venv/bin/python -m src.cli.distributed_campaign check --plan experiments/configs/distributed-fhcp-10x60.json --member ZapataFrame
```

En Linux, iniciar o reanudar una sesión:

```bash
systemd-inhibit --what=sleep:idle --mode=block --why="Evaluación FHCP" .venv/bin/python -u -m src.cli.distributed_campaign run --plan experiments/configs/distributed-fhcp-10x60.json --member ZapataFrame --max-session-minutes 60
```

En Windows, usar `.\.venv\Scripts\python.exe` y omitir `systemd-inhibit`.
`run` revisa recursos y alimentación. El mismo comando reanuda pendientes;
el código 3 indica pausa con trabajo pendiente. Conservar la ruta si se utiliza
`--output`. Las interrupciones y errores no se borran ni repiten automáticamente.
El código 0 indica que se conciliaron los intentos, no que todos encontraron ciclo.

### Responsables y entrega

| Responsable | Issue | Grafos | Entrega |
| --- | --- | ---: | --- |
| Junior Arturo Vázquez Leonel · @Arturo2430 | [#83](https://github.com/ZapataFrame/FHCP-Challenge/issues/83) | 220 | [Arturo](https://drive.google.com/drive/folders/1C7I1EFX8XKfGWad7hfwDaBPZybBsqSKZ) |
| Diego Eduardo Zapata Aguilar · @ZapataFrame | [#84](https://github.com/ZapataFrame/FHCP-Challenge/issues/84) | 196 | [Zapata](https://drive.google.com/drive/folders/1CvuyOAML9oLtvmFrB-rIOGorJOliTwF_) |
| César Euresti · @cesar-upv | [#85](https://github.com/ZapataFrame/FHCP-Challenge/issues/85) | 195 | [Cesar](https://drive.google.com/drive/folders/1sYY6HrJQUxUdfW4p6QDTnwCBs8hAOv1-) |
| Eder Omar Zúñiga Zavala · @KirbyStone69 | [#86](https://github.com/ZapataFrame/FHCP-Challenge/issues/86) | 195 | [Eder](https://drive.google.com/drive/folders/1GO8g4-chyUJnl6u7ah-2Bjfq6mdfAd3A) |
| Elías de Jesús Zúñiga de León · @ELIASDEJESUSZUNIGADELEON | [#87](https://github.com/ZapataFrame/FHCP-Challenge/issues/87) | 195 | [Elias](https://drive.google.com/drive/folders/1uNyBfrIoGtrQIRzPa-XLjbJPOGR2j7ut) |

Las listas exactas están en el plan. Empaquetar el directorio real del lote
con `python -m src.cli.distributed_campaign pack --input RUTA_LOTE --output RUTA_ZIP`.
El ZIP y su `.sha256` se generan sin sobrescribir entregas anteriores. Subirlos
manualmente junto con `summary.md`, `summary.csv` y `summary.json` a la carpeta
correspondiente. Los enlaces son los destinos registrados; sus permisos actuales
no se comprobaron durante esta limpieza.

Tras extraer entregas en directorios separados, `combine --plan RUTA_PLAN
--inputs RUTA_LOTE_1 RUTA_LOTE_2 --output RUTA_NUEVA` verifica plan, fuentes,
hashes y candidatos. Invocarlo mediante `python -m src.cli.distributed_campaign`.
Conservar errores en el denominador y equipos como estratos separados.

## Resultados M6 v3

La campaña `e390b61f-aae4-4248-ba71-4467920d7bac` conserva 1,044 procesos
completos. Es una campaña anterior, separada de la evaluación distribuida.
Los siguientes valores proceden de sus artefactos versionados.

El [resumen medido](../experiments/results/e390b61f-aae4-4248-ba71-4467920d7bac/campaign-summary.md)
incluye resultados por instancia/familia, selección de parámetros, duración y
limitaciones. El [manifiesto](../experiments/results/e390b61f-aae4-4248-ba71-4467920d7bac/manifest.json)
enlaza las cinco fases con sus lotes y análisis originales.

| Fase | Procesos | Agotamiento de evaluaciones | Límite temporal cooperativo | Éxitos |
| --- | ---: | ---: | ---: | ---: |
| Comprobación inicial | 12 | 12 | 0 | 0 |
| Ajuste | 120 | 67 | 53 | 0 |
| Evaluación | 720 | 270 | 450 | 0 |
| Escala | 180 | 0 | 180 | 0 |
| Verificación de reproducibilidad | 12 | 12 | 0 | 0 |

Los 900 primarios de evaluación/escala tuvieron cero éxitos certificados, sin
errores de ejecución ni timeouts externos. Todos permanecen en sus denominadores.
Los seis pares de reproducibilidad coincidieron. La duración de pared fue
7 h 01 min 36 s, incluidas pausas; la suma de procesos fue 6 h 49 min 33 s.
No hay una familia ganadora por tasa de éxito y no se concluye no hamiltonicidad.

Se conservaron dos incidencias de swap en ajuste y dos de alimentación en
evaluación. No se sustituyeron sus intentos. El vaciado temporal de zram y su
reactivación se realizaron mientras la campaña estaba pausada; el siguiente
preflight conservado registra ambos contadores en 491. Las muestras no permiten
atribuir el intercambio a un proceso concreto ni cuantificar toda la interferencia.
La campaña usa nueve instancias seleccionadas; no representa los 1,001 grafos.

## Archivos de respaldo y disponibilidad

Los crudos completos se conservan fuera de Git. El
[índice original](../experiments/results/e390b61f-aae4-4248-ba71-4467920d7bac/archive-index-732914c2-7124-4bf1-bd13-b7ec6ce60a9e.json)
declara los cinco `.tar.gz`, sus rutas, hashes, cantidad de miembros y manifiestos.
[artifact-access.json](../experiments/results/e390b61f-aae4-4248-ba71-4467920d7bac/artifact-access.json)
registra `available`, el enlace de carpeta y los cinco enlaces individuales.
La carpeta y sus archivos permiten lectura con una cuenta `upv.edu.mx`.
Se comprobaron nombres y tamaños contra el inventario local. Los hashes SHA-256
del índice permiten verificar cada archivo al recuperar la evidencia.

Para recuperar los archivos, abrir la carpeta o el enlace individual desde
`artifact-access.json`, iniciar sesión con la cuenta institucional y usar la
opción de descarga de Drive. Conservar sus nombres originales y colocarlos
en las rutas de la receta siguiente.

## Recuperación sin ejecutar búsqueda

Usar el entorno fijado en el README. El
commit de ejecución `2299403` está en su historial. Para conservar los hashes al
clonar desde Windows, usar `git -c core.autocrlf=false clone ...`; el coordinador
y los comandos siguientes se verifican en Linux.

Después de descargar los cinco archivos, colocarlos con sus nombres originales en:

```text
experiments/results/e390b61f-aae4-4248-ba71-4467920d7bac/archives/
```

Restaurar los cinco lotes, sus registros, historiales y análisis:

```bash
.venv/bin/python -m src.cli.benchmark_archive restore experiments/results/e390b61f-aae4-4248-ba71-4467920d7bac/archive-index-732914c2-7124-4bf1-bd13-b7ec6ce60a9e.json
```

No ejecutar `benchmark_campaign run` para consultar resultados ni para regenerar
figuras: la campaña ya está completa. El respaldo restaura los bytes originales;
la regeneración siguiente crea un UUID de análisis nuevo y conserva el anterior.

## Regeneración de evaluación y escala

Después de restaurar los crudos:

```bash
.venv/bin/python -m src.cli.benchmark_analysis experiments/results/67191556-cc8d-4612-9517-e9b4cd0a2340/manifest.json
.venv/bin/python -m src.cli.benchmark_analysis experiments/results/22560abf-18ec-4dab-87a9-8e1141f7ed05/manifest.json
```

Cada comando imprime el directorio nuevo con tablas CSV/JSON, procedencia por
intento y figuras PNG/SVG. Los análisis originales versionados son
`d3dcccf3-160d-412a-8d57-f7a0e101ec93` para evaluación y
`2953975a-1886-4c9a-8e89-23c76c2355fd` para escala. El manifiesto de campaña
identifica además los análisis de comprobación inicial, ajuste y verificación.


## Evidencia anterior y protocolos

Los lotes de humo v1/v2 y el ajuste parcial v2 se conservan como estratos
históricos; no son evaluación v3. La campaña v2
`2c45d216-217a-4a5e-9592-5bc0c1492359` quedó incompleta con 12 ensayos de humo y
2 de ajuste; no permite elegir configuraciones ganadoras.

Los tres [protocolos M6](decisions/README.md) y los catálogos conservan sus bytes
y rutas porque el ejecutador y la congelación comprueban sus hashes. Los planes
`benchmark-v1.json`, `benchmark-v2.json`, `benchmark-v3.json` y el plan histórico
`distributed-fhcp-15x30.json` permanecen por compatibilidad y trazabilidad.
Para nuevos experimentos usar un plan nuevo, sin reescribir evidencia anterior.

El análisis del humo puede regenerarse con:

```bash
.venv/bin/python -m src.cli.benchmark_analysis experiments/results/972e2ae0-f2f3-4375-91b7-ef10e9641b10/manifest.json
```

Las comparaciones deben declarar instancias, semillas, configuración, presupuesto,
entorno y versión; separar ajuste y evaluación; conservar errores y timeouts;
y distinguir tiempo hasta éxito del tiempo consumido al agotar el presupuesto.
La comparación externa y el informe final requieren evidencia adicional.
