![FHCP Challenge: un ciclo, todos los vértices](assets/header.svg)

# Ciclos Hamiltonianos · FHCP Challenge

**Práctica de algoritmos heurísticos · Aula invertida**

Encontrar una ruta cerrada que visite cada vértice de un grafo exactamente una vez y regrese al origen. Este proyecto busca implementar y comparar metaheurísticas sobre las instancias del **Flinders Hamiltonian Cycle Project (FHCP)**.

[El reto](#el-reto) · [Algoritmos](#algoritmos) · [Evaluación](#evaluación) · [Entregables](#entregables) · [Equipo](#equipo)

> **Estado:** investigación M1 documentada en [seis entregas](ROADMAP.md#investigación), entregas M2 integradas y núcleo de grafos y rutas de M3 implementado para revisión en el #26. Lectores, certificación de ciclos, solvers y experimentos pendientes.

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

La [propuesta de contrato del solver y su resultado](docs/decisions/solver-and-result-contracts.md), issue #19 y [PR #25](https://github.com/ZapataFrame/FHCP-Challenge/pull/25), define la interfaz de una ejecución, sus presupuestos y la evidencia mínima. Sus dependencias #15 y #18 están integradas en `main`; la propuesta está lista para revisión del equipo y todavía no es una API ejecutable.

El entorno mínimo del [issue #15](https://github.com/ZapataFrame/FHCP-Challenge/issues/15), integrado mediante la [PR #24](https://github.com/ZapataFrame/FHCP-Challenge/pull/24), usa Python, NumPy, venv, pip y pytest. La [decisión de stack](docs/decisions/stack-and-tooling.md) compara alternativas, registra versiones, fuentes y limitaciones. Todavía no hay algoritmos implementados ni benchmarks ejecutados.

## Núcleo de grafos y rutas

El [issue #26](https://github.com/ZapataFrame/FHCP-Challenge/issues/26) implementa el grafo CSR inmutable y las conversiones, legalidad y canonicalización de rutas. La [adaptación a Python del contrato](docs/decisions/graph-and-route-contracts.md#adaptación-a-python-del-núcleo-26) describe la API, los tipos y los errores disponibles para las siguientes entregas de M3. Desde la raíz del checkout y con el entorno instalado:

```bash
.venv/bin/python -m pytest -q tests/test_graph.py tests/test_routes.py
```

En Windows, el comando equivalente es `.\.venv\Scripts\python.exe -m pytest -q tests/test_graph.py tests/test_routes.py`. Las pruebas usan grafos sintéticos en memoria, sin leer ni descargar FHCP. Comprueban CSR, mapeo, entradas inválidas, aislamiento de alias y simetrías de rutas. Una ruta legal todavía necesita la certificación independiente de aristas y cierre del #28. La comprobación de este núcleo se realizó en Linux; la evidencia previa de Windows del #15 solo cubre el entorno en su commit original.

## Lectores HCP y TOUR

El [issue #27](https://github.com/ZapataFrame/FHCP-Challenge/issues/27) añade lectores del perfil cerrado FHCP, con errores `ReaderError` que exponen `code`, `line` y `detail`. La [adaptación del contrato](docs/decisions/graph-and-route-contracts.md#adaptación-a-python-de-los-lectores-27) define las firmas y el orden de errores. Aceptan rutas o flujos binarios, conservan los vértices aislados y no reparan entradas inválidas.

Este ejemplo sintético se puede ejecutar desde la raíz con `.venv/bin/python`:

```python
from io import BytesIO
from src.graphs import read_hcp, read_tour, route_to_internal

hcp = b"TYPE:HCP\nDIMENSION:3\nEDGE_DATA_FORMAT:EDGE_LIST\nEDGE_DATA_SECTION\n1 2\n2 3\n3 1\n-1\nEOF\n"
tour = b"TYPE:TOUR\nDIMENSION:3\nTOUR_SECTION\n1\n2\n3\n-1\nEOF\n"
graph = read_hcp(BytesIO(hcp))
labels = read_tour(BytesIO(tour), graph)       # (1, 2, 3), etiquetas externas
route = route_to_internal(graph, labels)      # (0, 1, 2), índices internos
assert route == (0, 1, 2)
```

Leer y convertir no certifica un ciclo: las comprobaciones independientes de aristas y cierre pertenecen al #28. La verificación de hashes y del manifiesto corresponde al #29; la integración sobre la selección real, al #30. El lector conserva las etiquetas de un TOUR aunque su longitud, pertenencia o unicidad sean incorrectas.

Comandos comprobados en Linux, con el entorno instalado:

```bash
.venv/bin/python -m pip check
.venv/bin/python -m pytest -q tests/test_readers.py -W error
.venv/bin/python -m pytest -q -W error
```

Las pruebas de lectores crean entradas sintéticas pequeñas con bytes LF y CRLF, sin descargas ni cambios en `data/raw/`. Comprueban rechazos, precedencia y líneas de error, metadatos y cierre de archivos. Esta entrega no acredita Windows ni resultados de solvers.

## Validador independiente de ciclos

El [issue #28](https://github.com/ZapataFrame/FHCP-Challenge/issues/28) implementa `validate_cycle(graph, route)`, importable desde `src.evaluation`. Devuelve un `CycleValidationResult` inmutable con `valid`, `reason`, `position` y `vertices`. Una aceptación tiene `reason=None`, `position=None` y `vertices=()`; un rechazo conserva el primer fallo del contrato #17 y sus índices internos. Se rechazan primero grafos con menos de tres vértices, después rutas ilegales, aristas consecutivas ausentes y finalmente el cierre ausente. No modifica ni normaliza la ruta, ni consulta fitness, lectores, tours oficiales o solvers.

Desde la raíz del checkout, con el entorno instalado:

```bash
.venv/bin/python -m pytest -q tests/test_cycle_validation.py
```

Las pruebas usan el grafo didáctico del contrato, casos inválidos, un camino conocido sin ciclo hamiltoniano y todos los grafos simples de tres y cuatro vértices con sus permutaciones, contrastados con un conjunto de aristas independiente. Rechazar una ruta no demuestra inexistencia de ciclo. Esta comprobación se ejecutó en Linux; la integración con archivos FHCP corresponde al #30 y sigue pendiente. La suite completa se ejecuta con `.venv/bin/python -m pytest -q`.

## Carga FHCP con procedencia verificada

El [issue #29](https://github.com/ZapataFrame/FHCP-Challenge/issues/29) permite cargar la selección de M2 por ID desde la copia versionada. Desde la raíz del checkout, con el entorno instalado:

```python
from src.graphs import load_fhcp_certificate, load_fhcp_graph

graph = load_fhcp_graph("graph1")
assert (graph.vertex_count(), graph.edge_count()) == (66, 99)

# Paso separado y opcional para comprobación, no para alimentar el solver.
labels = load_fhcp_certificate(graph)
```

La carga conserva ID y SHA-256 en `graph.source` y comprueba dimensión y aristas. El certificado se verifica por separado y devuelve etiquetas externas. Para certificar un ciclo, el consumidor debe convertirlas y pasarlas al validador independiente. La [adaptación del contrato](docs/decisions/graph-and-route-contracts.md#carga-verificada-de-la-selección-fhcp-29) documenta errores y rutas.

Repite las pruebas con `.venv/bin/python -m pytest -q -W error tests/test_fhcp_selection.py`. Se usa `graph1` del checkout y copias temporales para los rechazos, sin descargas.

## Entorno de desarrollo

Requisitos: Git y **CPython 3.14.10 estándar, con GIL, de 64 bits**. NumPy 2.5.4 es la única dependencia de ejecución; las dependencias de pruebas están fijadas en `requirements-dev.txt`. `.python-version` registra la versión elegida, pero este flujo no selecciona ni instala el intérprete automáticamente.

La [publicación oficial de Python](https://www.python.org/downloads/release/python-31410/) ofrece las fuentes y el instalador Windows de 64 bits; la decisión conserva [fuentes y capturas](docs/decisions/stack-and-tooling.md#fuentes-oficiales-y-capturas). Si el Python disponible en Linux tiene otra versión, consulta la [preparación del intérprete aislado](docs/decisions/stack-and-tooling.md#intérprete-aislado-utilizado-en-linux). No reemplaces el Python del sistema.

### Linux: instalación y comprobación ejecutadas

Desde la raíz del checkout y con `python3.14` apuntando a la versión indicada, comprueba primero el intérprete. Si falla la comprobación, detente y corrige la versión antes de crear el entorno.

```bash
python3.14 -c 'import platform, struct, sys, sysconfig; print(platform.python_implementation(), platform.python_version(), struct.calcsize("P") * 8); assert sys.implementation.name == "cpython" and sys.version_info[:3] == (3, 14, 10) and struct.calcsize("P") == 8 and not sysconfig.get_config_var("Py_GIL_DISABLED")'
```

Para una instalación limpia, `.venv` no debe existir; si ya trabajas en otro entorno, usa un checkout nuevo o conserva el anterior con otro nombre. No crees el entorno con `--system-site-packages`.

```bash
python3.14 -m venv .venv
.venv/bin/python -m pip --isolated install --only-binary=:all: pip==26.3
.venv/bin/python -m pip --isolated install --only-binary=:all: -r requirements-dev.txt
.venv/bin/python -m pip check
.venv/bin/python -m pytest -q
.venv/bin/python -m pip freeze --all
```

En el #15 se comprobó esta secuencia en dos entornos nuevos de Linux x86_64; la segunda instalación descargó los paquetes sin caché y produjo el mismo listado de versiones. Su suite original tenía tres pruebas del entorno numérico. En el checkout actual, `pip check` debe indicar que no hay requisitos incompatibles y pytest debe aprobar toda la suite, incluidas las pruebas del núcleo de grafos y rutas. Las verificaciones y limitaciones de cada entrega se registran en su PR; no hay aún comandos de solver ni resultados experimentales.

No hace falta activar el entorno: cada comando usa su propio Python. Para volver a ejecutar las pruebas durante el desarrollo basta con `.venv/bin/python -m pytest -q`.

### Windows: receta ejecutada por Elías

**Responsable: ELIAS DE JESUS ZUÑIGA DE LEON.** Comprobar manualmente significa ejecutar estos pasos en su equipo Windows y adjuntar la salida a la PR. La comprobación en Linux no acredita Windows. No se requiere configurar un servidor ni cambiar políticas de PowerShell.

Elías [reportó la ejecución satisfactoria de esta receta](https://github.com/ZapataFrame/FHCP-Challenge/pull/24#issuecomment-6744109184) sobre `e0976ac8884f0ceac1ac55d2dbd706f1cdb68a81`: tres pruebas aprobadas, `pip check` sin incompatibilidades y todos los pines exactos, incluido `colorama==0.4.6`. La salida completa de su comentario constituye la evidencia de esta comprobación. Los pasos siguientes permiten repetirla.

1. Instala CPython 3.14.10 con el instalador oficial **Windows installer (64-bit)**. Usa la edición estándar y su lanzador `py`.
2. Abre PowerShell en un checkout nuevo del repositorio. Para probar esta propuesta, selecciona la rama de la PR y registra el commit:

```powershell
git fetch origin
git switch --track origin/build/15-stack-and-tooling
git rev-parse HEAD
git status --short
py -3.14 -c "import platform, struct, sys, sysconfig; print(platform.python_implementation(), platform.python_version(), struct.calcsize('P') * 8); assert sys.implementation.name == 'cpython' and sys.version_info[:3] == (3, 14, 10) and struct.calcsize('P') == 8 and not sysconfig.get_config_var('Py_GIL_DISABLED')"
```

Si ya existe la rama local, usa `git switch build/15-stack-and-tooling` y actualízala con `git pull --ff-only`. La comprobación debe imprimir `CPython 3.14.10 64` sin error; si falla, detente. El alias `-3.14` puede seleccionar otro parche instalado: la comprobación exige el parche exacto. Tras integrar la PR, se utilizará `main` actualizado en lugar de la rama de propuesta.

3. Confirma que `.venv` no existe en ese checkout. Ejecuta los comandos siguientes uno por uno y detente ante cualquier error:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip --isolated install --only-binary=:all: pip==26.3
.\.venv\Scripts\python.exe -m pip --isolated install --only-binary=:all: -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m pip freeze --all
.\.venv\Scripts\python.exe -c "import platform, sys; print(platform.platform()); print(sys.version); print('venv:', sys.prefix != sys.base_prefix)"
```

4. Adjunta a la PR el commit, versión de Windows, arquitectura y salidas completas de instalación, `pip check`, pytest y `freeze --all`. Debe pasar toda la suite del commit probado, sin incompatibilidades y con las versiones fijadas; Windows añade `colorama==0.4.6` al listado de Linux. La comprobación original del #15 tenía tres pruebas. Si algo falla, conserva la salida y reporta el error antes de modificar los pines.

Los entornos virtuales y sus cachés no se suben a Git. La ejecución de Windows fue reportada por Elías desde su equipo y aceptada como evidencia en la PR #24, integrada en `main`. El issue #15 está cerrado; las pruebas comprueban el entorno, sin certificar el comportamiento de futuros solvers.

---

**Documento base:** *Práctica - Aula invertida - Algoritmos heurísticos* ([assignment.pdf](docs/sources/assignment.pdf), proporcionado para este trabajo). La preparación del informe en LaTeX corresponde a la organización acordada por el equipo.
