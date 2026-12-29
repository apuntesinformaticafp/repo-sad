# Rúbrica de la práctica 4 de SAD

**Borrador v2 — propuesta sobre 10 puntos; reparto interno pendiente de confirmación docente.**
La actividad final es una evidencia y conserva el peso del bloque de prácticas
establecido en la programación. Esta propuesta no cambia la ponderación global
de la UD ni fija mínimos.

La rúbrica también te indica qué tienes que aprender: no basta con entregar
archivos que parezcan correctos. Debes poder diseñar controles, comprobar qué
hacen, explicar los límites de las pruebas y transferir el razonamiento a una
variante.

| Dimensión                                             | Indicador: qué tienes que aprender                                               | Evidencia observable                                                                                                                                              | Máximo propuesto |
| ----------------------------------------------------- | -------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------: |
| **Diseño de perímetro y selección razonada**          | **1.1.** Representar zonas, servicios y límites sin contradicciones importantes. | Diagrama que sitúa los servicios y separa exterior, DMZ, red interna y administración; explica qué parte no representa el laboratorio.                            |                1 |
| **Diseño de perímetro y selección razonada**          | **1.2.** Relacionar flujos con reglas y justificar el mínimo acceso.             | Matriz con origen, destino, servicio, decisión y motivo; distingue tráfico hacia el cortafuegos y tráfico en tránsito.                                            |                1 |
| **Diseño de perímetro y selección razonada**          | **1.3.** Comparar opciones sin confundir especificaciones con resultados.        | Compara una alternativa software y otra hardware con fuentes técnicas identificadas; separa datos publicados de mediciones y justifica qué probaría para el caso. |                1 |
| **Aplicación, pruebas y diagnóstico del cortafuegos** | **2.1.** Traducir la política a reglas y verificar su alcance.                   | Al menos un flujo permitido y otro denegado, vinculados a la regla, contador o registro adecuado.                                                                 |                1 |
| **Aplicación, pruebas y diagnóstico del cortafuegos** | **2.2.** Diagnosticar y corregir sin ampliar innecesariamente el acceso.         | Localiza y corrige la incidencia preparada; distingue qué observó y qué concluye de lo que solo propone.                                                          |                1 |
| **Proxy y publicación de servicios**                  | **3.1.** Restringir el proxy directo y comprobar autenticación explícita.        | Prueba de cliente permitido y denegado, autenticación válida e inválida y una ACL de destino.                                                                     |                1 |
| **Proxy y publicación de servicios**                  | **3.2.** Distinguir caché de rapidez y leer la monitorización con cuidado.       | Resultado de Squid y respuesta cacheable; gráfica asociada a su fuente, período y población. La latencia por sí sola no acredita HIT.                             |                1 |
| **Proxy y publicación de servicios**                  | **3.3.** Explicar y verificar el límite de interceptación.                       | Prueba de interceptación HTTP y explicación de por qué ese puerto no puede pedir autenticación de proxy; no se intercepta TLS.                                    |              0,5 |
| **Proxy y publicación de servicios**                  | **3.4.** Publicar por proxy inverso sin exponer el origen directamente.          | Comprueba respuesta, fallo del origen y recuperación; distingue el error de upstream de un rechazo del cortafuegos.                                               |              0,5 |
| **Documentación, explicación y transferencia**        | **4.1.** Documentar para que otra persona pueda repetir y retirar el montaje.    | Pasos, configuración pertinente sin secretos, comprobaciones, recuperación y retirada.                                                                            |                1 |
| **Documentación, explicación y transferencia**        | **4.2.** Explicar una decisión propia y transferirla a una variante.             | En una comprobación individual breve, predice el efecto de cambiar un flujo o el estado del origen, justifica qué regla afectaría y qué evidencia buscaría.       |                1 |

La propuesta se vincula a los CA4.1–4.9 y CA5.1–5.9 del plan. No asigna
pesos individuales a cada CA: la programación mantiene pendiente el reparto
interno y debe confirmarse antes de aplicar esta rúbrica como instrumento
calificable.

En cada indicador, el máximo corresponde a evidencia completa y coherente;
los de 1 punto admiten **0 / 0,5 / 1** y los de 0,5 puntos **0 / 0,25 / 0,5**.
El valor intermedio corresponde a evidencia parcial, correcta pero incompleta.
Sin evidencia pertinente, se asigna 0. No se penaliza dos veces el mismo error
en indicadores distintos: el diseño y la ejecución se valoran con evidencias
diferentes.

La IA y otras herramientas de consulta son opcionales. No se puntúan la
herramienta, los prompts, el historial ni la mera presencia de una respuesta
correcta. Si se usa IA, no se entregan conversaciones: el alumno debe contrastar
la decisión relevante con los apuntes, documentación técnica o una prueba. La
comprobación individual de transferencia forma parte de esta misma evidencia;
no genera una nota separada. Se usarán variantes de dificultad equivalente.

## Crédito parcial

- Se puntúa la evidencia pertinente de cada indicador. Un error de configuración
  no anula el análisis de zonas ni la prueba que sí se haya realizado.
- Un diagnóstico razonado demuestra diagnóstico, no que la configuración
  funcione. Un tiempo de espera aislado no demuestra que la regla deniegue:
  hace falta un control positivo o evidencia del control.
- El proxy directo y el transparente no reciben crédito por una misma prueba
  repetida. La autenticación se verifica en modo explícito; en el puerto
  interceptado Squid no puede solicitar autenticación de proxy al navegador.
- En el proxy inverso, demostrar respuesta, indisponibilidad del origen y
  recuperación aporta evidencia distinta de la política de cortafuegos.
- Diagramas, propuestas y documentación pueden acreditar justificación y
  diagnóstico, no una ejecución que no se hizo.
- Para la comprobación individual, se valora que la explicación sea coherente
  con el producto y que el alumno pueda aplicar el razonamiento a una variante;
  no se exige reproducir literalmente la memoria ni acertar sin poder explicar
  la regla y la evidencia pertinente.
- Una respuesta de IA aceptada sin contraste no acredita por sí sola el criterio.
  Una sugerencia rechazada con una razón técnica y una comprobación adecuada
  puede acreditar mejor el aprendizaje que copiar una configuración que funciona
  sin poder justificarla.

Comandos, diagrama, tabla, gráfica y memoria forman una sola evidencia; no se
generan notas separadas. Actividades de clase y test son formativos. La prueba
escrita y la ponderación de la UD se aplican conforme a la programación vigente.
