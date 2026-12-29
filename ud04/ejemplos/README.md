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

| VM           | Red exterior privada | Red interna privada | Función                                                                               |
| ------------ | -------------------- | ------------------- | ------------------------------------------------------------------------------------- |
| A · cliente  | `192.168.56.10/24`   | —                   | Cliente autorizado. Se puede añadir `192.168.56.12/24` como segundo origen de prueba. |
| B · pasarela | `192.168.56.11/24`   | `192.168.57.1/24`   | Router, cortafuegos, proxy directo/transparente y proxy inverso.                      |
| C · origen   | —                    | `192.168.57.20/24`  | Respuestas HTTP ficticias en los puertos 80 y 8080.                                   |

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
sudo apt install nftables squid apache2-utils nginx iproute2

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
Para retirar lo creado aquí:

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

Adapta `squid-ud04.conf` a la ruta del ayudante encontrada. La configuración
usa el puerto explícito 3128 y solo permite al cliente de laboratorio llegar
al origen en C:8080 tras autenticarse. Valida antes de iniciar:

```bash
sudo squid -k parse -f "$PWD/squid-ud04.conf"
sudo squid -N -f "$PWD/squid-ud04.conf"
```

Desde A realiza peticiones con credencial válida, incorrecta y ausente. Usa
`curl --proxy-user` con contraseña solicitada sin eco en la terminal, o el
diálogo seguro del cliente. Comprueba también un destino de prueba no
permitido. Consulta el registro con `sudo tail -f /var/log/squid/access.log`.
Para correlacionar el descarte de nftables consulta `sudo nft list table
inet sad_ud04` y, si el kernel registra los mensajes, `sudo journalctl -k -f`.

Repite dos veces la petición cacheable. Compara los marcadores del origen y el
código de resultado de Squid (`TCP_MISS`, `TCP_MEM_HIT` u otro que corresponda).
No infieras un acierto por el tiempo de respuesta.

Para ensayar una incidencia acotada, detén Squid, cambia temporalmente
`lab_client` para que coincida con `192.168.56.12/32` en vez de `.10/32`,
valida la configuración y vuelve a iniciar. Desde A, registra el rechazo y
localiza la ACL implicada. Restaura `.10/32`, valida y repite el control
positivo. No cambies otras reglas ni mantengas la incidencia en la entrega.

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

Desde A solicita directamente `http://192.168.57.20/`, sin configurar proxy
en `curl`. Comprueba en `access.log` que Squid observó la petición. Repite
desde el segundo origen de laboratorio no autorizado si lo preparaste. Retira
la redirección al terminar. No uses interceptación HTTPS, `ssl-bump` ni
instales una CA.

## 5. Proxy inverso

Inserta el bloque de `nginx-ud04.conf` dentro del contexto `http {}` de la
configuración de nginx en B (no lo añadas como fichero completo de nivel raíz).
Valida con `nginx -t`, inicia o recarga el servicio según la VM y solicita
desde A el puerto 8081 de B. El origen se mantiene en C:8080. Detén el origen:
nginx debe informar de un error de upstream (habitualmente HTTP 502); al
restaurarlo, la petición vuelve a responder.

Comprueba también que A no puede abrir directamente C:8080, mientras que el
proxy inverso sí llega al origen. Un `502` apunta a un problema entre el proxy
y su origen; no justifica abrir el acceso directo desde A.

## 6. Registros y gráfica

Usa muestras ficticias o acotadas y separa los registros por servicio, sin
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

Detén procesos de prueba, restaura las configuraciones que copiaste, retira
solo las tablas propias de este laboratorio y verifica desde consola el estado
final. No ejecutes estas reglas en el anfitrión.
