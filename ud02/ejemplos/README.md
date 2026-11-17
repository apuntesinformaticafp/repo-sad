# Ejemplos ejecutables de SAD UD02

Estos guiones complementan las explicaciones de los apuntes. Se ejecutan desde
la raíz de tu repositorio privado y usan solo herramientas locales y archivos
ficticios. No requieren `sudo` ni contactan servicios externos.

```console
bash ud02/ejemplos/01-proteccion-documento.sh
bash ud02/ejemplos/02-tls-local.sh
bash ud02/ejemplos/03-copia-restauracion.sh
bash ud02/ejemplos/04-amenazas-controladas.sh
bash ud02/ejemplos/05-deteccion-local.sh
```

Cada ejecución crea una carpeta nueva dentro de `ud02/lab/`, que está excluida
de Git. Si ya existe una carpeta con el mismo nombre base, el guion crea otra
con un sufijo aleatorio: no sobrescribe resultados anteriores. Los guiones y
esta documentación sí forman parte del repositorio público.

## 01 · Cifrado, hash y firma

`01-proteccion-documento.sh` crea un contrato ficticio, cifra y recupera una
copia con AES-256-CBC y PBKDF2, compara resúmenes SHA-256 y firma el original con
una clave desechable. Solicita la contraseña de cifrado de forma interactiva;
no la pongas en la línea de comandos. También comprueba que la firma no valida
una copia alterada.

La clave privada de firma queda sin contraseña para simplificar el ejercicio.
Es desechable, se guarda con permisos restringidos bajo `ud02/lab/` y no debe
publicarse ni reutilizarse.

## 02 · TLS local

`02-tls-local.sh` genera un certificado autofirmado de corta duración para
`local.test`, inicia un servicio que escucha **solo en `127.0.0.1`** y prueba la
conexión con el nombre correcto, con otro nombre y sin confiar explícitamente
en el certificado. El propio guion detiene el servicio al terminar.

El certificado se confía solo en estas pruebas de OpenSSL: el guion no lo
instala en el sistema o el navegador ni contacta con `local.test` fuera de
localhost.

## 03 · Copia y restauración

`03-copia-restauracion.sh` crea un contrato y una nómina ficticios, limita sus
permisos, genera un archivo `tar` y lo restaura en un directorio vacío. Compara
contenido y permisos sin sobrescribir los originales.

## 04 · Comportamientos simulados y observación

El guion conserva un contrato ficticio original y prepara dos escenarios:
alteración de una copia y copia idéntica a otro destino **local**. Compara bytes
y SHA-256 y guarda las observaciones. No cifra para extorsionar, no ejecuta
adjuntos, no configura persistencia, no transmite datos ni reproduce un ataque.
Relaciona cada efecto con una amenaza y una medida; explica qué no demuestra
esta simulación sobre el comportamiento de malware real.

## 05 · Implantar y comprobar detección con ClamAV

Reconstruye Codespaces para incorporar `clamav`. La instalación descarga paquetes
desde los repositorios del sistema; **las pruebas posteriores no usan red**.
No se requiere `freshclam`, una base completa de firmas ni un servicio residente.
No descargues muestras ni uses EICAR: aquí basta un marcador propio inerte.

El guion configura una regla local `reglas.ndb`, crea un control normal, un
marcador y una variante. Invoca `clamscan` con **esa base explícita**:

- Control normal: código 0.
- Marcador conocido: código 1 y coincidencia con la regla.
- Variante 02: código 0, porque la regla solo cubre 01.
- Aislamiento: código 1; `--move` retira el marcador a cuarentena.
- Comprobación posterior: código 0 sobre entrada; el marcador conserva sus bytes
  en cuarentena y el control normal permanece.

Un código 2 es un error, no un análisis limpio. Lee el guion y la regla antes
de ejecutarlos. En tu carpeta generada, añade una segunda regla cambiando el
patrón hexadecimal final `31` (carácter `1`) por `32` (carácter `2`) y el nombre
de firma. Analiza de nuevo **solo** `entrada/variante.bin`: ahora debe devolver 1.
No ejecutes los `.bin`, que solo son datos de prueba.

La cuarentena no desinfecta una máquina ni elimina el fichero: lo retira del
directorio analizado y lo conserva para revisar. Que un archivo no coincida con
esta regla no demuestra que sea seguro. Una carpeta con permisos restringidos
no es por sí sola una sandbox para malware.

Referencias oficiales:
[formato NDB](https://docs.clamav.net/manual/Signatures/ExtendedSignatures.html)
y [opciones de ClamAV](https://docs.clamav.net/manual/Usage/Scanning.html).
El patrón `AULAFP_MARCADOR_DIDACTICO_01` es una regla docente, no una firma de
amenazas reales. No se incorpora al sistema ni a su base de firmas global.

## Verificar el software y su actualización

En **Codespaces Ubuntu**, identifica la versión y la procedencia configurada:

```console
dpkg-query -W clamav openssl
apt-cache policy clamav openssl
dpkg --verify clamav
```

Compara versión instalada y candidata. Si el índice es antiguo, no concluyas
que el sistema está actualizado. Para actualizarlo y preparar ClamAV **solo en
ese Codespace desechable**, puedes usar:

```console
sudo apt-get update
sudo apt-get install --no-install-recommends clamav
apt list --upgradable
```

APT valida los metadatos firmados del repositorio y los hashes de los paquetes
al descargar; no desactives esa validación ni uses `--allow-unauthenticated`.
`apt-cache policy` muestra procedencia configurada, **no verifica firmas por
sí mismo**. `dpkg --verify` contrasta los datos disponibles de archivos instalados:
su silencio no prueba que el equipo carezca de malware ni sustituye la confianza
en el repositorio. Registra la fecha del índice y los errores o pendientes.
No actualices ni analices el anfitrión siguiendo estos comandos.

## Limpieza

Los guiones no borran sus resultados: puedes inspeccionarlos y registrar en
`ud02/practica.md` lo que demuestran. Al terminar el curso, elimina únicamente
las carpetas de laboratorio que hayas creado y ya no necesites. No guardes ahí
datos reales, contraseñas ni claves que vayas a reutilizar.
