# Rúbrica de la práctica 3 de SAD

**Total: 10 puntos.** La práctica vale el 50 % de la unidad.

| Criterio                               | Máximo | Evidencia y crédito parcial                                                                                                                                                                                                                                             |
| -------------------------------------- | -----: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Configuración y comprobación de la VPN |      3 | Hasta 1 por configurar extremos, direcciones y alcance coherentes; 1 por comprobar ruta, intercambio y comunicación; 1 por relacionar el acceso de aplicación con el túnel y explicar el límite de sus pruebas.                                                         |
| Implantación de la pasarela            |      3 | Hasta 1 por implantar y justificar el paso por B entre zonas sin acceso directo a la red interna; 1 por aplicar acceso limitado por perfil y destino; 1 por comprobar un acceso permitido y atribuir el rechazo de otro al control de la pasarela.                      |
| Métodos de autenticación de usuarios   |      2 | Hasta 1 por configurar y justificar los métodos de usuario y explicar cómo se verifica la pasarela; 1 por distinguir par y cuenta y comprobar el efecto de presentar u omitir las credenciales exigidas, o de presentar una incorrecta.                                 |
| Integración de la autenticación remota |      2 | Hasta 1 por configurar el servicio remoto y su conexión con B sin dejar un camino local que sustituya la validación en las pruebas; 1 por acreditar la consulta remota y distinguir en un nuevo intento la indisponibilidad del servicio de un rechazo de credenciales. |

El esquema y las justificaciones sirven para valorar si la configuración
implantada se ajusta al caso. Por ejemplo, argumenta qué aporta limitar el
túnel y por qué el servicio interno no se publica. No constituyen otra
nota. Si una prueba falla, el diagnóstico puede demostrar
parte del criterio: indicar el síntoma, dónde lo comprobaste y la conclusión
que permiten los datos. El diagnóstico no demuestra que la configuración
funcione. Un fallo de identidad no demuestra, además, un fallo en la política
por perfil: se valora cada control con su evidencia pertinente.

El _issue_ de seguimiento, los mensajes a un agente, el historial y la
extensión del documento no puntúan. La evidencia es la configuración
pertinente, el resultado y su interpretación.
