# Conservación de la evidencia de campaña M6 v3

## Contexto

La campaña `e390b61f-aae4-4248-ba71-4467920d7bac` terminó sus 1,044 procesos.
Los historiales completos, crudos y análisis ocupan varios GiB sin comprimir;
los cinco archivos originales producidos por `benchmark_archive pack` suman
315,259,579 bytes. El mayor archivo, de evaluación, ocupa aproximadamente
268 MiB. GitHub [bloquea archivos superiores a 100 MiB en Git normal](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github).

El responsable eligió subir posteriormente los archivos a Google Drive.
Al preparar esta entrega todavía no hay enlaces de descarga ni se ha comprobado
acceso remoto. Una copia local recuperable no satisface por sí sola el criterio
de disponibilidad duradera y accesible del #70.

## Elección

- Versionar los manifiestos originales de campaña/lotes, entradas, congelación,
  selección, auditorías, reseñas de incidencias, tablas y figuras. Conservar sus
  rutas y bytes para mantener los hashes y la procedencia.
- Mantener los cinco `.tar.gz` originales fuera de Git y subirlos posteriormente
  a Drive, con acceso para el equipo. No volver a comprimirlos ni renombrarlos.
- Versionar el índice SHA-256 original sin modificarlo. El archivo adicional
  `artifact-access.json` registra por separado el estado de publicación,
  nombres, tamaños, hashes y futuros enlaces. Los campos `null` significan
  pendientes, no enlaces de descarga disponibles.
- Descargar después cada archivo en la ruta exacta declarada por el índice y
  usar la herramienta existente de restauración. El comando valida SHA-256 y
  rechaza sobrescrituras incompatibles.
- Verificar recuperación y regeneración desde un clon limpio. La prueba con
  copias locales demuestra integridad del respaldo; la prueba de descarga desde
  Drive debe hacerse cuando exista acceso remoto.

Se consideran como alternativas Git LFS y adjuntos de una release; esta entrega
no configura esos servicios ni publica el respaldo allí. La herramienta de
restauración conserva su contrato y no incorpora credenciales ni una dependencia
para descargar Drive.

## Consecuencias

La PR puede consultarse sin descargar los crudos, pero una auditoría o
regeneración completa los requiere. Debe permanecer como avance con `Refs #70`
hasta publicar y verificar los enlaces; usar `Closes #70` solo al cubrir todos
los criterios. No se eliminan los crudos locales, los historiales ni los intentos
que coincidieron con incidencias de swap o alimentación.

La receta de recuperación y el estado de entrega están en
[M6: resultados y recuperación](../experiments/m6-results.md).
