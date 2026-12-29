# Laboratorio guiado: cortafuegos y proxies en redes privadas

Ejemplo para las clases de SAD UD04. Diseñado para Debian 13, nftables, Squid
6 y nginx. Contrasta las versiones instaladas antes de usar directivas. Las
referencias se consultaron el 29/12/2026:

- [nftables: cadenas base y hooks](https://wiki.nftables.org/wiki-nftables/index.php/Configuring_chains)
- [Squid: `http_port`](https://www.squid-cache.org/Doc/config/http_port/)
- [Squid: `http_access`](https://www.squid-cache.org/Doc/config/http_access/)
- [Squid: `auth_param`](https://www.squid-cache.org/Doc/config/auth_param/)
- [nginx: módulo proxy](https://nginx.org/en/docs/http/ngx_http_proxy_module.html)

El montaje usa tres VMs desechables:

| VM           | Red exterior privada | Red interna privada | Función                                                                      |
| ------------ | -------------------- | ------------------- | ---------------------------------------------------------------------------- |
| A · cliente  | `192.168.56.10/24`   | —                   | Añade `192.168.56.12/24` como segundo origen de prueba en la misma interfaz. |
| B · pasarela | `192.168.56.11/24`   | `192.168.57.1/24`   | Router, cortafuegos, proxy directo/transparente y proxy inverso.             |
| C · origen   | —                    | `192.168.57.20/24`  | Respuestas HTTP ficticias en los puertos 80 y 8080.                          |

Usa dos redes virtuales privadas separadas, sin puente con redes reales. Los
nombres de interfaz varían: identifica las interfaces en B con `ip -br link`
y adapta `sad-ud04.nft`. No añadas un gateway a redes físicas ni configures
servicios reales. Mantén las consolas de las VMs abiertas.

## 1. Preparar direccionamiento y servicio de prueba

Configura direcciones estáticas; sustituye `WAN_IF` y `LAN_IF` por interfaces
reales (en A/C, `IFACE`):

```bash
# A: solo red privada exterior
sudo ip addr add 192.168.56.10/24 dev IFACE
sudo ip addr add 192.168.56.12/24 dev IFACE
# B: una interfaz por cada red privada
sudo ip addr add 192.168.56.11/24 dev WAN_IF
sudo ip addr add 192.168.57.1/24 dev LAN_IF
# C: solo red privada interna
sudo ip addr add 192.168.57.20/24 dev IFACE
```

En A añade una ruta hacia C por B; en C añade la ruta de retorno hacia la red
exterior por B. Activa el reenvío IPv4 en B solo para esta VM de laboratorio.
Comprueba rutas con `ip route get`; no continúes si el cliente ya tiene un
camino alternativo a C.

Como referencia, en A usa `sudo ip route add 192.168.57.0/24 via 192.168.56.11`;
en C, `sudo ip route add 192.168.56.0/24 via 192.168.57.1`. En B activa
temporalmente el reenvío con `sudo sysctl -w net.ipv4.ip_forward=1`. Son
cambios de laboratorio no persistentes; no los apliques en el anfitrión.

Instala herramientas después de conectar temporalmente las VMs a un medio de
descarga autorizado; desconecta esa interfaz antes de probar:

```bash
# A
sudo apt update
sudo apt install curl iproute2

# B
sudo apt update
sudo apt install nftables squid apache2-utils nginx iproute2 python3

# C
sudo apt update
sudo apt install python3
```

Tras copiar `origen_http.py` a C por la consola o un mecanismo aislado del
hipervisor, inicia dos servidores HTTP ficticios en consolas separadas:

```bash
sudo python3 origen_http.py 80
```

```bash
python3 origen_http.py 8080
```

El segundo proceso devuelve `Cache-Control: public, max-age=60` y un contador
de respuestas, para distinguir una petición que llegó al origen de una servida
desde caché. El HTTP sin TLS solo sirve para esta red privada. No reutilices
ni publiques credenciales reales.

## 2. Cortafuegos de B

Copia `sad-ud04.nft` a B y sustituye los marcadores de interfaces por nombres
existentes. Revisa cada línea antes de cargarla:

```bash
sudo nft -c -f sad-ud04.nft
sudo nft -f sad-ud04.nft
sudo nft list table inet sad_ud04
```

La tabla de filtro usa `input` para servicios locales de B y `forward` para
tráfico que atraviesa B. La política de tránsito deniega A → C directamente;
los clientes solo usan los servicios de proxy en B. No uses `flush ruleset`.
Antes de probar, comprueba en B con `ss -lnt` que 8081 está libre. En una
carpeta vacía de B ejecuta `python3 -m http.server 8081 --bind 192.168.56.11`.
Será una escucha temporal hasta que configures nginx. Desde A compara:

```bash
curl --noproxy '*' --interface 192.168.56.10 --max-time 4 http://192.168.56.11:8081/
curl --noproxy '*' --interface 192.168.56.10 --max-time 4 http://192.168.57.20:8080/
```

Anota el cambio de contadores en `input` y `forward` entre intentos. Comprueba
en C que 8080 escucha. Una conexión puede generar varios paquetes.

### Incidencia de cortafuegos

Conserva el fichero válido. En una copia quita **solo 8081** de la lista
de puertos de la regla `input` para `.10`. Valida la copia con `nft -c -f`
como administrador. Desde la consola de B elimina únicamente la tabla
`inet sad_ud04` y carga la copia con `sudo nft -f NOMBRE_DE_LA_COPIA`.
No acumules reglas recargando sobre la tabla anterior.

Repite las dos pruebas con conexiones nuevas. Comprueba escucha, contadores
y `sudo journalctl -k --since "5 minutes ago" | grep 'SAD-UD04 input denied'`.
Relaciona origen y puerto de destino con el intento. Si el entorno no conserva
ese registro, indícalo y usa la muestra ficticia de la clase de diagnóstico:
`SAD-UD04 input denied IN=wan0 SRC=192.168.56.10 DST=192.168.56.11 PROTO=TCP DPT=8081`.
Restaura la tabla original
con el mismo procedimiento y repite ambos controles. ¿Qué acceso se recuperó?
¿Cuál debe seguir denegado? Detén el servidor temporal con Ctrl+C.

**Retirada al terminar el laboratorio:** conserva el filtro durante las
pruebas de proxy. Para retirar lo creado aquí:

```bash
sudo nft delete table inet sad_ud04
sudo nft delete table ip sad_ud04_nat
```

La segunda orden se usa solo si cargaste `sad-ud04-nat.nft` para el modo
transparente de la sección 4.
Si una tabla no existe, registra que ya estaba retirada; no borres tablas de
otros ejercicios o gestores.

## 3. Proxy directo con Squid

Haz una copia de la configuración de Squid antes de editar. Localiza el
ayudante de autenticación con `dpkg -L squid | grep basic_ncsa_auth`; crea una
cuenta de laboratorio con `sudo htpasswd -c /etc/squid/ud04-users alumnado`.
No incluyas la contraseña en comandos guardados ni en la entrega.
En Debian comprueba que el ayudante puede leer el archivo: `sudo chgrp proxy
/etc/squid/ud04-users` y `sudo chmod 640 /etc/squid/ud04-users`. Usa un
archivo nuevo y exclusivo del laboratorio; `htpasswd -c` sobrescribe uno existente.

Adapta `squid-ud04.conf` a la ruta del ayudante encontrada. La configuración
usa el puerto explícito 3128 y solo permite al cliente de laboratorio llegar
al origen en C:8080 tras autenticarse.

Comprueba `systemctl is-active squid` y `sudo ss -lntp`. Si el servicio
de la VM está activo, anota su estado y detenlo con `sudo systemctl stop squid`
antes de iniciar la instancia en primer plano. Mantén su consola abierta.

```bash
sudo squid -k parse -f "$PWD/squid-ud04.conf"
sudo squid -N -f "$PWD/squid-ud04.conf"
```

Desde A realiza peticiones sin credenciales, con contraseña incorrecta y
después con credenciales válidas. Omite `--proxy-user alumnado` para la primera.
Usa `curl --proxy-user` con contraseña solicitada sin eco en la terminal, o el
diálogo seguro del cliente. Comprueba también un destino de prueba no
permitido. Consulta el registro con `sudo tail -f /var/log/squid/access.log`.
Para correlacionar el descarte de nftables consulta `sudo nft list table
inet sad_ud04` y, si el kernel registra los mensajes, `sudo journalctl -k -f`.

Repite dos veces la petición cacheable. Compara los marcadores del origen y el
código de resultado de Squid (`TCP_MISS`, `TCP_MEM_HIT` u otro que corresponda).
No infieras un acierto por el tiempo de respuesta.

Desde A usa este control y cambia un único dato en cada prueba:

```bash
curl --noproxy '' --interface 192.168.56.10 --proxy http://192.168.56.11:3128 \
  --proxy-user alumnado -i http://192.168.57.20:8080/
```

Conserva el usuario y el destino y cambia la dirección local a `.12`.
Vuelve a `.10` y cambia el puerto de destino a 80. En ambos casos comprueba
si la petición llegó a Squid y qué condición de acceso cambió. Para ensayar
la caché, usa dos veces la misma URL permitida dentro de los 60 segundos.

### Incidencia de acceso al proxy

Conserva el filtro correcto. Con `.10` como origen, detén Squid, cambia temporalmente
`lab_client` para que coincida con `192.168.56.12/32` en vez de `.10/32`,
valida la configuración y vuelve a iniciar. Desde A, registra el rechazo y
localiza la ACL implicada. Restaura `.10/32`, valida y repite el control
positivo. Compara el registro de Squid y el contador de entrada en B con la
incidencia de cortafuegos. ¿Qué evidencia permite localizar cada fallo?
No cambies otras reglas ni mantengas la incidencia en la configuración final.

## 4. Interceptación HTTP de laboratorio

**La interceptación no admite autenticación de proxy:** el cliente cree que
habla con el origen y no responde al desafío del proxy. Se restringe por la
dirección ficticia del cliente y se limita a HTTP en el laboratorio.

La escucha `intercept` y sus ACL ya aparecen en `squid-ud04.conf`; el propio
puerto deshabilita la autenticación de proxy. Valida la sintaxis antes de
iniciar. En B copia `sad-ud04-nat.nft`, sustituye la interfaz exterior y
cárgalo solo después de revisar interfaz y destino:

```bash
sudo nft -c -f sad-ud04-nat.nft
sudo nft -f sad-ud04-nat.nft
```

Desde A realiza estas dos peticiones sin proxy explícito:

```bash
curl --noproxy '*' --interface 192.168.56.10 --max-time 5 http://192.168.57.20/
curl --noproxy '*' --interface 192.168.56.12 --max-time 5 http://192.168.57.20/
```

Antes y después de cada intento consulta `sudo nft list table ip sad_ud04_nat`,
el filtro y `access.log`. En esta tabla solo `.10` se redirige. Para `.12`
busca el descarte en `forward`: si la petición no llega a Squid, no puedes
atribuirle el rechazo. Contrasta con `.12` en el puerto explícito del apartado 3.
Retira la redirección con `sudo nft delete table ip sad_ud04_nat`.
No uses interceptación HTTPS, `ssl-bump` ni
instales una CA.

## 5. Proxy inverso

Comprueba que has detenido el servidor temporal de B y que C:8080 sigue
en escucha. Inserta el bloque de `nginx-ud04.conf` dentro del contexto `http {}` de la
configuración de nginx en B. En Debian 13 puedes copiarlo una sola vez a
`/etc/nginx/conf.d/nginx-ud04.conf` si el `http {}` incluye `conf.d/*.conf`.
Valida con `nginx -t`, inicia o recarga el servicio según la VM y solicita
desde A el puerto 8081 de B. El origen se mantiene en C:8080. Detén el origen:
nginx debe informar de un error de upstream (habitualmente HTTP 502); al
restaurarlo, la petición vuelve a responder.

Comprueba también que A no puede abrir directamente C:8080, mientras que el
proxy inverso sí llega al origen. Un `502` apunta a un problema entre el proxy
y su origen; no justifica abrir el acceso directo desde A.

```bash
# En A, antes, durante y después de detener solo el proceso de C:8080
curl --noproxy '*' --interface 192.168.56.10 --max-time 5 -i http://192.168.56.11:8081/
curl --noproxy '*' --interface 192.168.56.10 --max-time 5 -i http://192.168.57.20:8080/
```

## 6. Registros y gráfica

Para la práctica representa al menos una serie de tu `access.log` de Squid.
Por ejemplo, filtra las peticiones explícitas al recurso de prueba y agrupa
por resultado de caché. Conserva también una línea que permita revisar el
recuento. Puedes practicar con muestras ficticias adicionales. Trabaja sin
contraseñas, cabeceras de autorización ni datos de navegación personal:

- Squid: `access.log`; resume por resultado de caché y estado HTTP.
- nftables: mensajes con prefijos `SAD-UD04 input denied` o
  `SAD-UD04 forward denied`, si el kernel los conserva; resume denegaciones
  por cadena. La regla directa A → C incrementa contador pero no emite log
  propio, así que para ella consulta su contador.
- nginx: su propio `access.log` y, si explicas el motivo de upstream, el
  `error.log`; resume estados como 502.

Importa una tabla de resumen de cada fuente en LibreOffice Calc u otra
herramienta gráfica y usa paneles/gráficas separados. No sumes peticiones de
Squid y nginx como si fueran una población única: pueden observar recorridos
distintos de una misma actividad.

Una gráfica de frecuencias no demuestra por sí sola que la regla sea correcta,
que una persona concreta haya navegado ni que un resultado sea malicioso.
Anota origen, período, filtros y número de registros de cada gráfica y conserva
el extracto necesario para explicar la interpretación.

## Retirada segura

Detén procesos de prueba, restaura las configuraciones que copiaste y el estado
inicial de los servicios, elimina la cuenta de prueba y retira
solo las tablas propias de este laboratorio y verifica desde consola el estado
final. Restaura también las rutas, direcciones y reenvío originales o vuelve
a la instantánea inicial de cada VM. No ejecutes estas reglas en el anfitrión.

## Comparación opcional con OPNsense

Usa esta variante al estudiar alternativas de cortafuegos. Conserva una
instantánea antes de empezar. No sustituye a las pruebas de los proxies.

1. Compara las fichas [DEC2687](https://shop.opnsense.com/product/dec2687-opnsense-rack-security-appliance/)
   y [DEC2752](https://shop.opnsense.com/product/dec2752-opnsense-rack-security-appliance/).
   Localiza la columna del modelo exacto, el número y tipo de interfaces,
   `Firewall Throughput`, `Threat Protection Throughput` y las notas del ensayo.
   ¿Qué cifra usarías para dimensionar una instalación con inspección activa?
   Anota qué datos te faltan para recomendar un equipo a AulaFP.
2. Con la redirección retirada, comprueba desde `.10` los accesos directos a
   C:80 y C:8080. Guarda los contadores de tránsito de B y verifica que ambos
   servicios están disponibles en C. Apaga B antes de reutilizar sus direcciones.
3. Si dispones de recursos, crea una VM independiente con la
   [ISO oficial y las indicaciones de virtualización](https://docs.opnsense.org/manual/virtuals.html)
   de OPNsense (FreeBSD, mínimo 3 GB de RAM y disco recomendado de al menos
   8 GB). Usa solo las dos redes privadas. Por consola asigna LAN al lado de A
   (`192.168.56.11/24`) y WAN al lado de C (`192.168.57.1/24`), sin puerta
   de enlace externa ni DHCP. Comprueba los nombres por MAC y conserva consola.
4. Desde A abre la interfaz web de LAN. Solo en esta VM aislada, permite
   direcciones privadas en la WAN ficticia y desactiva la traducción de salida
   automática para conservar el origen de la prueba. Mantén la regla de acceso
   administrativo. En [las reglas de LAN](https://docs.opnsense.org/manual/firewall.html#firewall-rules)
   sitúa bloqueos IPv4 TCP desde `.10` hacia C en 80 y 8080 antes del permiso
   general de LAN. Activa registro, aplica y repite ambos intentos nuevos.
5. Como control, permite temporalmente solo `.10` → C:80 por encima de los
   bloqueos. Repite 80 y 8080, consulta los eventos y comprueba el origen en C.
   Retira el permiso y repite con una conexión nueva. Apaga esta VM antes de
   recuperar B. Verifica rutas y aislamiento tras restaurar la instantánea.

Compara **los mismos flujos** con las dos pasarelas. Relaciona cada resultado
con la interfaz, regla y registro o contador. La VM permite verificar la política
en otra plataforma. Las prestaciones de los dispositivos físicos siguen siendo
datos del fabricante. Diferencia lo ejecutado, lo documentado y lo pendiente.
Referencias consultadas el 29/12/2026.
