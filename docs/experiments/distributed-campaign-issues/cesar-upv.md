## Overview

Ejecutar por sesiones la cola de @cesar-upv hasta que el equipo alcance el objetivo global de 60 grafos distintos certificados. No es necesario agotar los 1001 candidatos si se alcanza el objetivo. Ejecutar las seis familias de cada grafo iniciado, incluidos los grafos ya medidos que aparezcan, preservando M6.

- **Responsable:** @cesar-upv
- **Hito:** campaña completa posterior a M6; separada de #71.
- **Depende para cierre de:** publicación y verificación del ejecutador y del plan compartido.
- **Plan:** `8dc498c9-8d26-4e4b-9149-f7abb9b6f285`; SHA-256 `8f79c1b08d83c65c728c7b8b4160e06b74d8cf0dc3c1c200783777d313ee3501`.
- **Cobertura:** 195 grafos candidatos, seis familias, 15 semillas (1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015); 17550 intentos si se agota la cola.
- **Presupuesto:** 30 s de solver por intento, sin límite de evaluaciones; 90 s externos incluyendo arranque/carga. Techo de búsqueda: 146.25 h, más preparación/guardado; no es una predicción medida.
- **Entregable:** ZIP original con plan, perfil de máquina, snapshot, RunRecords, rutas, stderr, auditorías, sesiones y tablas; checksum SHA-256 del ZIP.

### Grafos asignados

graph3, graph8, graph13, graph18, graph19, graph24, graph33, graph39, graph44, graph50, graph55, graph61, graph62, graph67, graph71, graph72, graph80, graph89, graph100, graph105, graph112, graph116, graph117, graph121, graph125, graph133, graph141, graph148, graph149, graph150, graph153, graph163, graph166, graph170, graph172, graph182, graph192, graph193, graph204, graph207, graph213, graph216, graph218, graph220, graph223, graph228, graph232, graph239, graph240, graph248, graph250, graph253, graph259, graph267, graph271, graph273, graph284, graph309, graph311, graph315, graph324, graph327, graph330, graph336, graph341, graph351, graph354, graph355, graph360, graph364, graph371, graph377, graph378, graph386, graph390, graph398, graph402, graph406, graph410, graph414, graph417, graph421, graph422, graph428, graph432, graph435, graph437, graph442, graph450, graph459, graph468, graph482, graph487, graph488, graph492, graph495, graph497, graph510, graph511, graph513, graph515, graph520, graph521, graph526, graph530, graph534, graph536, graph544, graph547, graph551, graph558, graph562, graph563, graph570, graph579, graph582, graph585, graph593, graph595, graph596, graph598, graph602, graph606, graph609, graph615, graph619, graph627, graph639, graph640, graph646, graph650, graph651, graph656, graph659, graph667, graph675, graph677, graph691, graph699, graph705, graph708, graph710, graph713, graph720, graph727, graph732, graph735, graph741, graph751, graph752, graph759, graph760, graph763, graph768, graph769, graph776, graph793, graph809, graph818, graph824, graph836, graph840, graph844, graph846, graph860, graph864, graph866, graph868, graph873, graph878, graph880, graph889, graph891, graph893, graph897, graph899, graph902, graph905, graph913, graph917, graph922, graph925, graph929, graph939, graph942, graph946, graph951, graph956, graph963, graph971, graph977, graph983, graph988, graph997, graph999

### Comandos

Usar el archivo de plan compartido en lugar de regenerarlo. Sustituir `PLAN.json` por su ruta real. En Linux:

```bash
.venv/bin/python -m src.cli.distributed_campaign check --plan PLAN.json --member cesar-upv
systemd-inhibit --what=sleep:idle --mode=block --why="Campaña FHCP" .venv/bin/python -u -m src.cli.distributed_campaign run --plan PLAN.json --member cesar-upv
```

En PowerShell, con el entorno y la misma versión de código:

```powershell
.\.venv\Scripts\python.exe -m src.cli.distributed_campaign check --plan PLAN.json --member cesar-upv
.\.venv\Scripts\python.exe -u -m src.cli.distributed_campaign run --plan PLAN.json --member cesar-upv
```

Repetir el mismo comando para reanudar. No editar el plan, borrar intentos ni regenerarlo para el mismo lote. Mantener la terminal y el equipo encendidos; conectar laptops a corriente. Windows inhibe suspensión por inactividad mientras vive el ejecutador; Linux usa el bloqueo anterior. El cierre de tapa, apagado manual y reinicio pueden interrumpirlo.

## Criteria

- [ ] Instalar las versiones fijadas; adjuntar el `check` y verificar la plataforma antes de lanzar el lote completo.
- [ ] Conservar el mismo equipo y código durante el lote; seis algoritmos de cada grafo en el mismo equipo, un proceso a la vez.
- [ ] Conciliar los intentos admitidos y dejar explícitos los candidatos pendientes de la cola de 17550 intentos; documentar errores, timeouts e interrupciones sin borrarlos ni reintentarlos silenciosamente.
- [ ] Conservar todos los candidatos y certificar los éxitos con el validador independiente.
- [ ] Adjuntar ZIP + SHA-256 y las tablas; comprobar su recuperación antes de proponer cierre.
- [ ] Incorporar resultados a la agregación conjunta y explicar límites de comparación entre equipos.
