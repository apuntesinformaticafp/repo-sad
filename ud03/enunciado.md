# Práctica 3. Acceso remoto a AulaFP

## El encargo

AulaFP tiene la web y el correo públicos y un servidor de ficheros interno.
Dirección necesita consultar una propuesta desde fuera de la oficina. El
personal técnico necesita acceder a un servicio de mantenimiento. Dirección
no tiene permiso para usar ese servicio y la red de ficheros no debe quedar
accesible directamente desde fuera.

Trabaja con el [caso AulaFP](https://www.apuntesinformaticafp.com/actividades/sad/caso_aulafp.html)
y los [apuntes de acceso remoto](https://www.apuntesinformaticafp.com/cursos/acceso_remoto_seguro.html).
La dedicación orientativa es de **entre dos y tres horas**. Las dos cuentas, el
documento y el servicio de mantenimiento son ficticios. Prepara el entorno
durante las clases y reutiliza las pruebas que hayas conservado; la entrega
integra y comprueba el recorrido.

## El laboratorio

Sigue el [laboratorio guiado](ejemplos/README.md) para instalar la pasarela y
el servicio de identidad. Usa redes virtuales privadas de laboratorio, sin
puente con redes reales y sin publicar puertos en internet. No uses cuentas
personales, secretos reales ni servicios del anfitrión.

| Rol                    | Conexiones de referencia                                           | Función                                                                              |
| ---------------------- | ------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| A · Cliente remoto     | `192.168.56.10`; túnel `10.203.0.1/32`                             | Prueba los perfiles `direccion` y `tecnico`.                                         |
| B · Pasarela           | `192.168.56.11`; túnel `10.203.0.2/32`; red interna `192.168.57.1` | Termina el túnel y permite solo las conexiones de aplicación autorizadas.            |
| C · Servicios internos | `192.168.57.20`, sin interfaz en la red de A                       | Aloja dos servicios de prueba y el servidor de autenticación remoto del laboratorio. |

Puedes usar otro direccionamiento privado sin solapamientos, si lo documentas.
Usaremos como referencia `192.168.57.20:8080` para consultas y
`192.168.57.20:8081` para mantenimiento. Son dos servicios conocidos que
responden con marcadores diferentes; no hace falta implantar un gestor
documental ni un sistema de administración. La web y el correo se sitúan en el
esquema, pero no se despliegan. No hace falta configurar un cortafuegos de
producción ni un proxy.

## Qué debes comprobar

1. **Arquitectura.** Dibuja exterior, DMZ, pasarela y red interna. Sitúa web,
   correo y ficheros. Explica qué usa cada perfil y dónde terminan el túnel de
   red y la conexión segura de aplicación. Distingue tu propuesta para AulaFP
   de los elementos que has montado.
2. **Túnel de red.** Configura el par de la clase. Registra la ruta de A
   hacia la IP de túnel de B, el intercambio reciente y una prueba desde A
   que compruebe el alcance sin dar por accesible toda la red interna. Indica
   qué demuestra cada resultado. Si una prueba falla, conserva la
   observación y explica qué contrastaste en lugar de sustituirla por el
   resultado esperado.
3. **Pasarela y métodos de autenticación.** En B, configura un acceso de
   aplicación limitado a los dos destinos previstos, con permisos por
   perfil: `direccion` solo a consultas; `tecnico` solo a mantenimiento.
   Comprueba que A usa la pasarela y no conecta directamente con C. Explica
   cómo se verifica la identidad de B y dónde se valida a cada persona;
   distingue ambos de la clave del par de la VPN. Registra los métodos
   configurados para ambos perfiles y qué ocurre si la credencial es
   incorrecta o si `tecnico` no presenta su clave. Si usas otro montaje,
   comprueba de forma equivalente una credencial ausente o incorrecta.
4. **Identidad remota.** Instala o configura en C un servicio de autenticación
   que B consulte para validar a las cuentas de prueba. Muestra el resultado
   con una credencial válida y otra incorrecta, y qué ocurre en un **nuevo**
   acceso cuando el servicio no responde. Correlaciona la decisión de B con
   un registro del servicio o constancia de su indisponibilidad. Una cuenta
   local de B o un diagrama no demuestran la integración.

| Prueba                                   | Qué debe permitir distinguir                                                       |
| ---------------------------------------- | ---------------------------------------------------------------------------------- |
| Ruta e intercambio A → B                 | Selección del camino y funcionamiento del túnel.                                   |
| `direccion` → consultas, por B           | Acceso por la pasarela, perfil autorizado y respuesta del destino.                 |
| `tecnico` → mantenimiento, por B         | Control positivo: el destino de mantenimiento está operativo.                      |
| `direccion` → mantenimiento, por B       | Identidad válida; rechazo debido al permiso, no a que el destino esté apagado.     |
| A → C directamente                       | El cliente no llega al servicio por un camino alternativo al ensayado.             |
| Nueva conexión con credencial incorrecta | Rechazo de autenticación, antes de autorizar un recurso.                           |
| Nueva conexión sin servicio de identidad | El fallo del servicio no concede acceso y se distingue de una credencial inválida. |

### Ejemplo parcial

El cliente obtiene `PROPUESTA-DEMO` a través de B tras autenticarse como
`direccion`. Esto comprueba un recorrido permitido. No demuestra qué ocurrirá
al pedir mantenimiento. Para saberlo, conserva el resultado del perfil
`tecnico` sobre ese destino y busca la decisión de la pasarela para
`direccion`. Si solo hay un tiempo de espera, falta evidencia para atribuir
el fallo al permiso.

### Durante el trabajo

Comprueba al empezar que puedes usar tu repositorio privado y arrancar la red
de laboratorio. Si tu equipo no puede ejecutar el montaje, indícalo en esa
comprobación para acordar un entorno aislado equivalente antes de la entrega.
Lleva a un _issue_ formativo una sola decisión: qué esperabas,
qué evidencia consultaste y qué cambiaste o mantuviste. Si usas un agente,
escribe la predicción antes de consultarlo y menciona una sugerencia que
contrastaste con la prueba o documentación. Puedes hacer el contraste sin
agente. En la devolución se puede cambiar un dato del escenario para que
expliques qué repetirías y por qué. El _issue_ no es una entrega calificable.

## Qué entregas

Un único `ud03/practica.md` en tu repositorio privado, identificado con
`practica-sad-03-v1` o la versión correspondiente según el procedimiento de
presentación. Incluye el esquema con sus límites y una tabla como esta:

| Origen, perfil y destino | Esperado | Obtenido y evidencia breve | Capa y explicación |
| ------------------------ | -------- | -------------------------- | ------------------ |
| …                        | …        | …                          | …                  |

Añade solo los fragmentos de configuración necesarios para reproducir las
decisiones, con los secretos sustituidos por marcadores. No incluyas
contraseñas, claves privadas, configuraciones completas con secretos ni
conversaciones con agentes. Cierra los túneles y detén los servicios de
laboratorio al terminar. Usa la [rúbrica](rubrica.md) para autoevaluarte.

## Plantilla para tu archivo practica.md

Copia el contenido del siguiente bloque en `ud03/practica.md`. Las filas vacías
son espacios para completar, no ejemplos de solución.

```markdown
# Práctica 3. Acceso remoto a AulaFP

## 1. Arquitectura

[Esquema de exterior, DMZ, pasarela y red interna, con web, correo y ficheros.
Qué usa cada perfil, dónde terminan el túnel de red y la conexión de
aplicación, y límites entre tu propuesta para AulaFP y el montaje.]

## 2. Túnel de red

[Configuración del par sin secretos; ruta, intercambio y prueba de alcance
desde A, con lo que demuestra cada resultado.]

## 3. Pasarela y métodos de autenticación

[Métodos configurados para cada perfil, cómo se verifica la identidad de B y
distinción entre el par de la VPN y la cuenta personal.]

## 4. Identidad remota

[Servicio de identidad en C, integración con B y correlación con sus
registros.]

## Pruebas

| Origen, perfil y destino                 | Esperado | Obtenido y evidencia breve | Capa y explicación |
| ---------------------------------------- | -------- | -------------------------- | ------------------ |
| Ruta e intercambio A → B                 |          |                            |                    |
| `direccion` → consultas, por B           |          |                            |                    |
| `tecnico` → mantenimiento, por B         |          |                            |                    |
| `direccion` → mantenimiento, por B       |          |                            |                    |
| A → C directamente                       |          |                            |                    |
| Nueva conexión con credencial incorrecta |          |                            |                    |
| `tecnico` sin su clave                   |          |                            |                    |
| Nueva conexión sin servicio de identidad |          |                            |                    |
| Recuperación del servicio de identidad   |          |                            |                    |

## Cierre

[Fragmentos de configuración con marcadores en lugar de secretos, límites de
las pruebas y qué quedaría por demostrar.]
```
