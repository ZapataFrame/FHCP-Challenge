![FHCP Challenge: un ciclo, todos los vértices](assets/header.svg)

# Ciclos Hamiltonianos · FHCP Challenge

**Práctica de algoritmos heurísticos · Aula invertida**

Encontrar una ruta cerrada que visite cada vértice de un grafo exactamente una vez y regrese al origen. Este proyecto busca implementar y comparar metaheurísticas sobre las instancias del **Flinders Hamiltonian Cycle Project (FHCP)**.

[El reto](#el-reto) · [Algoritmos](#algoritmos) · [Evaluación](#evaluación) · [Entregables](#entregables) · [Equipo](#equipo)

> **Estado:** investigación M1 documentada en [seis entregas](ROADMAP.md#investigación); su cierre tras integrar la PR #13 se registra en el [milestone M1](https://github.com/ZapataFrame/FHCP-Challenge/milestone/1). Implementación, experimentos y resultados pendientes.

## El reto

Dado un grafo de **n vértices**, encontrar un ciclo de **n aristas** que recorra todos los vértices sin repetirlos, salvo el retorno al origen. Cada par consecutivo de la ruta, incluido el cierre, debe corresponder a una arista del grafo.

Se trabajará con el [FHCP Challenge Set](https://sites.flinders.edu.au/flinders-hamiltonian-cycle-project/fhcp-challenge-set/), el conjunto público indicado en la práctica. La representación de las soluciones y los operadores deberán conservar permutaciones válidas; además, se comprobará que la ruta encontrada constituya un ciclo del grafo.

## Ruta de trabajo

![Cuatro fases: investigar, definir, implementar y evaluar](assets/workflow.svg)

1. **Investigar.** Fundamentar teoría de grafos, ciclos hamiltonianos, representación por permutaciones, heurísticas y funciones de evaluación. Revisar costo computacional, iteraciones, precisión, recall y F1-score, así como los formatos y criterios de benchmarking del FHCP.
2. **Definir.** Establecer la representación del grafo y de las rutas, la función de costo o fitness y la selección de instancias del dataset.
3. **Implementar.** Desarrollar las metaheurísticas y validar las soluciones propuestas.
4. **Evaluar.** Comparar desempeño, contrastar con referencias del FHCP y documentar conclusiones.

## Algoritmos

| Metaheurística | Enfoque de la implementación |
| --- | --- |
| **Algoritmos genéticos (GA)** | Base de control: población de rutas, cruza y mutación. |
| **Recocido simulado (SA)** | Intercambios de vértices y aceptación probabilística de soluciones peores durante el enfriamiento. |
| **Colonia de hormigas (ACO)** | Construcción de rutas guiada por feromonas y heurísticas. |
| **Colonia de abejas (Bee Colony)** | Exploración y búsqueda local mediante cooperación de agentes. |
| **Evolución diferencial (DE)** | Adaptación de sus operadores al espacio discreto de permutaciones. |
| **Enjambre de partículas (PSO)** | Búsqueda colectiva adaptada a la representación de rutas. |

## Evaluación

La comparación se centrará en la **tasa de éxito al encontrar un ciclo completo** y el **tiempo computacional**, acompañados de iteraciones y validación de las rutas.

El informe incluirá tablas y gráficos por algoritmo, un contraste con resultados oficiales o algoritmos reportados en el FHCP y un análisis de las dificultades de las instancias. Se documentarán las condiciones experimentales para interpretar la comparación.

**Precisión, recall y F1-score** forman parte de la investigación solicitada. Su uso experimental deberá justificarse definiendo qué constituye un caso positivo; no se asumirán como equivalentes a la tasa de éxito.

## Entregables

- [ ] Código ejecutable que cargue grafos del FHCP, ejecute las metaheurísticas y devuelva un arreglo de vértices como solución propuesta.
- [ ] Fundamentación del grafo, sus vértices y el ciclo hamiltoniano.
- [ ] Descripción de la representación y de la función de evaluación.
- [ ] Tablas y gráficos comparativos de tasa de éxito y tiempo computacional.
- [ ] Benchmarking frente a referencias del FHCP.
- [ ] Conclusiones sobre las metaheurísticas y los cuellos de botella encontrados.
- [ ] Informe técnico en LaTeX, con la plantilla que se incorporará posteriormente.

## Equipo

- Diego Eduardo Zapata Aguilar
- Junior Arturo Vázquez Leonel
- César Euresti
- Eder Omar Zúñiga Zavala
- Elías de Jesús Zúñiga de León

La [fase de investigación del roadmap](ROADMAP.md#investigación) detalla los temas asignados, las cuentas de GitHub y los issues de seguimiento.

## Desarrollo con agentes

Las instrucciones del proyecto están en [AGENTS.md](AGENTS.md) y las etapas con sus issues de seguimiento en [ROADMAP.md](ROADMAP.md). Las skills locales se encuentran en `.agents/skills/`. Los commits siguen la [convención Conventional Commits](AGENTS.md#commit-convention).

La [guía de contribución](CONTRIBUTING.md) explica el flujo de ramas, commits y pull requests, además del seguimiento de issues y revisiones desde la interfaz web o GitHub CLI.

El [borrador de contrato del solver y su resultado](docs/decisions/solver-and-result-contracts.md), issue #19, propone la interfaz de una ejecución, sus presupuestos y la evidencia mínima. Su aceptación depende de integrar el stack #15 y completar la revisión del equipo; todavía no es una API ejecutable.

El repositorio contiene la estructura inicial y los recursos de documentación. El lenguaje, las dependencias y los comandos ejecutables se definirán durante el primer hito técnico; todavía no hay algoritmos implementados ni benchmarks ejecutados.

---

**Documento base:** *Práctica - Aula invertida - Algoritmos heurísticos* ([assignment.pdf](docs/sources/assignment.pdf), proporcionado para este trabajo). La preparación del informe en LaTeX corresponde a la organización acordada por el equipo.
