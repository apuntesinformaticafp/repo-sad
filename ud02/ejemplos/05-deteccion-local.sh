#!/usr/bin/env bash
# ClamAV con una firma didáctica local y archivos inertes. Sin malware ni red.

set -euo pipefail
umask 077

for command in clamscan od tr sha256sum cmp; do
    if ! command -v "$command" >/dev/null 2>&1; then
        printf 'Falta el comando requerido: %s. Revisa el entorno de SAD.\n' "$command" >&2
        exit 1
    fi
done

script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(git -C "$script_dir" rev-parse --show-toplevel)"
lab_root="$repo_root/ud02/lab"
mkdir -p -- "$lab_root"
lab_dir="$(mktemp -d "$lab_root/deteccion-local.XXXXXX")"
mkdir -- "$lab_dir/entrada" "$lab_dir/cuarentena"

printf 'Documento ficticio normal.\n' > "$lab_dir/entrada/normal.txt"
printf '\000AULAFP_MARCADOR_DIDACTICO_01\000' > "$lab_dir/entrada/marcador.bin"
printf '\000AULAFP_MARCADOR_DIDACTICO_02\000' > "$lab_dir/entrada/variante.bin"
cp -- "$lab_dir/entrada/marcador.bin" "$lab_dir/referencia.bin"

# Regla NDB: nombre, tipo genérico, posición libre, patrón hexadecimal.
# Solo marca el texto 01; 02 permite estudiar los límites de la regla.
patron="$(printf 'AULAFP_MARCADOR_DIDACTICO_01' | od -An -tx1 | tr -d ' \n')"
printf 'AulaFP.MarcadorDidactico:0:*:%s\n' "$patron" > "$lab_dir/reglas.ndb"

analizar() {
    local nombre="$1" esperado="$2" codigo
    shift 2
    if clamscan --no-summary --database="$lab_dir/reglas.ndb" "$@" \
        > "$lab_dir/$nombre.log" 2>&1; then
        codigo=0
    else
        codigo=$?
    fi
    cat -- "$lab_dir/$nombre.log"
    printf '%s: código esperado=%s, obtenido=%s\n' "$nombre" "$esperado" "$codigo"
    if [ "$codigo" -ne "$esperado" ]; then
        printf 'ERROR: resultado inesperado; no se interpreta como análisis limpio.\n' >&2
        exit 1
    fi
}

clamscan --version
analizar normal 0 "$lab_dir/entrada/normal.txt"
analizar deteccion 1 "$lab_dir/entrada/marcador.bin"
analizar variante 0 "$lab_dir/entrada/variante.bin"
sha256sum "$lab_dir/entrada/marcador.bin" > "$lab_dir/hash-previo.txt"
analizar aislamiento 1 --move="$lab_dir/cuarentena" "$lab_dir/entrada/marcador.bin"

if [ -e "$lab_dir/entrada/marcador.bin" ]; then
    printf 'ERROR: el archivo marcado sigue en entrada.\n' >&2
    exit 1
fi
cmp -- "$lab_dir/referencia.bin" "$lab_dir/cuarentena/marcador.bin"
analizar comprobacion 0 "$lab_dir/entrada/normal.txt" "$lab_dir/entrada/variante.bin"
sha256sum "$lab_dir/cuarentena/marcador.bin" > "$lab_dir/hash-cuarentena.txt"

printf '%s\n' \
    'OK: marcador retirado de entrada y conservado sin cambios en cuarentena.' \
    'La variante no coincide con nuestra regla: no prueba ausencia de malware.' \
    'FOUND significa coincidencia con la regla didáctica, no infección real.' \
    'No se ha desinfectado un equipo: se ha comprobado detección y aislamiento.' \
    'Códigos ClamAV: 0 sin detecciones, 1 detección, 2 error; no confundirlos.'
printf 'Regla, registros y archivos inertes guardados en: %s\n' "$lab_dir"
