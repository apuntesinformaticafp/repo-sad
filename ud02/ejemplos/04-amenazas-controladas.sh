#!/usr/bin/env bash
# Dos simulaciones inocuas: cambios y copia local. No ejecuta muestras ni usa red.

set -euo pipefail
umask 077

script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(git -C "$script_dir" rev-parse --show-toplevel)"
lab_root="$repo_root/ud02/lab"
mkdir -p -- "$lab_root"
lab_dir="$(mktemp -d "$lab_root/amenazas-controladas.XXXXXX")"

mkdir -- "$lab_dir/original" "$lab_dir/alteracion" "$lab_dir/copia-local"
printf 'Contrato ficticio AulaFP: importe 100 unidades.\n' > "$lab_dir/original/contrato.txt"
cp -- "$lab_dir/original/contrato.txt" "$lab_dir/alteracion/contrato.txt"
cp -- "$lab_dir/original/contrato.txt" "$lab_dir/copia-local/contrato.txt"

# Representa una alteración del contenido sobre una copia, no ransomware real.
printf 'SIMULACION: contenido de la copia alterado.\n' >> "$lab_dir/alteracion/contrato.txt"
if cmp -s "$lab_dir/original/contrato.txt" "$lab_dir/alteracion/contrato.txt"; then
    printf 'ERROR: no se observó la alteración prevista.\n' >&2
    exit 1
fi

# Representa la copia de información a otro destino local, sin transmitirla.
cmp -- "$lab_dir/original/contrato.txt" "$lab_dir/copia-local/contrato.txt"

{
    printf 'Escenario 1: copia alterada; original conservado; cmp devuelve 1.\n'
    printf 'Escenario 2: copia local idéntica; cmp devuelve 0; no se utiliza red.\n'
    sha256sum "$lab_dir/original/contrato.txt" \
        "$lab_dir/alteracion/contrato.txt" "$lab_dir/copia-local/contrato.txt"
    printf 'Límite: observamos efectos simulados, no malware ni una exfiltración real.\n'
} | tee "$lab_dir/observaciones.txt"

printf 'Resultados de laboratorio guardados en: %s\n' "$lab_dir"
