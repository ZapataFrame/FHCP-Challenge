# Reparación presupuestada de rutas y empates limitados

## Contexto

Arturo solicitó optimizar las seis familias, priorizando ABC, GA y DE.
La evaluación dejó rutas con una conexión faltante en ocho de los doce
grafos seleccionados para exploración. La ejecución anterior está ligada
a hashes de fuentes y debe poder reanudarse sin cambiar su código.

## Elección

Incorporar políticas optativas, identificadas como variantes `_repair_v4`:

- En GA, ABC, DE, PSO, SA y AS, reparar candidatos con costo positivo y
  bajo. Las propuestas se concentran en una conexión faltante y usan
  inversiones que intentan introducir una arista real.
- Cuando queda una sola conexión faltante, cortar por ella para obtener
  un camino que ya contiene todos los vértices. Intentar recombinar tres
  segmentos con cortes cerca de vecinos de sus extremos; comprobar las
  tres uniones antes de materializar y evaluar la ruta. Como alternativa,
  explorar rotaciones de Pósa desde ambos extremos con una cola acotada.
- Las etapas tienen límites explícitos de exploración. Cada propuesta
  evaluada se admite mediante `SolverRun` y comparte reloj, evaluaciones
  y presupuesto con el algoritmo original. No hay tiempo extra de reparación.
- En ABC y DE, permitir un número acotado de reemplazos por rutas
  diferentes con igual costo. Conservar el mejor histórico. En ABC los
  empates no reinician el contador de abandono; en DE se acotan por objetivo.
- En DE y PSO, recodificar la ruta reparada en claves que la decodifiquen
  exactamente. Conservar la escala de las claves cuando son distintas;
  usar rangos distintos si había empates. PSO reinicia la velocidad de la
  posición reparada para mantener coherencia con el cambio discreto.

Las opciones ausentes conservan los parámetros y la búsqueda anteriores.
`repair_steps=0` desactiva la reparación y `neutral_limit=0` conserva selección
estricta. Las pruebas comparan rutas, contadores y estados con opciones
desactivadas para las seis familias. Los registros añaden el hash del módulo
de reparación y describen la nueva política de empates.

## Parámetros exploratorios

[Presets](../../experiments/configs/search-repair-v4-presets.json):
`repair_steps=64`, `repair_threshold=3` en las seis familias;
`neutral_limit=20` solo en ABC/DE. El límite de pasos acota por separado
las comprobaciones de recombinación y rotación de un camino; no es un
presupuesto adicional ni un contador de evaluaciones gratuitas.
Son valores iniciales, no parámetros óptimos demostrados.

## Evidencia y consecuencias

La comparación corta contiene 54 intentos: ABC, GA y DE, tres grafos,
tres semillas emparejadas y dos segundos por intento y versión. No produjo
ciclos en ninguna versión. El costo fue menor con v4 en 8 pares, igual en
17 y mayor en 2. Los mayores costos muestran que el trabajo de reparación
y la exploración neutral pueden perjudicar algunas búsquedas.

Se ejecutaron pruebas de software en segundo plano durante una parte de
esa comprobación. Sus tiempos no deben usarse como comparación de
rendimiento controlada. La selección reutiliza instancias y dos segundos
no estiman la tasa de éxito a 30 segundos. No se afirma superioridad general.

Se preservan una comprobación inicial, los sondeos de reparación profunda
y la comprobación del código final en directorios distintos. Ninguno se
suma al consolidado del informe. La validación final de los ciclos sigue
siendo independiente del fitness.

La implementación permanece en un checkout separado; el plan de 720
intentos anterior y sus 118 registros continúan ligados al código original.
El plan v4 tiene UUID propio y conserva las mismas semillas para permitir
comparaciones futuras, en directorios separados.

[Entrega, comandos y limitaciones](../experiments/cycle-repair-v4.md).

## Referencias

- [Método de extensión y rotación, Jon Turner](https://www.cse.wustl.edu/~jon.turner/gads/approxAlgorithms/hpc/hpc.html).
- [Snakes and Ladders, FHCP](https://sites.flinders.edu.au/flinders-hamiltonian-cycle-project/hcp-approaches/snakes-and-ladders-heuristic/).
