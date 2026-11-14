## Overview

Ejecutar por sesiones la cola de @KirbyStone69 hasta que el equipo alcance el objetivo global de 60 grafos distintos certificados. No es necesario agotar los 1001 candidatos si se alcanza el objetivo. Ejecutar las seis familias de cada grafo iniciado, incluidos los grafos ya medidos que aparezcan, preservando M6.

- **Responsable:** @KirbyStone69
- **Hito:** campaña completa posterior a M6; separada de #71.
- **Depende para cierre de:** publicación y verificación del ejecutador y del plan compartido.
- **Plan:** `8dc498c9-8d26-4e4b-9149-f7abb9b6f285`; SHA-256 `8f79c1b08d83c65c728c7b8b4160e06b74d8cf0dc3c1c200783777d313ee3501`.
- **Cobertura:** 195 grafos candidatos, seis familias, 15 semillas (1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015); 17550 intentos si se agota la cola.
- **Presupuesto:** 30 s de solver por intento, sin límite de evaluaciones; 90 s externos incluyendo arranque/carga. Techo de búsqueda: 146.25 h, más preparación/guardado; no es una predicción medida.
- **Entregable:** ZIP original con plan, perfil de máquina, snapshot, RunRecords, rutas, stderr, auditorías, sesiones y tablas; checksum SHA-256 del ZIP.

### Grafos asignados

graph4, graph9, graph14, graph20, graph25, graph29, graph34, graph40, graph45, graph51, graph56, graph63, graph68, graph73, graph74, graph79, graph91, graph95, graph101, graph106, graph110, graph118, graph122, graph123, graph129, graph134, graph136, graph142, graph145, graph155, graph159, graph167, graph171, graph173, graph183, graph187, graph194, graph198, graph205, graph208, graph214, graph219, graph222, graph227, graph229, graph235, graph241, graph247, graph249, graph260, graph265, graph269, graph274, graph278, graph281, graph285, graph287, graph291, graph293, graph302, graph308, graph312, graph317, graph320, graph325, graph329, graph334, graph340, graph342, graph344, graph349, graph353, graph356, graph365, graph372, graph376, graph379, graph383, graph384, graph385, graph399, graph405, graph409, graph412, graph416, graph424, graph426, graph430, graph431, graph439, graph440, graph446, graph453, graph466, graph472, graph475, graph480, graph481, graph489, graph494, graph500, graph503, graph505, graph506, graph509, graph516, graph522, graph525, graph541, graph543, graph549, graph552, graph561, graph564, graph567, graph576, graph578, graph584, graph587, graph591, graph594, graph601, graph605, graph611, graph614, graph616, graph620, graph631, graph641, graph642, graph645, graph658, graph666, graph672, graph676, graph679, graph681, graph685, graph686, graph690, graph693, graph698, graph706, graph719, graph721, graph726, graph729, graph734, graph736, graph745, graph758, graph765, graph774, graph786, graph788, graph791, graph804, graph807, graph808, graph811, graph812, graph813, graph828, graph829, graph835, graph838, graph861, graph862, graph872, graph874, graph877, graph879, graph883, graph894, graph896, graph901, graph909, graph911, graph916, graph926, graph928, graph940, graph944, graph953, graph955, graph962, graph967, graph970, graph973, graph974, graph975, graph981, graph985, graph992, graph998

### Comandos

Usar el archivo de plan compartido en lugar de regenerarlo. Sustituir `PLAN.json` por su ruta real. En Linux:

```bash
.venv/bin/python -m src.cli.distributed_campaign check --plan PLAN.json --member KirbyStone69
systemd-inhibit --what=sleep:idle --mode=block --why="Campaña FHCP" .venv/bin/python -u -m src.cli.distributed_campaign run --plan PLAN.json --member KirbyStone69
```

En PowerShell, con el entorno y la misma versión de código:

```powershell
.\.venv\Scripts\python.exe -m src.cli.distributed_campaign check --plan PLAN.json --member KirbyStone69
.\.venv\Scripts\python.exe -u -m src.cli.distributed_campaign run --plan PLAN.json --member KirbyStone69
```

Repetir el mismo comando para reanudar. No editar el plan, borrar intentos ni regenerarlo para el mismo lote. Mantener la terminal y el equipo encendidos; conectar laptops a corriente. Windows inhibe suspensión por inactividad mientras vive el ejecutador; Linux usa el bloqueo anterior. El cierre de tapa, apagado manual y reinicio pueden interrumpirlo.

## Criteria

- [ ] Instalar las versiones fijadas; adjuntar el `check` y verificar la plataforma antes de lanzar el lote completo.
- [ ] Conservar el mismo equipo y código durante el lote; seis algoritmos de cada grafo en el mismo equipo, un proceso a la vez.
- [ ] Conciliar los intentos admitidos y dejar explícitos los candidatos pendientes de la cola de 17550 intentos; documentar errores, timeouts e interrupciones sin borrarlos ni reintentarlos silenciosamente.
- [ ] Conservar todos los candidatos y certificar los éxitos con el validador independiente.
- [ ] Adjuntar ZIP + SHA-256 y las tablas; comprobar su recuperación antes de proponer cierre.
- [ ] Incorporar resultados a la agregación conjunta y explicar límites de comparación entre equipos.
