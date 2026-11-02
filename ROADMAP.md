# Roadmap

La preparación del repositorio está completada. M1 está en curso con la entrega documental del issue #4 y el borrador local del #5; la implementación y los experimentos siguen pendientes. No hay fechas de entrega acordadas.

## Etapas

| Hito | Tareas principales | Estado |
| --- | --- | --- |
| M0 · Preparación del repositorio | README, integrantes, estructura, instrucciones y enunciado. | Completado |
| [M1 · Investigación](https://github.com/ZapataFrame/FHCP-Challenge/milestone/1) | Investigar fundamentos, metaheurísticas, representación, fitness y métricas; entregar documentos con fuentes. | En curso; entrega #4 documentada y borrador local #5 preparado |
| [M2 · Definición del problema y dataset](https://github.com/ZapataFrame/FHCP-Challenge/milestone/2) | Acordar stack, contratos, representación y fitness; seleccionar instancias y preparar el entorno. | Pendiente |
| [M3 · Carga de grafos y validación](https://github.com/ZapataFrame/FHCP-Challenge/milestone/3) | Leer instancias FHCP y validar ciclos con pruebas positivas y negativas. | Pendiente |
| [M4 · Algoritmo genético base](https://github.com/ZapataFrame/FHCP-Challenge/milestone/4) | Implementar GA y una ejecución reproducible mediante CLI. | Pendiente |
| [M5 · Metaheurísticas adicionales](https://github.com/ZapataFrame/FHCP-Challenge/milestone/5) | Implementar SA, ACO, Bee Colony, DE y PSO bajo el contrato común. | Pendiente |
| [M6 · Benchmarking reproducible](https://github.com/ZapataFrame/FHCP-Challenge/milestone/6) | Ejecutar comparativas, conservar resultados y generar tablas y gráficos frente a referencias FHCP. | Pendiente |
| [M7 · Informe y entrega](https://github.com/ZapataFrame/FHCP-Challenge/milestone/7) | Integrar la plantilla LaTeX, redactar el informe y verificar el PDF y las instrucciones de reproducción. | Pendiente |

## Investigación

Los seis temas asignados pertenecen a M1. Cada issue contiene el entregable, sus fuentes y los criterios de aceptación.

Formato de entrega: [guía de investigación](docs/research/README.md).

| Tarea | Responsable | Issue |
| --- | --- | --- |
| Teoría de grafos y ciclos hamiltonianos | César Euresti · @cesar-upv | [#1](https://github.com/ZapataFrame/FHCP-Challenge/issues/1) |
| Algoritmos: GA, SA, ACO, Bee Colony, DE y PSO | Junior Arturo Vázquez Leonel · @Arturo2430 | [#2](https://github.com/ZapataFrame/FHCP-Challenge/issues/2) |
| Representación del espacio de búsqueda | Diego Eduardo Zapata Aguilar · @ZapataFrame | [#3](https://github.com/ZapataFrame/FHCP-Challenge/issues/3) |
| Formatos y criterios del FHCP Challenge | Diego Eduardo Zapata Aguilar · @ZapataFrame | [#4](https://github.com/ZapataFrame/FHCP-Challenge/issues/4) |
| Módulo evolutivo, heurísticas y fitness | Eder Omar Zúñiga Zavala · @KirbyStone69 | [#5](https://github.com/ZapataFrame/FHCP-Challenge/issues/5) |
| Métricas de evaluación en IA | Elías de Jesús Zúñiga de León · @ELIASDEJESUSZUNIGADELEON | [#6](https://github.com/ZapataFrame/FHCP-Challenge/issues/6) |

Las tareas de M2–M7 se desglosarán en issues al concretar su alcance. Los criterios de cierre de cada etapa están en su milestone.

El [entregable del issue #4](docs/research/fhcp-challenge.md) incluye fuentes, capturas, inspección documental del archivo oficial y propuestas para M2/M6. La [PR #9](https://github.com/ZapataFrame/FHCP-Challenge/pull/9) registra la entrega y sus correcciones de revisión; el estado de integración y cierre se consulta en la PR y el issue #4. M1 requiere además las otras cinco entregas y sus criterios. No se han completado M2 ni M3 por inspeccionar archivos durante la investigación.

El [entregable del issue #3](docs/research/search-space.md) compara representaciones del grafo y de candidatos, propone índices y cierre, y analiza operadores y validación independiente. Incorpora la teoría del issue #1, integrado mediante la [PR #10](https://github.com/ZapataFrame/FHCP-Challenge/pull/10). La entrega del #3 está integrada mediante la [PR #11](https://github.com/ZapataFrame/FHCP-Challenge/pull/11), por lo que satisface esa dependencia del #5; las convenciones descritas son propuestas para M2, sin contratos aprobados ni implementación.

El [borrador del issue #5](docs/research/evolution-and-fitness.md) conecta codificación, decodificación, evaluación y búsqueda; compara conteo de conexiones faltantes y sus transformaciones, evaluación binaria, ponderación y continuidad como desempate. Incluye ejemplos conceptuales con cierre, validación independiente, fuentes y evidencias. La dependencia #3 está satisfecha mediante la [PR #11](https://github.com/ZapataFrame/FHCP-Challenge/pull/11), ya integrada; para este trabajo se consultó la propuesta #2 en el commit `0642c4f` de `docs/2-metaheuristics`, pendiente de aceptación en la [PR #12](https://github.com/ZapataFrame/FHCP-Challenge/pull/12). El #5 permanece abierto: falta cotejar la versión aceptada de #2 y presentar, revisar e integrar esta entrega. No se ha abierto una PR ni seleccionado el fitness definitivo; esa decisión corresponde a M2.
