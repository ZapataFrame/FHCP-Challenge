# Variantes exploratorias con reparación de ciclos · v4

Se implementaron las mejoras solicitadas en las seis familias. Se priorizó
la validación real de ABC, GA y DE por su cobertura en la evaluación previa.
La [decisión](../decisions/cycle-repair-v4.md) define las políticas y sus límites.

## Qué cambia

| Familia | Opciones nuevas |
| --- | --- |
| ABC | Reparación dirigida a cortes, cierre de tres segmentos/rotaciones y empates acotados sin reiniciar abandono |
| GA | Reparación en inicialización y descendientes, conservando cruce, mutación y elitismo |
| DE | Reparación, recodificación de claves y empates acotados por individuo |
| SA | Reparación de inicialización y vecinos dentro del mismo presupuesto y aceptación de SA |
| AS | Reparación de recorridos antes de depósito de feromonas |
| PSO | Reparación de posiciones, recodificación exacta de claves y velocidad cero tras reparación |

`--repair-steps 64 --repair-threshold 3` activa la reparación; en ABC y DE
se puede añadir `--neutral-limit 20`. Las políticas se identifican mediante
el sufijo `_repair_v4` y el hash `repair_operator_version` del RunRecord.
Sin estas opciones se conserva la búsqueda anterior.

## Comprobación corta con grafos reales

[Protocolo y registros](../../experiments/deliveries/repair-v4-development/final-check.zip)
contienen `graph1`, `graph8`, `graph39`, semillas 3001–3003, ABC/GA/DE,
un proceso, CPU lógica 2 y un hilo nativo, con hasta 2 segundos por solver.
Se alternó el orden de versiones por semilla y se guardaron stdout,
stderr, intención, salida, auditoría y snapshot de fuentes.

| Resultado | Base | v4 |
| --- | ---: | ---: |
| Intentos | 27 | 27 |
| Ciclos certificados | 0 | 0 |
| Errores de algoritmo o evidencia | 0 | 0 |

En los 27 pares, v4 obtuvo menor costo en 8, igual en 17 y mayor en 2.
ABC en `graph8` pasó de costos 2, 3 y 2 a 1, 1 y 1. Eso no es un ciclo
certificado ni demuestra mayor tasa de éxito. Hubo actividad de pruebas
de software durante parte del lote: sus tiempos no sustentan una
comparación de eficiencia. Esta comprobación precede a la evaluación v4 cerrada de #97; sus datos se
mantienen separados de ese corte final.

Los 54 intentos iniciales y tres sondeos de reparación profunda se
conservan en [initial-check.zip](../../experiments/deliveries/repair-v4-development/initial-check.zip) como desarrollo, separados
del lote del código final. No se suman a resultados anteriores.

## Comando de la preparación original (12 grafos)

El checkout de optimización está en:

`/home/arturo/projects/FHCP-Challenge/.tools/solver-repair-v4/`

Usa el entorno existente de la laptop; no necesita reinstalar dependencias.
Comprobar sin lanzar algoritmos:

```bash
cd /home/arturo/projects/FHCP-Challenge/.tools/solver-repair-v4
/home/arturo/projects/FHCP-Challenge/.venv/bin/python scripts/run_parallel_exploration.py --check
```

Ejecutar conectado a corriente:

```bash
systemd-inhibit --what=sleep:idle --mode=block --why="FHCP con reparación v4" /home/arturo/projects/FHCP-Challenge/.venv/bin/python -u scripts/run_parallel_exploration.py
```

Este plan de preparación separado conserva 12 grafos, seis algoritmos, semillas 2001–2010,
30 segundos y cuatro procesos: 720 intentos, unas 1½–2 horas estimadas.
El [plan nuevo](../../experiments/configs/near-miss-12-repair-v4-10x30.json)
guarda los hashes del código optimizado y un UUID distinto. Repetir este
mismo comando reanuda únicamente sus pendientes. `Ctrl+C` conserva los
terminados y registra interrupciones; no repite primarios automáticamente.

El ejecutador muestra el directorio de resultados. Guarda evidencia por
corrida y actualiza tablas tras cada una. El entorno se bloquea para evitar
ejecutar simultáneamente la campaña antigua y esta prueba. Los resultados
de ambas deben analizarse por separado y sin omitir errores.

Para instalar en otra máquina, usar los comandos del README en este
checkout y conservar fuentes, catálogo y plan sin modificaciones. El
coordinador paralelo de esta entrega requiere Linux y afinidad de CPU;
los solvers no dependen de ese coordinador.

## Verificación de software

Las pruebas específicas cubren reparación con costo uno y varios cortes,
cierre de tres segmentos y rotaciones por separado, grafos sin ciclo,
preservación de permutaciones y claves, reproducibilidad, límite de
evaluaciones y tiempo, empates acotados y equivalencia con las opciones
desactivadas en las seis familias. Se comprobó también `--check` sobre el
plan completo de esta prueba. La suite completa terminó con **1,568 pruebas aprobadas y cero fallos**.
[Verificación y hashes](cycle-repair-v4-verification.json) conserva el comando,
el resultado y los hashes de fuentes.

## Cierre experimental

La evaluación ampliada se cerró definitivamente en 2,976 intentos, 11 éxitos,
cinco grafos certificados y cuatro interrupciones. La evidencia y el balance
acumulado de 22 grafos se entregan en #97; no se retomarán las combinaciones
no ejecutadas. Los comandos anteriores documentan la herramienta y no indican
que exista una campaña activa.
