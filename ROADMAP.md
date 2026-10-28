# Roadmap

Estado inicial: estructura y guías preparadas; desarrollo algorítmico pendiente. Las fases siguen el enunciado, separando preparación del repositorio y evidencia científica. No representan un calendario ni asignan integrantes a tareas.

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

## M2 — Graph loading and validation

Dataset incorporado el 2026-10-28: 1001 instancias en `data/raw/FHCPCS/` y 1001 archivos de soluciones en `data/raw/FHCPCS_sols/`, conservados sin modificar. Se comprobaron conteos y tamaños con `find`, `wc -l` y `du -sh`; la correspondencia de nombres y el tamaño máximo se comprobaron con Python estándar. Se revisó el contenido preparado mediante `git diff --cached` y `git diff --cached --check`. El chequeo detectó finales CRLF en los originales y un espacio final en `COMMENT : ` de cada solución; se conservaron para no alterar los datos. `git diff --cached --check -- ROADMAP.md data/raw/README.md` pasó sin incidencias. Estas comprobaciones permiten versionar los archivos; no validan grafos ni ciclos ni completan el hito.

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
