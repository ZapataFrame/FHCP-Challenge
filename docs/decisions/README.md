# Protocolos y contratos

Esta carpeta conserva las entradas congeladas consumidas por la carga de datos y
las campañas, además de los contratos de reparación y cierre de la entrega final.
Las entradas siguientes mantienen rutas y bytes para comprobar hashes y recuperar
resultados anteriores:

- `fhcp-instances.json`: selección original de nueve grafos y sus certificados.
- `fhcp-catalog.json`: catálogo completo de 1,001 grafos.
- `benchmark-protocol.md`, `benchmark-protocol-v2.md`, `benchmark-protocol-v3.md`:
  protocolos originales utilizados por las configuraciones M6 y la congelación.

Los contratos actuales de [reparación de ciclos](cycle-repair-v4.md) y
[cierre de evaluación](distributed-evaluation-cutoff.md) se conservan junto con
la evidencia y el informe final publicados.

Los protocolos son documentos históricos inmutables. Sus estados y enlaces
internos describen el checkout original, anterior a la limpieza. La documentación
retirada puede consultarse en el [árbol de esa revisión](https://github.com/ZapataFrame/FHCP-Challenge/tree/c8931a4/docs).
No editar los protocolos para actualizar esos enlaces: cambiaría sus hashes.

Para uso actual, consultar [uso](../usage.md) y [evaluación](../evaluation.md).
