## Overview

Ejecutar por sesiones la cola de @ZapataFrame hasta que el equipo alcance el objetivo global de 60 grafos distintos certificados. No es necesario agotar los 1001 candidatos si se alcanza el objetivo. Ejecutar las seis familias de cada grafo iniciado, incluidos los grafos ya medidos que aparezcan, preservando M6.

- **Responsable:** @ZapataFrame
- **Hito:** campaña completa posterior a M6; separada de #71.
- **Depende para cierre de:** publicación y verificación del ejecutador y del plan compartido.
- **Plan:** `8dc498c9-8d26-4e4b-9149-f7abb9b6f285`; SHA-256 `8f79c1b08d83c65c728c7b8b4160e06b74d8cf0dc3c1c200783777d313ee3501`.
- **Cobertura:** 196 grafos candidatos, seis familias, 15 semillas (1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015); 17640 intentos si se agota la cola.
- **Presupuesto:** 30 s de solver por intento, sin límite de evaluaciones; 90 s externos incluyendo arranque/carga. Techo de búsqueda: 147.00 h, más preparación/guardado; no es una predicción medida.
- **Entregable:** ZIP original con plan, perfil de máquina, snapshot, RunRecords, rutas, stderr, auditorías, sesiones y tablas; checksum SHA-256 del ZIP.

### Grafos asignados

graph2, graph7, graph12, graph17, graph23, graph28, graph32, graph37, graph43, graph49, graph54, graph60, graph66, graph70, graph76, graph78, graph83, graph87, graph88, graph90, graph94, graph99, graph104, graph111, graph114, graph140, graph147, graph152, graph158, graph161, graph162, graph165, graph169, graph179, graph181, graph186, graph191, graph197, graph203, graph206, graph211, graph215, graph224, graph225, graph226, graph238, graph242, graph246, graph254, graph256, graph262, graph264, graph268, graph270, graph279, graph283, graph298, graph299, graph301, graph306, graph307, graph313, graph318, graph332, graph337, graph345, graph348, graph352, graph358, graph361, graph367, graph370, graph374, graph382, graph396, graph397, graph403, graph407, graph415, graph423, graph433, graph443, graph449, graph452, graph455, graph461, graph465, graph471, graph479, graph486, graph491, graph496, graph499, graph502, graph507, graph512, graph518, graph519, graph523, graph528, graph529, graph531, graph537, graph538, graph539, graph540, graph542, graph548, graph554, graph555, graph565, graph573, graph581, graph588, graph600, graph604, graph610, graph617, graph623, graph624, graph629, graph633, graph636, graph638, graph648, graph649, graph653, graph657, graph663, graph665, graph668, graph671, graph680, graph683, graph687, graph688, graph695, graph696, graph711, graph724, graph733, graph738, graph744, graph764, graph766, graph772, graph775, graph778, graph780, graph783, graph787, graph796, graph802, graph806, graph814, graph815, graph820, graph822, graph823, graph826, graph842, graph847, graph849, graph850, graph851, graph852, graph854, graph856, graph869, graph875, graph884, graph898, graph900, graph904, graph906, graph919, graph921, graph923, graph931, graph934, graph935, graph943, graph949, graph950, graph952, graph959, graph960, graph965, graph966, graph972, graph976, graph982, graph986, graph991, graph1000, graph1001

### Comandos

Usar el archivo de plan compartido en lugar de regenerarlo. Sustituir `PLAN.json` por su ruta real. En Linux:

```bash
.venv/bin/python -m src.cli.distributed_campaign check --plan PLAN.json --member ZapataFrame
systemd-inhibit --what=sleep:idle --mode=block --why="Campaña FHCP" .venv/bin/python -u -m src.cli.distributed_campaign run --plan PLAN.json --member ZapataFrame
```

En PowerShell, con el entorno y la misma versión de código:

```powershell
.\.venv\Scripts\python.exe -m src.cli.distributed_campaign check --plan PLAN.json --member ZapataFrame
.\.venv\Scripts\python.exe -u -m src.cli.distributed_campaign run --plan PLAN.json --member ZapataFrame
```

Repetir el mismo comando para reanudar. No editar el plan, borrar intentos ni regenerarlo para el mismo lote. Mantener la terminal y el equipo encendidos; conectar laptops a corriente. Windows inhibe suspensión por inactividad mientras vive el ejecutador; Linux usa el bloqueo anterior. El cierre de tapa, apagado manual y reinicio pueden interrumpirlo.

## Criteria

- [ ] Instalar las versiones fijadas; adjuntar el `check` y verificar la plataforma antes de lanzar el lote completo.
- [ ] Conservar el mismo equipo y código durante el lote; seis algoritmos de cada grafo en el mismo equipo, un proceso a la vez.
- [ ] Conciliar los intentos admitidos y dejar explícitos los candidatos pendientes de la cola de 17640 intentos; documentar errores, timeouts e interrupciones sin borrarlos ni reintentarlos silenciosamente.
- [ ] Conservar todos los candidatos y certificar los éxitos con el validador independiente.
- [ ] Adjuntar ZIP + SHA-256 y las tablas; comprobar su recuperación antes de proponer cierre.
- [ ] Incorporar resultados a la agregación conjunta y explicar límites de comparación entre equipos.
