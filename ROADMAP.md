# Roadmap

Estado inicial: estructura y guías preparadas; investigación y desarrollo algorítmico pendientes. Las fases siguen el enunciado, separando preparación del repositorio y evidencia científica. La investigación tiene responsables e issues de seguimiento; las etapas expresan orden de integración, sin fechas de entrega acordadas.

## M0 — Repository foundation

- [x] README, recursos SVG e integrantes.
- [x] Directorios en inglés y marcadores para carpetas vacías.
- [x] AGENTS.md y cuatro skills locales.
- [x] Enunciado conservado en `docs/sources/assignment.pdf`.

Aceptación: rutas locales resolubles, skills con frontmatter válido y archivos entregables empaquetados. Esto no valida el comportamiento de futuros agentes ni implementa el challenge.

## M1 — Research and technical decisions

- [ ] Fundamentar grafos, ciclos, permutaciones y las seis metaheurísticas con fuentes verificables.
- [ ] Investigar fitness, costo, iteraciones, precisión, recall y F1-score; justificar qué métricas aplican al experimento.
- [ ] Consultar formatos y criterios del FHCP y registrar las instancias seleccionadas.
- [ ] Elegir lenguaje, herramientas y dependencias; documentar instalación y comandos comprobados.
- [ ] Definir contratos comunes de grafo, ruta, solver y resultado; registrar la convención de índices y de cierre.

Aceptación: decisiones trazables en `docs/decisions/`, fuentes registradas y entorno mínimo reproducible. Ninguna decisión de stack se presupone en este scaffold.

### Backlog de investigación

