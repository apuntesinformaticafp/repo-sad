# Laboratorio guiado: una pasarela, dos perfiles

Aplica la última [clase de SAD UD03](https://www.apuntesinformaticafp.com/cursos/acceso_remoto_seguro.html)
en tres máquinas Linux desechables. El ejemplo usa Debian 13, OpenSSH y
FreeRADIUS. Reserva una instantánea anterior al montaje y trabaja por la
consola de las VMs: se cambia la configuración PAM de SSH **solo en B**.
No hagas el cambio en el anfitrión, ni uses un puente o reenvíes puertos a
la red física. Usa credenciales ficticias y distintas para cada cuenta.

## 1. Preparar las redes y las herramientas

| VM                        | Red de transporte privada | Red interna privada | Túnel           |
| ------------------------- | ------------------------- | ------------------- | --------------- |
| A · Cliente               | `192.168.56.10/24`        | —                   | `10.203.0.1/32` |
| B · Pasarela              | `192.168.56.11/24`        | `192.168.57.1/24`   | `10.203.0.2/32` |
| C · Servicios e identidad | —                         | `192.168.57.20/24`  | —               |

Crea dos redes virtuales internas separadas. A y B comparten la de transporte;
B y C, la interna. Configura IPs estáticas en las interfaces del laboratorio,
sin pasarela por defecto en ellas. Si las direcciones se solapan con otra red,
cámbialas de forma coherente en los apuntes, la configuración y las pruebas.
Puedes usar una interfaz NAT temporal para instalar paquetes. Desconéctala
antes de arrancar la práctica. Copia a B `sshd-sad.conf` por la consola o
mediante los mecanismos de tu hipervisor.

```bash
# En A
sudo apt update
sudo apt install wireguard-tools iputils-ping openssh-client curl

# En B
sudo apt update
sudo apt install wireguard-tools iputils-ping openssh-server libpam-radius-auth
sudo systemctl disable --now ssh.socket ssh.service

# En C
sudo apt update
sudo apt install freeradius python3
sudo systemctl stop freeradius
```

Configura y levanta el par A/B con los dos archivos `wg-sad.conf` de la clase
«Configuración y verificación de redes privadas virtuales». Comprueba desde A:

```bash
ip route get 10.203.0.2
ping -c 3 10.203.0.2
sudo wg show wg-sad latest-handshakes
```

No habilites reenvío IP ni añadas la red interna a `AllowedIPs`: A solo
necesita llegar a B. B abre cada conexión autorizada al servicio en nombre
del cliente. Comprueba con `ip route get 192.168.57.20` que A no tiene un
camino directo previsto hacia C en el laboratorio.

## 2. C: dos recursos y un verificador remoto

En C, crea dos carpetas de laboratorio separadas. Cada servidor solo
comparte su carpeta. Deja cada comando `http.server` en su propia consola:

```bash
mkdir -p ~/sad-ud03/consultas ~/sad-ud03/mantenimiento
printf '%s\n' PROPUESTA-DEMO > ~/sad-ud03/consultas/index.html
printf '%s\n' MANTENIMIENTO-DEMO > ~/sad-ud03/mantenimiento/index.html
python3 -m http.server 8080 --bind 192.168.57.20 --directory ~/sad-ud03/consultas
```

```bash
python3 -m http.server 8081 --bind 192.168.57.20 --directory ~/sad-ud03/mantenimiento
```

El tramo B → C de estos dos recursos usa HTTP deliberadamente para mostrar
dónde acaba la protección del túnel. En FreeRADIUS, define **B** como cliente:
en `/etc/freeradius/3.0/clients.conf` añade este bloque. Sustituye el marcador
por un secreto aleatorio del laboratorio, distinto de las dos contraseñas;
debes introducir el mismo valor en B. No lo dejes en el repositorio.

```text
client pasarela_sad {
    ipaddr = 192.168.57.1
    secret = SECRETO_COMPARTIDO
}
```

En `/etc/freeradius/3.0/mods-config/files/authorize`, antes de cualquier
entrada `DEFAULT`, añade estas dos cuentas. Cambia cada marcador por una
contraseña ficticia diferente. Usa caracteres alfanuméricos en las
credenciales del laboratorio para evitar tener que escapar caracteres al
copiarlas en la configuración.

```text
direccion Cleartext-Password := "CLAVE_FICTICIA_DIRECCION"
tecnico   Cleartext-Password := "CLAVE_FICTICIA_TECNICO"
```

En el bloque `log` de `/etc/freeradius/3.0/radiusd.conf`, configura
`auth = yes`, `auth_badpass = no` y `auth_goodpass = no`. Comprueba la
configuración, arranca el servicio y localiza las líneas de aceptación y
rechazo en `/var/log/freeradius/radius.log` (o en el diario si la
configuración escribe allí).

```bash
sudo freeradius -C
sudo systemctl start freeradius
```

Usa solo el RADIUS de la red privada de laboratorio. No desactives controles
de validación para que una versión incompatible funcione. Confirma los
paquetes y consulta al docente si el montaje no pasa esa comprobación.

## 3. B: pasarela SSH que consulta a C

Crea cuentas sin contraseña local y prepara la configuración de autenticación
del laboratorio. La línea `auth required` obliga a consultar a C; las líneas
`account` y `session` conservan los controles de cuentas y sesiones del sistema.
Haz una copia de la configuración original de PAM antes de sustituirla y
conserva esa copia hasta terminar:

```bash
sudo adduser --disabled-password --gecos "" direccion
sudo adduser --disabled-password --gecos "" tecnico
sudo cp --no-clobber /etc/pam.d/sshd /root/sshd.pam.sad-original
sudo install -m 0600 /dev/null /etc/pam_radius_sad.conf
sudoedit /etc/pam_radius_sad.conf
sudoedit /etc/pam.d/sshd
```

Contenido de `/etc/pam_radius_sad.conf`, con el secreto que configuraste en C
y una espera de tres segundos:

```text
192.168.57.20:1812 SECRETO_COMPARTIDO 3
```

Contenido completo de `/etc/pam.d/sshd` **solo en B**:

```text
auth required pam_radius_auth.so conf=/etc/pam_radius_sad.conf
@include common-account
@include common-session
```

En A genera una clave de **usuario** desechable para `tecnico` con
`ssh-keygen -t ed25519 -f ~/.ssh/sad-ud03-tecnico`. Instala **solo** su
parte pública en B (`/home/tecnico/.ssh/authorized_keys`). La carpeta debe
pertenecer a `tecnico` y tener permisos `700`; el archivo debe pertenecer a
`tecnico` y tener permisos `600`. Dirección no usa esa clave.

En B ejecuta desde la carpeta que contiene [`sshd-sad.conf`](sshd-sad.conf):

```bash
sudo install -d -m 0755 /run/sshd
sudo ssh-keygen -A
sudo /usr/sbin/sshd -t -f "$PWD/sshd-sad.conf"
sudo /usr/sbin/sshd -D -e -f "$PWD/sshd-sad.conf"
```

La escucha es solo en la IP de WireGuard de B. `PermitOpen` limita el
destino según la cuenta. Dirección debe presentar la credencial remota;
el técnico debe presentar además su clave SSH. Ninguna identidad recibe
una shell. La clave del par WireGuard, la clave de servidor SSH y la clave
del usuario técnico cumplen funciones distintas.

## 4. A: pruebas con una condición distinta cada vez

En B obtén la huella de su clave de servidor con
`ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub`. Coteja desde A la huella
en la primera conexión antes de aceptar la clave del servidor. Después deja
que SSH compruebe la clave conocida. No desactives esa comprobación.

Para consultar como `direccion`, ejecuta en una consola de A:

```bash
ssh -p 2222 -NT -L 127.0.0.1:18080:192.168.57.20:8080 direccion@10.203.0.2
```

En otra consola de A, `curl --max-time 5 http://127.0.0.1:18080/` debe mostrar
`PROPUESTA-DEMO`. Cierra esa sesión SSH antes de la siguiente prueba. Comprueba
el acceso como `tecnico` a mantenimiento:

```bash
ssh -p 2222 -i ~/.ssh/sad-ud03-tecnico -o IdentitiesOnly=yes \
    -NT -L 127.0.0.1:18080:192.168.57.20:8081 tecnico@10.203.0.2
```

Repite el `curl` y comprueba `MANTENIMIENTO-DEMO`. Ya tienes una prueba de que
el recurso está operativo. Cierra SSH y repite el intento al mismo destino
con `direccion` y una credencial correcta. Lanza el `curl`: el destino está
denegado y la consola de SSH muestra el rechazo del canal. Que se haya abierto
el puerto **local** de reenvío no acredita que el recurso remoto sea accesible.

Repite una conexión con la contraseña incorrecta y compara el resultado con
la anterior: ahora se rechaza la identidad y no se abre el canal de
aplicación. Prueba también el acceso técnico con
`-o PubkeyAuthentication=no` y sin `-i`: la pasarela debe rechazarlo antes
de pedirle la credencial remota. Por último, detén FreeRADIUS en C
(`sudo systemctl stop freeradius`), inicia una **nueva** conexión y
comprueba que no se concede acceso. Si arrancas de nuevo el servicio,
repite la prueba positiva para verificar la recuperación. Relaciona el
resultado de SSH en B con la aceptación, el rechazo o la indisponibilidad
observados en C. No uses un volcado de depuración con contraseñas como
evidencia.

### Comprobación razonada

Un mismo cliente mantiene el túnel de red en los tres casos. La identidad
válida de `direccion` no autoriza el flujo de mantenimiento; el registro
de la pasarela y el control positivo de `tecnico` distinguen ese caso del
servidor caído. Con credencial incorrecta hay un rechazo del servicio de
identidad; con ese servicio detenido no hay respuesta. El cliente puede
recibir un rechazo genérico en ambos casos: la causa se comprueba en B y C,
no por el mensaje de cliente aislado.

Al terminar, cierra las sesiones y el proceso de SSH de B, detén los
servicios de C y usa `sudo wg-quick down wg-sad` en A y B. En B restaura
PAM con `sudo cp /root/sshd.pam.sad-original /etc/pam.d/sshd`. Si vuelves
a usar una VM, vuelve a la instantánea del laboratorio tomada antes del montaje.

Referencias: [WireGuard Quick Start](https://www.wireguard.com/quickstart/),
[opciones de OpenSSH](https://man.openbsd.org/sshd_config) y
[módulo PAM de FreeRADIUS](https://github.com/FreeRADIUS/pam_radius).
