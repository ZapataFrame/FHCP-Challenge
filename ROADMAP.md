# Roadmap

La preparación del repositorio está completada. M1 reúne las seis entregas documentales de los issues #1–#6; su cierre se hace efectivo al integrar la [PR #13](https://github.com/ZapataFrame/FHCP-Challenge/pull/13) y se registra en el [milestone M1](https://github.com/ZapataFrame/FHCP-Challenge/milestone/1). La implementación y los experimentos siguen pendientes. No hay fechas de entrega acordadas.

## Etapas

| Hito | Tareas principales | Estado |
| --- | --- | --- |
| M0 · Preparación del repositorio | README, integrantes, estructura, instrucciones y enunciado. | Completado |
| [M1 · Investigación](https://github.com/ZapataFrame/FHCP-Challenge/milestone/1) | Investigar fundamentos, metaheurísticas, representación, fitness y métricas; entregar documentos con fuentes. | Completado al integrar la [PR #13](https://github.com/ZapataFrame/FHCP-Challenge/pull/13) |
| [M2 · Definición del problema y dataset](https://github.com/ZapataFrame/FHCP-Challenge/milestone/2) | Acordar stack, contratos, representación y fitness; seleccionar instancias y preparar el entorno. | En curso; issues asignados |
| [M3 · Carga de grafos y validación](https://github.com/ZapataFrame/FHCP-Challenge/milestone/3) | Leer instancias FHCP y validar ciclos con pruebas positivas y negativas. | Pendiente |
| [M4 · Algoritmo genético base](https://github.com/ZapataFrame/FHCP-Challenge/milestone/4) | Implementar GA y una ejecución reproducible mediante CLI. | Pendiente |
| [M5 · Metaheurísticas adicionales](https://github.com/ZapataFrame/FHCP-Challenge/milestone/5) | Implementar SA, ACO, Bee Colony, DE y PSO bajo el contrato común. | Pendiente |
| [M6 · Benchmarking reproducible](https://github.com/ZapataFrame/FHCP-Challenge/milestone/6) | Ejecutar comparativas, conservar resultados y generar tablas y gráficos frente a referencias FHCP. | Pendiente |
| [M7 · Informe y entrega](https://github.com/ZapataFrame/FHCP-Challenge/milestone/7) | Integrar la plantilla LaTeX, redactar el informe y verificar el PDF y las instrucciones de reproducción. | Pendiente |

## Investigación

Los seis temas asignados pertenecen a M1. Cada issue contiene el entregable, sus fuentes y los criterios de aceptación.

Formato de entrega: [guía de investigación](docs/research/README.md).

| Tarea | Responsable | Issue | Entrega y PR |
| --- | --- | --- | --- |
| Teoría de grafos y ciclos hamiltonianos | César Euresti · @cesar-upv | [#1](https://github.com/ZapataFrame/FHCP-Challenge/issues/1) | [Documento](docs/research/graph-theory.md) · [PR #10](https://github.com/ZapataFrame/FHCP-Challenge/pull/10) |
| Algoritmos: GA, SA, ACO, Bee Colony, DE y PSO | Junior Arturo Vázquez Leonel · @Arturo2430 | [#2](https://github.com/ZapataFrame/FHCP-Challenge/issues/2) | [Documento](docs/research/metaheuristics.md) · [PR #12](https://github.com/ZapataFrame/FHCP-Challenge/pull/12) |
| Representación del espacio de búsqueda | Diego Eduardo Zapata Aguilar · @ZapataFrame | [#3](https://github.com/ZapataFrame/FHCP-Challenge/issues/3) | [Documento](docs/research/search-space.md) · [PR #11](https://github.com/ZapataFrame/FHCP-Challenge/pull/11) |
| Formatos y criterios del FHCP Challenge | Diego Eduardo Zapata Aguilar · @ZapataFrame | [#4](https://github.com/ZapataFrame/FHCP-Challenge/issues/4) | [Documento](docs/research/fhcp-challenge.md) · [PR #9](https://github.com/ZapataFrame/FHCP-Challenge/pull/9) |
| Módulo evolutivo, heurísticas y fitness | Eder Omar Zúñiga Zavala · @KirbyStone69 | [#5](https://github.com/ZapataFrame/FHCP-Challenge/issues/5) | [Documento](docs/research/evolution-and-fitness.md) · [PR #14](https://github.com/ZapataFrame/FHCP-Challenge/pull/14) |
| Métricas de evaluación en IA | Elías de Jesús Zúñiga de León · @ELIASDEJESUSZUNIGADELEON | [#6](https://github.com/ZapataFrame/FHCP-Challenge/issues/6) | [Documento](docs/research/evaluation-metrics.md) · [PR #13](https://github.com/ZapataFrame/FHCP-Challenge/pull/13) |

Las tareas de M3–M7 se desglosarán en issues al concretar su alcance. Los criterios de cierre de cada etapa están en su milestone.

El [entregable del issue #4](docs/research/fhcp-challenge.md) incluye fuentes, capturas, inspección documental del archivo oficial y propuestas para M2/M6. La [PR #9](https://github.com/ZapataFrame/FHCP-Challenge/pull/9) registra la entrega y sus correcciones de revisión; el estado de integración y cierre se consulta en la PR y el issue #4. El cierre de M1 requiere las seis entregas y los criterios de sus issues. No se han completado M2 ni M3 por inspeccionar archivos durante la investigación.

El [entregable del issue #3](docs/research/search-space.md) compara representaciones del grafo y de candidatos, propone índices y cierre, y analiza operadores y validación independiente. Incorpora la teoría del issue #1, integrado mediante la [PR #10](https://github.com/ZapataFrame/FHCP-Challenge/pull/10). La entrega del #3 está integrada mediante la [PR #11](https://github.com/ZapataFrame/FHCP-Challenge/pull/11), por lo que satisface esa dependencia del #5; las convenciones descritas son propuestas para M2, sin contratos aprobados ni implementación.

El [documento del issue #2](docs/research/metaheuristics.md) introduce las seis metaheurísticas con descripciones, componentes, funcionamiento, características y ejemplos didácticos antes de sus adaptaciones al proyecto. Identifica ABC frente a The Bees Algorithm y propone adaptaciones a permutaciones, incluidas claves reales para DE y PSO. Prioriza libros académicos y un capítulo de manual, con bibliografía, capturas de los pasajes citados y [procedencia de las imágenes](docs/research/evidence/metaheuristics-sources.json). La [PR #12](https://github.com/ZapataFrame/FHCP-Challenge/pull/12) registra la entrega y sus verificaciones; la entrega está integrada en `main` y el issue #2 está cerrado. No se presentan implementaciones ni resultados experimentales.

El [entregable del issue #5](docs/research/evolution-and-fitness.md) conecta codificación, decodificación, evaluación y búsqueda; compara conteo de conexiones faltantes y sus transformaciones, evaluación binaria, ponderación y continuidad como desempate. Incluye ejemplos conceptuales con cierre, validación independiente, fuentes y evidencias. Las dependencias #3 y #2 están satisfechas mediante las [PR #11](https://github.com/ZapataFrame/FHCP-Challenge/pull/11) y [PR #12](https://github.com/ZapataFrame/FHCP-Challenge/pull/12), ya integradas; el documento y el manifiesto de #2 consultados en `0642c4f` coinciden con la versión aceptada. La [PR #14](https://github.com/ZapataFrame/FHCP-Challenge/pull/14) registra la entrega y sus verificaciones; el estado de integración y cierre se consulta en la PR y el issue #5. La selección definitiva del fitness corresponde a M2.

El [entregable del issue #6](docs/research/evaluation-metrics.md) define costo, iteraciones, éxito, tiempo, precisión, recall y F1, con fórmulas, limitaciones y ejemplos conceptuales. Propone evidencia mínima y distingue fallos, timeouts, fitness y validación sin fijar el protocolo de M6. Incorpora #4 y la versión aceptada de #5, integrados mediante las [PR #9](https://github.com/ZapataFrame/FHCP-Challenge/pull/9) y [PR #14](https://github.com/ZapataFrame/FHCP-Challenge/pull/14). La [PR #13](https://github.com/ZapataFrame/FHCP-Challenge/pull/13) registra la entrega, su revisión y las verificaciones de cierre de M1. Las entregas #1–#5 ya están integradas; integrar #13 completa las seis entregas requeridas. El estado de cierre se consulta en el issue #6 y el milestone M1; no se presentan mediciones ni se completan M2–M7.

## Definición del problema y dataset

El [milestone M2](https://github.com/ZapataFrame/FHCP-Challenge/milestone/2) convierte la investigación de M1 en decisiones revisadas para implementar el proyecto.

| Tarea | Responsable | Issue | Depende de |
| --- | --- | --- | --- |
| Acordar stack y preparar el entorno mínimo | Junior Arturo Vázquez Leonel · @Arturo2430 | [#15](https://github.com/ZapataFrame/FHCP-Challenge/issues/15) | — |
| Seleccionar instancias FHCP y registrar procedencia | Diego Eduardo Zapata Aguilar · @ZapataFrame | [#16](https://github.com/ZapataFrame/FHCP-Challenge/issues/16) | — |
| Definir los contratos de grafo y ruta | César Euresti · @cesar-upv | [#17](https://github.com/ZapataFrame/FHCP-Challenge/issues/17) | — |
| Seleccionar el costo o fitness de búsqueda | Eder Omar Zúñiga Zavala · @KirbyStone69 | [#18](https://github.com/ZapataFrame/FHCP-Challenge/issues/18) | #17 |
| Definir el contrato del solver y su resultado | Elías de Jesús Zúñiga de León · @ELIASDEJESUSZUNIGADELEON | [#19](https://github.com/ZapataFrame/FHCP-Challenge/issues/19) | #15, #18 |

Las entregas #15–#18 están integradas en `main`. El #19 tiene sus dependencias satisfechas y se presenta para revisión; su cierre espera aceptar e integrar su propia entrega.

El contrato de grafo y ruta del [#17](https://github.com/ZapataFrame/FHCP-Challenge/issues/17) está integrado mediante la [PR #22](https://github.com/ZapataFrame/FHCP-Challenge/pull/22). El [costo de búsqueda del #18](docs/decisions/fitness.md) está integrado mediante la [PR #23](https://github.com/ZapataFrame/FHCP-Challenge/pull/23), commit `d3bb853`; el issue #18 está cerrado. M2 sigue en curso.

La [propuesta del contrato de solver y resultado del #19](docs/decisions/solver-and-result-contracts.md), presentada para revisión en la [PR #25](https://github.com/ZapataFrame/FHCP-Challenge/pull/25), define entradas, aleatoriedad, presupuestos, parada cooperativa, estados, contadores y evidencia por intento. Se cotejó con el stack #15 integrado mediante la [PR #24](https://github.com/ZapataFrame/FHCP-Challenge/pull/24), commit `4ef50bb`, y conserva #17 y #18. El issue #19 y M2 siguen abiertos hasta completar su revisión e integración. Sus ejemplos son conceptuales, sin solvers ni benchmarking ejecutados.

**Cierre de M2:** cinco entregas revisadas e integradas, decisiones trazables en `docs/decisions/`, selección FHCP con procedencia verificable y entorno mínimo con comandos comprobados. La carga y la validación ejecutables corresponden a M3; el protocolo de comparación, a M6.

El [entorno mínimo del #15](docs/decisions/stack-and-tooling.md) usa CPython 3.14.10, NumPy, venv, pip y pytest, con versiones fijadas y [comandos de instalación](README.md#entorno-de-desarrollo). Se comprobó en dos entornos nuevos de Linux x86_64. ELIAS DE JESUS ZUÑIGA DE LEON [reportó tres pruebas aprobadas, ausencia de conflictos y pines exactos en Windows](https://github.com/ZapataFrame/FHCP-Challenge/pull/24#issuecomment-6744109184) sobre `e0976ac`; la salida publicada fue aceptada como evidencia. La [PR #24](https://github.com/ZapataFrame/FHCP-Challenge/pull/24) está integrada en `main` mediante `4ef50bb` y el issue #15 está cerrado. M2 permanece abierto por la revisión e integración del #19. No se han implementado solvers.