Los temas de la fase 1 del enunciado se distribuyen en seis issues bajo el [milestone M1 — Research and technical decisions](https://github.com/ZapataFrame/FHCP-Challenge/milestone/1). Zapata conserva sus dos temas en issues separados. Cada issue define su documento previsto en `docs/research/`, fuentes verificables y criterios de aceptación; esos documentos todavía no están escritos.

| Etapa | Issue | Responsable | Depende para cierre de |
| --- | --- | --- | --- |
| 01 · Fundamentos | [#1 · Teoría de grafos y ciclos hamiltonianos](https://github.com/ZapataFrame/FHCP-Challenge/issues/1) | César Euresti ([@cesar-upv](https://github.com/cesar-upv)) | — |
| 01 · Fundamentos | [#2 · Algoritmos a investigar: GA, SA, ACO, Bee Colony, DE y PSO](https://github.com/ZapataFrame/FHCP-Challenge/issues/2) | Junior Arturo Vázquez Leonel ([@Arturo2430](https://github.com/Arturo2430)) | — |
| 01 · Fundamentos | [#4 · Formatos y criterios del FHCP Challenge](https://github.com/ZapataFrame/FHCP-Challenge/issues/4) | Diego Eduardo Zapata Aguilar ([@ZapataFrame](https://github.com/ZapataFrame)) | — |
| 02 · Diseño | [#3 · Representación del espacio de búsqueda](https://github.com/ZapataFrame/FHCP-Challenge/issues/3) | Diego Eduardo Zapata Aguilar ([@ZapataFrame](https://github.com/ZapataFrame)) | [#1](https://github.com/ZapataFrame/FHCP-Challenge/issues/1) |
| 02 · Diseño | [#5 · Módulo evolutivo, heurísticas y fitness](https://github.com/ZapataFrame/FHCP-Challenge/issues/5) | Éder Omar Zúñiga Zavala ([@KirbyStone69](https://github.com/KirbyStone69)) | [#2](https://github.com/ZapataFrame/FHCP-Challenge/issues/2), [#3](https://github.com/ZapataFrame/FHCP-Challenge/issues/3) |
| 03 · Síntesis | [#6 · Métricas de evaluación en IA](https://github.com/ZapataFrame/FHCP-Challenge/issues/6) | Elías de Jesús Zúñiga de León ([@ELIASDEJESUSZUNIGADELEON](https://github.com/ELIASDEJESUSZUNIGADELEON)) | [#4](https://github.com/ZapataFrame/FHCP-Challenge/issues/4), [#5](https://github.com/ZapataFrame/FHCP-Challenge/issues/5) |

**Orden de integración:** `stage:01-foundations` reúne fundamentos, revisión de algoritmos y criterios del FHCP; `stage:02-design` integra representación y fitness; `stage:03-synthesis` consolida métricas. Todos pueden comenzar la revisión bibliográfica en paralelo. Las dependencias de cada issue condicionan su cierre, no el inicio de la investigación.

Para incorporar trabajo futuro:

- Reutilizar el hito M1–M6 correspondiente; si se necesita otro, usar el siguiente identificador disponible y definir su aceptación.
- Crear un issue por entregable con **Overview** y **Criteria**, responsable asignado en GitHub, milestone y etiquetas `phase:*`, `area:*` y `stage:*`.
- Enlazar las dependencias con números de issue y reflejar los nuevos issues en este roadmap. Las dependencias se registran en el cuerpo; no son bloqueos automáticos de GitHub.
- Usar la lista del milestone para seguimiento. Al acordar fechas, registrar inicio y fin en los campos de fecha de un GitHub Project con vista Roadmap, y el vencimiento del milestone. No hay un calendario ni un Project creados en esta preparación.
- Vincular cada PR al issue que entrega. Cerrar un issue solo cuando sus criterios tengan evidencia; crear el backlog no completa M1.

La elección del stack, los contratos comunes y la selección final de instancias siguen pendientes dentro de M1. Estos seis issues cubren la investigación asignada y aportan insumos para esas decisiones; no completan por sí solos el hito técnico.

## M2 — Graph loading and validation

- [ ] Implementar lectura del formato realmente seleccionado y conservación de identificadores originales.
- [ ] Implementar validación independiente de ciclos y rechazo de entradas malformadas.
- [ ] Incorporar fixtures pequeños positivos y negativos con resultados conocidos.

Aceptación: pruebas de vértices faltantes/repetidos, aristas inexistentes y cierre incorrecto; lectura de al menos una instancia real. Un fallo de búsqueda no debe etiquetarse como prueba de inexistencia.

## M3 — Genetic baseline

- [ ] Implementar GA, representación y fitness según los contratos de M1.
- [ ] Verificar cruza y mutación, semilla, límites de ejecución y registro de resultados.
- [ ] Proporcionar una ejecución mínima documentada mediante CLI.

Aceptación: ejecución reproducible en fixtures, soluciones aceptadas por el validador independiente y resultados sin datos inventados. No se exige resolver todas las instancias difíciles para completar la implementación.

## M4 — Additional metaheuristics

- [ ] SA con vecindad y enfriamiento documentados.
- [ ] ACO con construcción de rutas y actualización de feromonas documentadas.
- [ ] Bee Colony con variante y operaciones identificadas.
- [ ] DE adaptada explícitamente a permutaciones.
- [ ] PSO adaptado explícitamente a permutaciones.

Aceptación: cada implementación respeta el contrato común, preserva o repara su representación de manera comprobada, respeta el presupuesto y tiene pruebas relevantes. Comparar pequeñas ejecuciones antes de lanzar lotes.

## M5 — Reproducible benchmarking

- [ ] Fijar instancias, semillas, presupuestos y configuraciones antes de comparar.
- [ ] Ejecutar repeticiones; conservar resultados crudos y manifiesto por ejecución.
- [ ] Generar tasas de éxito, tiempos, tablas y gráficos desde los datos guardados.
- [ ] Contrastar con referencias FHCP indicando diferencias de hardware, presupuesto y protocolo.

Aceptación: cada éxito tiene un ciclo validado; los fallos y timeouts aparecen en el denominador; las agregaciones se pueden regenerar y no equiparan condiciones experimentales distintas.

## M6 — LaTeX report and delivery

- [ ] Integrar la plantilla cuando sea proporcionada.
- [ ] Redactar fundamentos, representación, fitness, método experimental, resultados y conclusiones.
- [ ] Integrar bibliografía, tablas y figuras trazables a M5.
- [ ] Compilar e inspeccionar el PDF; documentar el comando real.
- [ ] Comprobar que README describe cómo reproducir la implementación y los experimentos.

Aceptación: código ejecutable, informe comparativo con referencias y PDF revisado. La plantilla pendiente afecta a la maquetación final, no impide investigar ni desarrollar.

## Verification record

2026-10-28: se validaron el frontmatter de las cuatro skills, los enlaces locales Markdown y la presencia de marcadores en carpetas vacías. Los SVG se inspeccionaron visualmente durante la creación del README. No se ejecutaron algoritmos, benchmarks ni compilación LaTeX.

2026-10-28 — preparación del backlog de M1: se corrigieron los acentos de los integrantes y se añadieron las plantillas de issue y PR con Overview y Criteria. Mediante `gh issue create`, `gh label create` y `gh api repos/ZapataFrame/FHCP-Challenge/milestones --method POST` se crearon seis issues asignados a las cinco cuentas verificadas, diez etiquetas y el milestone M1. Se comprobó su persistencia con `gh issue list --repo ZapataFrame/FHCP-Challenge --state all --limit 100 --json number,title,body,assignees,labels,milestone,url` y `gh api repos/ZapataFrame/FHCP-Challenge/milestones/1`; los seis issues conservan responsable, formato, etiquetas y referencias de dependencia correctos. Una comprobación puntual con Python 3 validó enlaces y anclas locales, los nombres corregidos y las secciones de las dos plantillas; `git diff --check` pasó. La investigación sigue pendiente, sin fechas acordadas ni experimentos ejecutados.
