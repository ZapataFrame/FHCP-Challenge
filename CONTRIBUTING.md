# Cómo contribuir

## 1. Elegir una tarea

Revisa el [roadmap](ROADMAP.md) y toma un issue existente. Para proponer otro, usa la [plantilla de issue](.github/ISSUE_TEMPLATE/task.md), completa **Overview** y **Criteria**, y asigna responsable y milestone.

## 2. Crear una rama

Usa `<type>/<issue>-<short-description>`, en inglés y con palabras separadas por guiones. Tipos habituales: `docs`, `feat`, `fix`, `test`, `refactor` y `chore`.

Ejemplo para documentar el tema del issue #1:

```bash
git switch main
git pull --ff-only
git switch -c docs/1-graph-theory
```

## 3. Preparar los cambios

Mantén cada commit centrado en una tarea. Escribe documentación en español y nombres de archivos e identificadores en inglés. Comprueba los cambios y revisa que `git config user.email` corresponda a tu cuenta del equipo.

Los commits siguen [Conventional Commits](AGENTS.md#commit-convention): `type(scope): short summary`, con el resumen en inglés e imperativo.

### Entregables de investigación

Para los issues #1–#6, sigue la [guía de investigación](docs/research/README.md) y copia la [plantilla Markdown](docs/templates/research-deliverable.md) a la ruta de tu issue. La entrega tiene cinco secciones: Identificación, Desarrollo, Conclusiones, Referencias y Anexo de referencias.

Registra las fuentes en [references.bib](docs/research/references.bib), reutiliza sus claves en el documento y guarda las capturas manuales en `docs/research/evidence/` con esas mismas claves como nombres. Añade al commit las entradas bibliográficas y las imágenes de tu entrega junto con el Markdown. Las capturas pendientes deben quedar indicadas en los avances parciales y completarse antes del cierre.

Siguiendo el ejemplo anterior:

```bash
git add docs/research/graph-theory.md docs/research/references.bib docs/research/evidence/
git diff --cached
git diff --cached --check
git commit -m "docs(research): document Hamiltonian cycle theory"
git push -u origin docs/1-graph-theory
```

## 4. Abrir una pull request

Abre la PR hacia `main` y completa la [plantilla del repositorio](.github/PULL_REQUEST_TEMPLATE.md): **Overview** para explicar el cambio y **Criteria** para comprobar la entrega. Indica qué verificaste; si es investigación, incluye las fuentes.

Vincula el issue con `Closes #1` si lo resuelve por completo o `Refs #1` si es un avance parcial. Asigna al responsable, solicita revisión y atiende los comentarios con nuevos commits en la misma rama. Actualiza el roadmap cuando cambie el estado de la tarea.
