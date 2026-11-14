## Overview

Ejecutar por sesiones la cola de @Arturo2430 hasta que el equipo alcance el objetivo global de 60 grafos distintos certificados. No es necesario agotar los 1001 candidatos si se alcanza el objetivo. Ejecutar las seis familias de cada grafo iniciado, incluidos los grafos ya medidos que aparezcan, preservando M6.

- **Responsable:** @Arturo2430
- **Hito:** campaña completa posterior a M6; separada de #71.
- **Depende para cierre de:** publicación y verificación del ejecutador y del plan compartido.
- **Plan:** `8dc498c9-8d26-4e4b-9149-f7abb9b6f285`; SHA-256 `8f79c1b08d83c65c728c7b8b4160e06b74d8cf0dc3c1c200783777d313ee3501`.
- **Cobertura:** 220 grafos candidatos, seis familias, 15 semillas (1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015); 19800 intentos si se agota la cola.
- **Presupuesto:** 30 s de solver por intento, sin límite de evaluaciones; 90 s externos incluyendo arranque/carga. Techo de búsqueda: 165.00 h, más preparación/guardado; no es una predicción medida.
- **Entregable:** ZIP original con plan, perfil de máquina, snapshot, RunRecords, rutas, stderr, auditorías, sesiones y tablas; checksum SHA-256 del ZIP.

### Grafos asignados

graph1, graph6, graph11, graph16, graph22, graph27, graph31, graph36, graph38, graph42, graph47, graph48, graph53, graph58, graph65, graph77, graph82, graph85, graph86, graph93, graph96, graph98, graph103, graph108, graph113, graph115, graph120, graph126, graph130, graph132, graph138, graph146, graph151, graph154, graph160, graph168, graph176, graph177, graph178, graph180, graph185, graph188, graph190, graph199, graph202, graph210, graph212, graph217, graph231, graph236, graph237, graph244, graph245, graph251, graph252, graph257, graph266, graph272, graph275, graph277, graph280, graph286, graph288, graph292, graph295, graph297, graph303, graph305, graph310, graph314, graph316, graph322, graph323, graph331, graph333, graph338, graph339, graph347, graph357, graph359, graph362, graph368, graph381, graph389, graph391, graph392, graph393, graph395, graph401, graph408, graph413, graph419, graph425, graph427, graph429, graph436, graph438, graph441, graph444, graph448, graph451, graph454, graph457, graph462, graph463, graph464, graph478, graph484, graph485, graph490, graph498, graph501, graph504, graph508, graph524, graph527, graph533, graph535, graph545, graph546, graph553, graph557, graph566, graph569, graph572, graph575, graph580, graph586, graph607, graph608, graph612, graph618, graph622, graph625, graph626, graph628, graph630, graph637, graph644, graph647, graph652, graph660, graph669, graph670, graph673, graph678, graph684, graph689, graph694, graph700, graph707, graph712, graph714, graph715, graph716, graph717, graph718, graph723, graph725, graph728, graph731, graph743, graph746, graph749, graph750, graph754, graph757, graph762, graph767, graph770, graph771, graph781, graph782, graph785, graph789, graph794, graph797, graph799, graph803, graph810, graph817, graph821, graph825, graph827, graph830, graph831, graph839, graph848, graph853, graph855, graph857, graph859, graph863, graph865, graph871, graph881, graph882, graph887, graph888, graph892, graph903, graph908, graph910, graph912, graph914, graph920, graph924, graph927, graph932, graph936, graph937, graph938, graph941, graph961, graph964, graph969, graph979, graph987, graph990, graph996

### Comandos

Usar el archivo de plan compartido en lugar de regenerarlo. Sustituir `PLAN.json` por su ruta real. En Linux:

```bash
.venv/bin/python -m src.cli.distributed_campaign check --plan PLAN.json --member Arturo2430
systemd-inhibit --what=sleep:idle --mode=block --why="Campaña FHCP" .venv/bin/python -u -m src.cli.distributed_campaign run --plan PLAN.json --member Arturo2430
```

En PowerShell, con el entorno y la misma versión de código:

```powershell
.\.venv\Scripts\python.exe -m src.cli.distributed_campaign check --plan PLAN.json --member Arturo2430
.\.venv\Scripts\python.exe -u -m src.cli.distributed_campaign run --plan PLAN.json --member Arturo2430
```

Repetir el mismo comando para reanudar. No editar el plan, borrar intentos ni regenerarlo para el mismo lote. Mantener la terminal y el equipo encendidos; conectar laptops a corriente. Windows inhibe suspensión por inactividad mientras vive el ejecutador; Linux usa el bloqueo anterior. El cierre de tapa, apagado manual y reinicio pueden interrumpirlo.

## Criteria

- [ ] Instalar las versiones fijadas; adjuntar el `check` y verificar la plataforma antes de lanzar el lote completo.
- [ ] Conservar el mismo equipo y código durante el lote; seis algoritmos de cada grafo en el mismo equipo, un proceso a la vez.
- [ ] Conciliar los intentos admitidos y dejar explícitos los candidatos pendientes de la cola de 19800 intentos; documentar errores, timeouts e interrupciones sin borrarlos ni reintentarlos silenciosamente.
- [ ] Conservar todos los candidatos y certificar los éxitos con el validador independiente.
- [ ] Adjuntar ZIP + SHA-256 y las tablas; comprobar su recuperación antes de proponer cierre.
- [ ] Incorporar resultados a la agregación conjunta y explicar límites de comparación entre equipos.
