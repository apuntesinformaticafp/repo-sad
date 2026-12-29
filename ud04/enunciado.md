# Práctica 4. Control de perímetro y publicación para AulaFP

## El encargo

AulaFP necesita reducir el acceso entre zonas, controlar la navegación web
saliente y publicar una aplicación interna sin exponer directamente su servidor.
Los servicios, cuentas, direcciones y registros de esta práctica son ficticios.

Trabaja con el [caso AulaFP](https://www.apuntesinformaticafp.com/actividades/sad/caso_aulafp.html)
y los [apuntes de control de perímetro](https://www.apuntesinformaticafp.com/cursos/cortafuegos_y_proxy.html).
La dedicación orientativa de la actividad final es de **tres horas**. Prepara y
comprueba los componentes durante las clases; la entrega integra resultados
conservados y no repite desde cero cada instalación.

## Entorno y límites

Sigue el [laboratorio guiado](ejemplos/README.md) o aporta un montaje aislado
equivalente. El ejemplo de referencia usa Debian 13, nftables, Squid y nginx en
tres máquinas virtuales con dos redes privadas. No conectes redes de laboratorio
al centro, a Internet mediante reenvío de puertos ni a servicios reales.
Conserva acceso por consola y una forma de volver a una configuración limpia.

El laboratorio separa dos cosas:

- el diseño para AulaFP, que debe contemplar exterior, DMZ, red interna,
  administración y acceso web;
- la demostración local, que usa un cliente, una pasarela y un servidor con
  recursos de prueba. No es una instalación de producción ni reproduce toda la
  infraestructura del caso.

No uses cuentas ni contraseñas personales. La autenticación básica de HTTP solo
se prueba en la red privada ficticia: no protege por sí sola la contraseña en
un enlace HTTP.

## Qué debes resolver

1. **Política y zonas.** Dibuja exterior, DMZ, pasarela y red interna. Sitúa web,
   correo, ficheros, proxy directo y proxy inverso. Documenta una matriz de
   flujos con origen, destino, servicio, decisión y motivo. Distingue reglas
   para el propio cortafuegos de reglas para tráfico en tránsito. Explica qué
   decide cada control a partir de direcciones, puertos, estado o datos HTTP.
   Compara una alternativa software y otra hardware con documentación técnica identificada;
   separa prestaciones publicadas de resultados medidos y justifica cuál
   probarías para este caso.
2. **Cortafuegos.** Conserva la política y los fragmentos de configuración
   relevantes. Comprueba al menos un flujo permitido y uno denegado desde
   clientes distintos o condiciones distintas. Relaciona la observación con la
   regla y sus contadores. Diagnostica la **incidencia de cortafuegos** del
   apartado 2 del laboratorio o una equivalente. Interpreta un evento de
   denegación propio o de la muestra docente, indicando su procedencia.
   Corrige la regla y repite ambos controles sin ampliar otros permisos.
3. **Proxy directo.** Comprueba acceso explícito a un origen HTTP ficticio,
   autenticación válida e inválida, una restricción de destino y dos peticiones
   cacheables. Contrasta un cliente permitido y otro denegado en modo explícito.
   Resuelve la **incidencia de acceso al proxy** del apartado 3 o una equivalente:
   documenta síntoma, evidencia, cambio y nueva prueba sin tocar el cortafuegos.
   Interpreta el registro de Squid: la rapidez por sí sola no
   demuestra un acierto de caché.
4. **Proxy transparente.** Comprueba la interceptación de HTTP en la red aislada
   y una restricción por cliente. Identifica qué componente decide cada caso
   con los contadores de redirección, filtrado y el registro del proxy.
   Explica por qué el modo intercept no puede
   pedir al navegador autenticación de proxy. No interceptes TLS ni instales
   autoridades certificadoras.
5. **Proxy inverso y documentación.** Publica el origen ficticio mediante nginx.
   Comprueba respuesta, caída del origen (502), recuperación y que el cliente
   no alcance directamente el puerto interno. Explica dónde termina cada
   conexión y qué protección faltaría en una publicación real.
6. **Observación gráfica.** Prepara una gráfica de actividad del proxy con
   registros de tus pruebas. Puedes añadir ejemplos ficticios identificados.
   Separa por fuente: Squid (`access.log`, resultado
   de caché y estado HTTP), nftables (reglas de denegación registradas) y nginx
   (`access.log`, por ejemplo HTTP 502). No sumes como si fueran la misma
   población las peticiones vistas por servicios distintos. Indica fuente,
   intervalo, filtros y cantidad de registros; la gráfica no sustituye al log
   ni demuestra por sí sola que la política sea correcta.

No es obligatorio usar una marca o una forma única de diagrama. Si una prueba
falla, conserva el resultado real y explica qué capa examinaste. No conviertas
un tiempo de espera en prueba suficiente de denegación: usa un control positivo,
un contador o un registro que permita atribuir la decisión.

## Qué entregas

Una única `ud04/practica.md` en tu repositorio privado, identificada con
`practica-sad-04-v1` o la versión correspondiente según el procedimiento de
presentación. Incluye:

- esquema de zonas y matriz de flujos;
- comparación de alternativas y criterio de selección;
- decisiones de cortafuegos y proxy con fragmentos pertinentes, sin secretos;
- una tabla de pruebas con resultado observado, capa y evidencia;
- gráfica y explicación de sus límites;
- pasos de instalación, configuración, comprobación, recuperación y retirada
  que permitan repetir el montaje.

Las evidencias de las clases se pueden reutilizar si conservas el comando o
configuración pertinente, el resultado y su interpretación. El issue de
seguimiento, el historial Git, la extensión y el uso de herramientas o agentes
no se puntúan. Si consultas un agente, no incluyas sus conversaciones en la
entrega; contrasta cualquier sugerencia con la documentación o una prueba.

La actividad incluye una breve explicación individual de una decisión de tu
solución y de una variante nueva de flujo o de estado del origen. Forma parte
de la misma evidencia, no es una segunda nota. Puedes consultar documentación
durante la preparación; se valoran la justificación, el contraste y la
transferencia, no recordar comandos de memoria.
Para prepararte, elige una predicción, explica cómo la contrastaste y qué
resultado te habría hecho cambiar de opinión. Puedes usar una fila de la tabla
de pruebas. La misma pauta sirve con y sin IA.

## Plantilla para tu archivo practica.md

Copia este esquema en `ud04/practica.md`, añade filas si las necesitas y
sustituye los corchetes. Son espacios de trabajo, no una solución.

```markdown
# Práctica 4. Control de perímetro y publicación para AulaFP

## 1. Arquitectura y política

[Esquema de zonas y servicios. Hechos del caso, hipótesis y límites del montaje.]

| Origen | Destino | Servicio | Decisión | Motivo |
| ------ | ------- | -------- | -------- | ------ |
|        |         |          |          |        |

## 2. Cortafuegos

[Política por defecto, reglas relevantes, interfaz/hook, contadores y registros.]

## 3. Proxy directo y transparente

[Alcance de ACL, autenticación en modo explícito, destino permitido/rechazado,
prueba de caché e interceptación HTTP. No incluyas credenciales.]

## 4. Proxy inverso

[Origen, escucha del proxy, respuesta, fallo 502, recuperación y límites.]

## 5. Pruebas y diagnóstico

| Prueba | Esperado | Obtenido | Evidencia/capa | Qué demuestra y qué no |
| ------ | -------- | -------- | -------------- | ---------------------- |
|        |          |          |                |                        |

| Incidencia      | Síntoma y causa | Registro o contador | Cambio mínimo | Repetición y límites |
| --------------- | --------------- | ------------------- | ------------- | -------------------- |
| Cortafuegos     |                 |                     |               |                      |
| Acceso al proxy |                 |                     |               |                      |

## 6. Observación gráfica

[Gráfica del proxy con datos propios; otras fuentes por separado. Período, filtros,
cantidad de registros, categorías y límites de interpretación. No combines
conteos de fuentes distintas sin explicar el universo y evitar duplicados.]

## 7. Comparación de alternativas

[Alternativas software/hardware, fuentes técnicas y versiones, prestaciones
publicadas frente a mediciones, criterios y elección para este caso.]

## 8. Instalación, recuperación y retirada

[Requisitos, pasos reproducibles, comprobaciones, recuperación por consola,
retirada del laboratorio y fragmentos de configuración sin secretos.]
```

Consulta la [rúbrica](rubrica.md) antes de presentar la memoria.
