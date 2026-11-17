# Rúbrica de la práctica 2 de SAD

**Total: 10 puntos.** Utiliza el [enunciado](enunciado.md) y esta rúbrica para
revisar `practica.md`. Se valora aplicar, comprobar e interpretar, no la extensión,
el número de comandos ni la coincidencia literal con una solución.

| Criterio                                 | Máximo | Qué se espera                                                                                                                                                                                                                                                                                  |
| ---------------------------------------- | -----: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Cifrado de la información                |      2 | Cifras y recuperas el documento ficticio, comparas el resultado y justificas la protección en reposo y transmisión y la gestión de claves. No confundes confidencialidad con integridad.                                                                                                       |
| Firmas, certificados y confianza         |      2 | Firmas y verificas original y copia alterada; compruebas TLS local con nombre correcto, otro nombre y sin confianza explícita. Interpretas cada resultado y los límites de las claves y certificados de laboratorio.                                                                           |
| Verificación de software y actualización |    1,6 | Realizas y explicas las comprobaciones de versión, procedencia configurada, integridad disponible y actualización del sistema. Distingues qué valida el gestor al descargar de lo que muestran los comandos; registras fecha, errores y pendientes sin declarar seguridad por un hash aislado. |
| Análisis controlado de amenazas          |    1,6 | Ejecutas las dos simulaciones inocuas, comparas los efectos y los relacionas con amenazas, propiedades y contramedidas. Explicas los límites sin presentar la copia local como exfiltración ni la alteración como ransomware real; no ejecutas muestras desconocidas.                          |
| Implantación de detección y aislamiento  |    1,6 | Configuras ClamAV con la firma local, compruebas control, marcador y variante, amplías la regla y verificas el cambio. Retiras el marcador de entrada a cuarentena y compruebas conservación y reanálisis. Distingues detección, error, aislamiento y desinfección.                            |
| Inventario y control de servicios        |    1,2 | Interpretas direcciones de escucha, puertos y procesos y justificas mantener, revisar o quitar según la función. No equiparas escuchar con ser accesible desde Internet ni cambias servicios del anfitrión.                                                                                    |

## Niveles de referencia

- **Sin evidencia pertinente:** no se demuestra el aspecto o la explicación es incorrecta.
- **Parcial:** hay ejecución o razonamiento válido, pero faltan comprobaciones,
  interpretación o límites.
- **Correcto:** se demuestra lo pedido con resultados reproducibles y explicación suficiente.
- **Sólido:** además se conectan resultados, decisiones y límites con precisión.

Los niveles orientan, no son cuatro notas fijas. Se conceden los puntos de los
aspectos acreditados dentro de cada máximo. Un error localizado no anula el resto;
si una prueba falla, documentar y diagnosticar el fallo demuestra una parte del
aprendizaje, pero no equivale a haber implantado correctamente el control.

## Una evidencia, sin notas duplicadas

Comandos, tablas, simulaciones y análisis forman **una única evidencia integradora**.
El análisis del supuesto, los protocolos, los IDS, las copias y la relación con
riesgos aportan contexto y coherencia: no tienen puntuación independiente ni
sustituyen las comprobaciones prácticas de las filas anteriores. El test es formativo.
La prueba escrita y la ponderación de la UD se aplican conforme a la programación.

Esta revisión incorpora comprobaciones que antes solo se describían. Se comunicará
antes de aplicarla: **no se exigirán retrospectivamente como requisitos de una
entrega presentada con el enunciado anterior**. En esos casos se conserva la edición
utilizada y se acuerda con el docente cómo completar las comprobaciones pendientes.

## Comprueba antes de entregar

- `ud02/practica.md` incluye resultados, comandos e interpretación, no solo propuestas.
- El laboratorio utiliza archivos ficticios, claves desechables y marcadores inertes.
- Has distinguido códigos 0, 1 y 2, probado la variante y comprobado la cuarentena.
- No publicas `ud02/lab/`, claves privadas, certificados, firmas ni otros artefactos.
- Distingues hechos, hipótesis y aspectos por comprobar sobre AulaFP.
- No has modificado el enunciado, la rúbrica ni los guiones docentes.
- Publicas `practica-sad-02-v1`, o la segunda/tercera versión, sin mover ni borrar anteriores.
- El historial identifica la versión presentada; no puntúa por el número de commits.

Las comprobaciones automáticas informan, sin conceder puntos por cumplimentación.
La valoración del contenido y la nota definitiva las reviso yo.
