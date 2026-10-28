# Entregables de investigación

Los seis temas de M1 se entregan en Markdown con una estructura común. Cada documento debe satisfacer los criterios de su issue. Este estándar organiza las entregas y la evidencia bibliográfica; su adopción no completa la investigación.

## Preparar el documento

Copia la [plantilla](../templates/research-deliverable.md) a la ruta indicada en tu issue. Desde la raíz del repositorio, para el issue #1:

```bash
cp docs/templates/research-deliverable.md docs/research/graph-theory.md
```

Completa estas cinco secciones y conserva sus nombres:

1. **Identificación:** responsable e issue con enlace a GitHub.
2. **Desarrollo:** subtemas que respondan a los criterios del issue, con citas junto a las afirmaciones que fundamentan. Indica páginas, capítulos, secciones o teoremas cuando corresponda.
3. **Conclusiones:** síntesis, implicaciones para el proyecto, limitaciones y preguntas abiertas.
4. **Referencias:** claves de las fuentes citadas, con sus datos en el archivo compartido.
5. **Anexo de referencias:** evidencia visual de cada fuente, o su estado pendiente durante una entrega parcial.

Los ejemplos de la plantilla están en comentarios HTML: se pueden consultar al editar y no aparecen en la vista renderizada. Reemplázalos por contenido propio; no los presentes como investigación realizada.

Las rutas previstas siguen siendo:

| Issue | Archivo en este directorio |
| --- | --- |
| [#1](https://github.com/ZapataFrame/FHCP-Challenge/issues/1) | `graph-theory.md` |
| [#2](https://github.com/ZapataFrame/FHCP-Challenge/issues/2) | `metaheuristics.md` |
| [#3](https://github.com/ZapataFrame/FHCP-Challenge/issues/3) | `search-space.md` |
| [#4](https://github.com/ZapataFrame/FHCP-Challenge/issues/4) | `fhcp-challenge.md` |
| [#5](https://github.com/ZapataFrame/FHCP-Challenge/issues/5) | `evolution-and-fitness.md` |
| [#6](https://github.com/ZapataFrame/FHCP-Challenge/issues/6) | `evaluation-metrics.md` |

## Bibliografía compartida

[references.bib](references.bib) es el archivo común de metadatos bibliográficos. Al inicio contiene ejemplos comentados para libros, artículos, ponencias y páginas web; después hay un bloque para cada issue. Añade las entradas reales bajo el bloque de tu investigación.

- Antes de añadir una fuente, comprueba si ya existe por su DOI o por título, autores, año y edición. Una fuente compartida se registra una sola vez y todos reutilizan su clave, aunque esté bajo otro issue.
- Usa claves únicas, estables y sin espacios ni acentos, formadas por letras y números: apellido o entidad, año y título abreviado en inglés. Distingue ediciones o versiones cuando sean diferentes. Si el año no consta, usa `Undated` en la clave y omite el campo `year`.
- Copia los datos de la fuente realmente consultada. Registra autores, título, año cuando conste y los campos correspondientes a su tipo: editorial y edición para libros; revista, volumen y páginas o número de artículo para papers; congreso para ponencias. Conserva los títulos originales.
- Añade DOI verificado si existe, sin el prefijo `https://doi.org/`, y URL de procedencia cuando esté disponible. Para páginas web registra la fecha de consulta en `note`, como muestran los ejemplos. Omite campos opcionales ausentes; no inventes sus valores.
- Separa autores con `and` y usa `Apellido, Nombre`. Encierra los autores institucionales en dobles llaves, como en el ejemplo de página web. Protege siglas como `{FHCP}` con llaves dentro de los títulos.
- Al copiar un ejemplo, elimina el prefijo de comentario y antepone el signo de arroba al tipo de entrada. Los ejemplos omiten ese signo para que BibTeX no los interprete como fuentes reales.
- Conserva las entradas de otros integrantes. Al resolver conflictos, integra ambas aportaciones, comprueba claves duplicadas y verifica que las citas existentes sigan apuntando a la fuente correcta.

### Citas y presentación IEEE

En el desarrollo usa `[@clave]`, o `[@clave, p. 25]` para localizar una afirmación. En **Referencias** lista una vez cada clave citada. Los metadatos completos se mantienen en el `.bib`.

Esta es una convención de trabajo: GitHub muestra las claves literalmente y no procesa BibTeX. El formato de presentación acordado para el informe es IEEE, con citas numéricas y referencias formateadas según el tipo de fuente; puede consultarse la [guía de IEEE](https://procomm.ieee.org/transactions-of-professional-communication/for-prospective-authors/guidelines-to-follow/guidelines-for-preparing-references/).

La integración de M7 deberá reutilizar este `.bib`, conservar sus claves y aplicar el estilo IEEE al generar la bibliografía del informe. La ruta o configuración concreta se ajustará a la plantilla LaTeX cuando esté disponible. Todavía no hay un proceso de conversión de Markdown ni un comando de compilación establecido.

## Capturas de las fuentes

Guarda las capturas manuales en `evidence/`, con el nombre exacto de la clave y su extensión real: `evidence/<clave>.png` o `evidence/<clave>.jpg`. Una misma fuente puede compartir imagen entre investigaciones. Si hace falta una segunda imagen, conserva la principal y añade un sufijo descriptivo, por ejemplo `<clave>-details.png`.

La evidencia debe permitir identificar la fuente:

- **Libro:** portada; añade la página editorial si hace falta distinguir año o edición.
- **Artículo o ponencia:** primera página o ficha oficial donde figuren título, autores y datos de publicación o DOI.
- **Documento o página web:** encabezado que muestre título y entidad responsable; conserva la URL en la entrada bibliográfica.

En **Anexo de referencias**, crea una ficha por clave con fecha de captura en formato `AAAA-MM-DD`, descripción e imagen enlazada mediante una ruta relativa. La plantilla incluye un ejemplo comentado. Usa texto alternativo que identifique la imagen.

La captura documenta la existencia e identidad de la fuente. La afirmación académica se comprueba con la cita y su ubicación dentro de la obra consultada.

Puedes incorporar las imágenes más adelante durante la investigación: indica **captura pendiente** y añade el enlace solo cuando exista el archivo. Retira el marcador `.gitkeep` de `evidence/` al añadir la primera imagen. Para una entrega final, cada fuente citada debe contar con su evidencia; mientras falte alguna, la entrega es parcial.

## Revisión y entrega

Antes de entregar, comprueba:

- Las cinco secciones están completas y responden a los criterios del issue.
- Cada cita corresponde a una entrada real del `.bib`; todas las claves de **Referencias** se citan en el desarrollo y tienen una ficha en el anexo.
- Los metadatos coinciden con la fuente consultada y sus identificadores; no hay entradas duplicadas ni ejemplos activados por accidente.
- Los enlaces y las imágenes abren correctamente; en una entrega final no quedan capturas pendientes ni campos de plantilla.
- Los ejemplos conceptuales, las propuestas y los resultados bibliográficos están identificados como tales.

Incluye en el mismo commit o PR el documento, las nuevas entradas del `.bib` y las capturas disponibles. En el PR describe qué verificaste y qué falta. Usa `Refs #n` para avances parciales y `Closes #n` cuando se cumplan todos los criterios, incluidas las dependencias registradas en GitHub y la evidencia de fuentes. El flujo de ramas y revisión está en [CONTRIBUTING.md](../../CONTRIBUTING.md).
