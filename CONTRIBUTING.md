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

Para los issues #1–#6, usa la [plantilla Markdown](docs/templates/research-deliverable.md) y la [guía de citas y capturas](docs/research/README.md). Incluye las entradas del `.bib` compartido y las imágenes junto con el documento.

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

## Trabajar con GitHub CLI

[GitHub CLI](https://cli.github.com/) permite leer y administrar issues y PR desde la terminal. Es una herramienta de colaboración; no establece el stack del programa. Se verificó la descarga oficial de `gh` 2.103.3 para Linux x86_64 contra su archivo de checksums y se instaló en `~/.local/bin/gh` en la estación de trabajo. El ejecutable y las credenciales no se versionan. En otras estaciones, sigue la [instalación oficial](https://github.com/cli/cli#installation).

Comprueba disponibilidad y autentica tu cuenta con acceso al repositorio:

```bash
gh --version
gh auth status
gh auth login --hostname github.com --git-protocol ssh --skip-ssh-key --web
```

Si `gh` no está en `PATH`, usa `~/.local/bin/gh`. La opción `--skip-ssh-key` conserva la configuración SSH existente; una estación nueva debe configurar por separado su acceso Git. La sesión SSH de Git no autentica la API de `gh`. Completa la autorización en el navegador; nunca copies tokens en issues, documentación o el chat.

### Elegir y leer el trabajo

Ejecuta desde el checkout y confirma primero `git remote -v`. Estos comandos fijan explícitamente el repositorio para evitar operar sobre otro:

```bash
gh issue list --repo ZapataFrame/FHCP-Challenge --state open --limit 100
gh api repos/ZapataFrame/FHCP-Challenge/milestones --jq '.[] | {number,title,state,description}'
gh issue view 4 --repo ZapataFrame/FHCP-Challenge --json number,title,body,assignees,milestone,labels,state,url
gh issue view 4 --repo ZapataFrame/FHCP-Challenge --comments
gh issue list --repo ZapataFrame/FHCP-Challenge --milestone 'M1 — Research' --assignee ZapataFrame --state all
```

Copia el título exacto del milestone obtenido por la API si difiere del ejemplo. Lee sus criterios de cierre y las dependencias del issue antes de editar. `--assignee @me` filtra por la cuenta autenticada. Los issues #1–#6 ya tienen responsables: no los reasignes al tomar una tarea con un agente.

Cuando el equipo autorice una asignación nueva, usa la cuenta y el título de hito confirmados:

```bash
gh issue edit 4 --repo ZapataFrame/FHCP-Challenge --add-assignee ZapataFrame
```

Para cambiar el milestone de un issue se usa `gh issue edit <n> --milestone '<título exacto>'`; consulta `gh issue edit --help` antes de modificar otros campos. La asignación de personas en GitHub es distinta de ejecutar un agente: dale al agente el número o URL del issue, el responsable, el hito y la instrucción de leer sus criterios y comentarios.

### Entregar, revisar y cerrar

Después de comprobar y subir la rama, prepara la descripción con la plantilla del repositorio en un archivo temporal. Para el issue #4:

```bash
gh pr create --repo ZapataFrame/FHCP-Challenge --base main --head docs/4-fhcp-formats --title 'docs(research): document FHCP formats and benchmark criteria' --body-file /tmp/fhcp-pr-body.md --assignee ZapataFrame --reviewer cesar-upv --reviewer Arturo2430
gh pr view --repo ZapataFrame/FHCP-Challenge --json url,state,reviewRequests,reviews
gh pr checks --repo ZapataFrame/FHCP-Challenge
```

Solicitar revisión notifica a los revisores; no constituye su aprobación. Atiende observaciones con commits en la misma rama. La ausencia de checks automáticos no prueba que la entrega sea correcta. La persona que revisa puede aprobar o pedir cambios con la interfaz de GitHub o `gh pr review`.

`Closes #4` en la descripción vincula el cierre a la integración en la rama predeterminada; `Refs #4` solo relaciona el avance. Deja abierto el issue mientras se revisa. El cierre manual (`gh issue close <n> --reason completed`) se reserva para una entrega ya aceptada cuando el cierre automático no corresponda; `gh issue reopen <n>` permite corregir un cierre erróneo. No ejecutes estos comandos solo para probarlos sobre una tarea real.

Los issues tienen estado **Open** o **Closed**. Un tablero GitHub Projects puede añadir **Todo / In progress / Done**, pero ese campo se administra por separado mediante `gh project` y requiere acceso al proyecto. No inventes un tablero, etiquetas ni estados que el repositorio no tenga. Un milestone agrupa tareas y muestra progreso; se cierra cuando se han aceptado todas las entregas y satisfecho sus criterios.

Referencias de comandos: [issues](https://cli.github.com/manual/gh_issue), [editar issues](https://cli.github.com/manual/gh_issue_edit), [crear PR](https://cli.github.com/manual/gh_pr_create) y [vincular una PR a un issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue).
