# Evaluación distribuida de Eder · primera sesión

**Responsable:** Eder Omar Zúñiga Zavala · @KirbyStone69.
**Seguimiento:** [issue #86](https://github.com/ZapataFrame/FHCP-Challenge/issues/86).

La sesión del 14 de noviembre de 2026 usó el commit
`19ac5eaa46fbacc5a034dae6d14befbf171928db` y el plan 10×60
`45f464ae-50be-441b-b7ff-a261fba5028e`, con SHA-256 canónico
`348df5525871354ff25a60b22ccb8da8d6aba9884de9a3a9b4026feafc0db250`.

| Métrica | Valor |
| --- | ---: |
| Grafos evaluados con los 60 intentos conciliados | 1 (`graph4`) |
| Intentos conciliados | 60 de 11,700 |
| Intentos pendientes al cierre de sesión | 11,640 |
| Grafos distintos con ciclo certificado | 0 |
| Intentos agotados por límite del solver | 60 |
| Errores, timeouts externos e interrupciones | 0 |
| Mejor costo observado en `graph4` | 1 arista faltante |
| Duración de pared de la sesión | 1 h 00 min 28.55 s |

Se ejecutaron GA, SA, AS, ABC, DE y PSO con las semillas 1001–1010.
Cada proceso tuvo hasta 60 s de búsqueda y un límite externo de 120 s.
El ejecutador auditó los 60 resultados. Agotar el presupuesto deja la
búsqueda sin éxito certificado en esos intentos. La reanudación conserva
los 60 primarios y continúa en `graph9`.

## Entorno y verificaciones

- AMD Ryzen 5 4600G, 21.31 GiB de RAM física, Debian 13 x86_64,
  kernel `6.12.113+deb13-amd64`.
- CPython 3.14.10 con GIL, NumPy 2.5.4 y pip 26.3.
- `python -m pip check` sin incompatibilidades.
- `python -m pytest -q -W error tests/test_distributed_campaign.py` con 48 pruebas aprobadas.
- `distributed_campaign check` validó los 195 grafos asignados.
- La suma SHA-256 del ZIP coincidió y `unzip -tq` comprobó su integridad.

## Evidencia y alcance

El ZIP parcial `FHCP-evaluation-KirbyStone69-45f464ae-50be-441b-b7ff-a261fba5028e-partial-20261115T002828Z.zip`,
su archivo `.sha256` y los tres resúmenes ya están en la carpeta de entrega
personal indicada en el issue #86.

SHA-256 del ZIP: `444aaa82a880d24e739370dc083661088cb51447018d743fef110d832febe232`.

La evaluación continúa en el mismo equipo. Los tiempos describen esta
máquina y la carga observada en esta sesión. La agregación del equipo
requiere mantener la procedencia por equipo al interpretar las duraciones.
