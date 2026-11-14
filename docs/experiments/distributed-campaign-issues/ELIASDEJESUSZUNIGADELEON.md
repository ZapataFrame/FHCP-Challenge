## Overview

Ejecutar por sesiones la cola de @ELIASDEJESUSZUNIGADELEON hasta que el equipo alcance el objetivo global de 60 grafos distintos certificados. No es necesario agotar los 1001 candidatos si se alcanza el objetivo. Ejecutar las seis familias de cada grafo iniciado, incluidos los grafos ya medidos que aparezcan, preservando M6.

- **Responsable:** @ELIASDEJESUSZUNIGADELEON
- **Hito:** campaña completa posterior a M6; separada de #71.
- **Depende para cierre de:** publicación y verificación del ejecutador y del plan compartido.
- **Plan:** `8dc498c9-8d26-4e4b-9149-f7abb9b6f285`; SHA-256 `8f79c1b08d83c65c728c7b8b4160e06b74d8cf0dc3c1c200783777d313ee3501`.
- **Cobertura:** 195 grafos candidatos, seis familias, 15 semillas (1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015); 17550 intentos si se agota la cola.
- **Presupuesto:** 30 s de solver por intento, sin límite de evaluaciones; 90 s externos incluyendo arranque/carga. Techo de búsqueda: 146.25 h, más preparación/guardado; no es una predicción medida.
- **Entregable:** ZIP original con plan, perfil de máquina, snapshot, RunRecords, rutas, stderr, auditorías, sesiones y tablas; checksum SHA-256 del ZIP.

### Grafos asignados

graph5, graph10, graph15, graph21, graph26, graph30, graph35, graph41, graph46, graph52, graph57, graph59, graph64, graph69, graph75, graph81, graph84, graph92, graph97, graph102, graph107, graph109, graph119, graph124, graph127, graph128, graph131, graph135, graph137, graph139, graph143, graph144, graph156, graph157, graph164, graph174, graph175, graph184, graph189, graph195, graph196, graph200, graph201, graph209, graph221, graph230, graph233, graph234, graph243, graph255, graph258, graph261, graph263, graph276, graph282, graph289, graph290, graph294, graph296, graph300, graph304, graph319, graph321, graph326, graph328, graph335, graph343, graph346, graph350, graph363, graph366, graph369, graph373, graph375, graph380, graph387, graph388, graph394, graph400, graph404, graph411, graph418, graph420, graph434, graph445, graph447, graph456, graph458, graph460, graph467, graph469, graph470, graph473, graph474, graph476, graph477, graph483, graph493, graph514, graph517, graph532, graph550, graph556, graph559, graph560, graph568, graph571, graph574, graph577, graph583, graph589, graph590, graph592, graph597, graph599, graph603, graph613, graph621, graph632, graph634, graph635, graph643, graph654, graph655, graph661, graph662, graph664, graph674, graph682, graph692, graph697, graph701, graph702, graph703, graph704, graph709, graph722, graph730, graph737, graph739, graph740, graph742, graph747, graph748, graph753, graph755, graph756, graph761, graph773, graph777, graph779, graph784, graph790, graph792, graph795, graph798, graph800, graph801, graph805, graph816, graph819, graph832, graph833, graph834, graph837, graph841, graph843, graph845, graph858, graph867, graph870, graph876, graph885, graph886, graph890, graph895, graph907, graph915, graph918, graph930, graph933, graph945, graph947, graph948, graph954, graph957, graph958, graph968, graph978, graph980, graph984, graph989, graph993, graph994, graph995

### Comandos

Usar el archivo de plan compartido en lugar de regenerarlo. Sustituir `PLAN.json` por su ruta real. En Linux:

```bash
.venv/bin/python -m src.cli.distributed_campaign check --plan PLAN.json --member ELIASDEJESUSZUNIGADELEON
systemd-inhibit --what=sleep:idle --mode=block --why="Campaña FHCP" .venv/bin/python -u -m src.cli.distributed_campaign run --plan PLAN.json --member ELIASDEJESUSZUNIGADELEON
```

En PowerShell, con el entorno y la misma versión de código:

```powershell
.\.venv\Scripts\python.exe -m src.cli.distributed_campaign check --plan PLAN.json --member ELIASDEJESUSZUNIGADELEON
.\.venv\Scripts\python.exe -u -m src.cli.distributed_campaign run --plan PLAN.json --member ELIASDEJESUSZUNIGADELEON
```

Repetir el mismo comando para reanudar. No editar el plan, borrar intentos ni regenerarlo para el mismo lote. Mantener la terminal y el equipo encendidos; conectar laptops a corriente. Windows inhibe suspensión por inactividad mientras vive el ejecutador; Linux usa el bloqueo anterior. El cierre de tapa, apagado manual y reinicio pueden interrumpirlo.

## Criteria

- [ ] Instalar las versiones fijadas; adjuntar el `check` y verificar la plataforma antes de lanzar el lote completo.
- [ ] Conservar el mismo equipo y código durante el lote; seis algoritmos de cada grafo en el mismo equipo, un proceso a la vez.
- [ ] Conciliar los intentos admitidos y dejar explícitos los candidatos pendientes de la cola de 17550 intentos; documentar errores, timeouts e interrupciones sin borrarlos ni reintentarlos silenciosamente.
- [ ] Conservar todos los candidatos y certificar los éxitos con el validador independiente.
- [ ] Adjuntar ZIP + SHA-256 y las tablas; comprobar su recuperación antes de proponer cierre.
- [ ] Incorporar resultados a la agregación conjunta y explicar límites de comparación entre equipos.
