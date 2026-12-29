# Rúbrica de la práctica 4 de SAD

**Propuesta de rúbrica sobre 10 puntos; reparto interno pendiente de confirmación docente.**
La actividad final es una evidencia y conserva el peso del bloque de prácticas
establecido en la programación. Esta propuesta no cambia la ponderación global
de la UD ni fija mínimos.

| Dimensión                                       | Máximo propuesto | Evidencia y crédito parcial                                                                                                                                                                                                                          |
| ----------------------------------------------- | ---------------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Política de perímetro y cortafuegos             |                3 | Hasta 1 por separar zonas y justificar flujos; 1 por configurar reglas con política y alcance coherentes; 1 por comparar alternativas software/hardware con documentación técnica, distinguir especificaciones de mediciones y justificar selección. |
| Pruebas, registros y diagnóstico de cortafuegos |                2 | Hasta 1 por relacionar pruebas positivas/negativas con regla, contador o registro; 1 por diagnosticar y corregir una incidencia sin ampliar el acceso innecesariamente.                                                                              |
| Proxy directo, caché y diagnóstico de clientes  |                3 | Hasta 1 por limitar clientes y destinos; 1 por comprobar autenticación y restricción; 1 por diagnosticar desde el cliente e interpretar registro, caché y gráfica sin confundir latencia con HIT.                                                    |
| Interceptación, proxy inverso y documentación   |                2 | Hasta 1 por comprobar el límite del modo transparente y justificar su política; 1 por verificar publicación, fallo y recuperación del origen y documentar instalación, pruebas y límites.                                                            |

La propuesta se vincula a los CA4.1–4.9 y CA5.1–5.9 del plan. No asigna
pesos individuales a cada CA: la programación mantiene pendiente el reparto
interno y debe confirmarse antes de publicar esta rúbrica como instrumento
calificable.

## Crédito parcial

- Se puntúa la evidencia pertinente de cada dimensión. Un error de configuración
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

Comandos, diagrama, tabla, gráfica y memoria forman una sola evidencia; no se
generan notas separadas. Actividades de clase y test son formativos. La prueba
escrita y la ponderación de la UD se aplican conforme a la programación vigente.
