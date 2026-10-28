# Registro de verificación

Comprobaciones de organización y documentación del repositorio.

2026-10-28: se validaron el frontmatter de las cuatro skills, los enlaces locales Markdown y la presencia de marcadores en carpetas vacías. Los SVG se inspeccionaron visualmente durante la creación del README. No se ejecutaron algoritmos, benchmarks ni compilación LaTeX.

2026-10-28 — preparación del backlog de M1: se corrigieron los acentos de los integrantes y se añadieron las plantillas de issue y PR con Overview y Criteria. Mediante `gh issue create`, `gh label create` y `gh api repos/ZapataFrame/FHCP-Challenge/milestones --method POST` se crearon seis issues asignados a las cinco cuentas verificadas, diez etiquetas y el milestone M1. Se comprobó su persistencia con `gh issue list --repo ZapataFrame/FHCP-Challenge --state all --limit 100 --json number,title,body,assignees,labels,milestone,url` y `gh api repos/ZapataFrame/FHCP-Challenge/milestones/1`; los seis issues conservan responsable, formato, etiquetas y referencias de dependencia correctos. Una comprobación puntual con Python 3 validó enlaces y anclas locales, los nombres corregidos y las secciones de las dos plantillas; `git diff --check` pasó. La investigación sigue pendiente, sin fechas acordadas ni experimentos ejecutados.

## 2026-10-28 — Etapas del proyecto y simplificación del roadmap

Se separó la investigación (M1) de la definición técnica y del dataset (M2). Los hitos anteriores de implementación, evaluación e informe pasan a M3–M7. Los seis issues de investigación conservan sus responsables; se actualizaron sus referencias a M2 y M6 y se retiraron las etiquetas de subetapas de esos issues. Los criterios detallados de cierre quedan en los milestones y los issues. El roadmap conserva las tablas de etapas y tareas.

Comprobaciones:

- `gh api 'repos/ZapataFrame/FHCP-Challenge/milestones?state=all'`: siete milestones abiertos con descripción y criterios de cierre, sin fechas inventadas.
- `gh issue list --repo ZapataFrame/FHCP-Challenge --state all --limit 100 --json number,title,body,assignees,labels,milestone,state`: seis issues abiertos en M1, con los cinco responsables originales, formato Overview/Criteria y referencias de hitos actualizadas.
- Comprobación puntual con Python 3: enlaces y anclas locales de cinco archivos, secciones de las plantillas y enlaces a siete milestones y seis issues en las tablas.
- `git diff --check`: sin errores.

Pendiente: investigación, decisiones técnicas, implementación, experimentos e informe. No se han desglosado tareas ni asignado responsables de M2–M7; el reparto recibido corresponde a investigación.

2026-10-28 — corrección del nombre de Eder: actualizado en README, roadmap e issue #5, conservando @KirbyStone69 como responsable. Se comprobó el nombre en los archivos y en GitHub; `git diff --check` pasó.
