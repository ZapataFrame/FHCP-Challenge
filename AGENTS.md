# Project instructions

Resolver y comparar metaheurísticas para ciclos hamiltonianos del FHCP Challenge Set.
El alcance y los comandos están en `README.md`; las guías, en `docs/usage.md`
y `docs/evaluation.md`; el enunciado, en `docs/sources/assignment.pdf`.

## Working conventions

- Nombres de archivos e identificadores en inglés; documentación y comunicación en español. Preservar los nombres de los integrantes.
- Antes de editar, revisar el estado de Git y el código afectado. Conservar cambios ajenos. No crear commits ni publicar salvo petición explícita.
- Mantener el dominio en `src/graphs`, `src/algorithms` y `src/evaluation`, separado de `src/cli`.
- Documentar únicamente contratos, comandos y limitaciones útiles para usar y reproducir el proyecto. Evitar actas, bitácoras y registros de revisión en el repositorio.
- Conservar `.gitkeep` solo en carpetas vacías previstas para el proyecto.
- Usar Conventional Commits: `type(scope): short summary`, con asunto en inglés, imperativo y sin punto final.

## Scientific invariants

- Una permutación o fitness cero no bastan: certificar aristas consecutivas y cierre con el validador independiente.
- Agotar un presupuesto no demuestra que el grafo sea no hamiltoniano. No presentar estimaciones como resultados medidos.
- Preservar originales en `data/raw/` y resultados anteriores. Registrar instancia, algoritmo, configuración, semilla, presupuesto, entorno y versión.
- Los catálogos JSON y protocolos M6 en `docs/decisions/` son entradas congeladas verificadas por hashes. No modificarlos durante una limpieza documental.
- No alterar `src/` para cambios de presentación: los planes distribuidos verifican su inventario de fuentes.

## Verification

Ejecutar las comprobaciones pertinentes al cambio. Para documentación, verificar enlaces, comandos y SVG; para código, usar las pruebas de `tests/` y comprobar las invariantes afectadas. Distinguir pruebas funcionales de resultados experimentales y revisión humana. Informar qué cambió, qué se comprobó y qué queda pendiente.
