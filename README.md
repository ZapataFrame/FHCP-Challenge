<p align="center">
  <img src="assets/header.svg" alt="FHCP Challenge: búsqueda de ciclos hamiltonianos" width="100%">
</p>

# FHCP Challenge

Búsqueda de ciclos hamiltonianos con seis metaheurísticas sobre los **1,001 grafos del Flinders Hamiltonian Cycle Project**. Incluye carga de instancias, validación independiente de ciclos y herramientas para comparar resultados reproducibles.

[Uso y arquitectura](docs/usage.md) · [Evaluación y resultados](docs/evaluation.md) · [Informe final](deliverables/fhcp-final-delivery/fhcp-report.pdf) · [Enunciado](docs/sources/assignment.pdf)

## Algoritmos

| GA | SA | AS | ABC | DE | PSO |
|:--:|:--:|:--:|:--:|:--:|:--:|
| Genético | Recocido simulado | Colonia de hormigas | Colonia de abejas | Evolución diferencial | Enjambre de partículas |

## Instalación

Requiere **CPython 3.14.10 de 64 bits**. Desde la raíz del repositorio, en Linux:

```bash
python3.14 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
```

En Windows, crea el entorno con `py -3.14 -m venv .venv` y utiliza `.\.venv\Scripts\python.exe` en lugar de `.venv/bin/python`.

## Ejecutar

```bash
.venv/bin/python -m src.cli --instance graph1 --algorithm ga --seed 1001 \
  --population-size 50 --tournament-size 3 --max-evaluations 1000
```

Devuelve un JSON con la ruta candidata, costo, validación, tiempo y contadores. Un agotamiento del presupuesto no demuestra que el grafo carezca de ciclo hamiltoniano.

```bash
.venv/bin/python -m pytest -q
```

## Equipo

Diego Eduardo Zapata Aguilar · Junior Arturo Vázquez Leonel · César Euresti · Eder Omar Zúñiga Zavala · Elías de Jesús Zúñiga de León
