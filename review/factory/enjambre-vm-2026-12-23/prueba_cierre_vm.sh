#!/usr/bin/env bash
# Prueba de cierre_vm.sh con az, ssh y scp simulados: comprueba que desasigna siempre. No toca Azure ni la VM.
set -uo pipefail
SCRIPT="$(cd "$(dirname "$0")" && pwd)/cierre_vm.sh"
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
mkdir -p "$T/bin"
# az simulado: anota cada llamada; el estado sale de un archivo y «deallocate» lo cambia.
printf '%s\n' '#!/usr/bin/env bash' 'echo "$*" >> "$REG"' \
  'case "$*" in' \
  '  *deallocate*) [ -f "$T/dealloc_falla" ] && exit 1; echo "VM deallocated" > "$T/estado"; exit 0 ;;' \
  '  *get-instance-view*) cat "$T/estado" ;;' \
  'esac' > "$T/bin/az"
printf '%s\n' '#!/usr/bin/env bash' 'echo "ssh $*" >> "$REG"' '[ -f "$T/ssh_falla" ] && exit 255' 'exit 0' > "$T/bin/ssh"
printf '%s\n' '#!/usr/bin/env bash' 'echo "scp $*" >> "$REG"' 'exit 1' > "$T/bin/scp"
chmod +x "$T/bin/"*
export T REG="$T/llamadas.log" PATH="$T/bin:$PATH"
falla() { echo "FALLA: $1"; exit 1; }
caso() { : > "$REG"; echo "$1" > "$T/estado"; bash "$SCRIPT" > "$T/salida.log" 2>&1; echo $?; }

rc=$(caso "VM running"); touch "$T/x"
[ "$(grep -c 'vm deallocate' "$REG")" = 1 ] || falla "con todo andando mal a medias no desasignó"
[ "$(cat "$T/estado")" = "VM deallocated" ] || falla "no quedó desasignada"
[ "$rc" != 0 ] || falla "scp falla y el script dijo 0"

touch "$T/ssh_falla"; rc=$(caso "VM running"); rm "$T/ssh_falla"
[ "$rc" = 4 ] || falla "con ssh caído debería salir con 4 y salió con $rc"
[ "$(grep -c 'vm deallocate' "$REG")" = 1 ] || falla "con ssh caído no desasignó"

rc=$(caso "VM deallocated")
[ "$rc" = 3 ] || falla "con la VM apagada debería salir con 3 y salió con $rc"
[ "$(grep -c '^ssh' "$REG")" = 0 ] || falla "con la VM apagada no debería intentar ssh"

touch "$T/dealloc_falla"; rc=$(caso "VM running"); rm "$T/dealloc_falla"
[ "$rc" = 9 ] || falla "si no logra desasignar debería salir con 9 y salió con $rc"
grep -q "NO quedó desasignada" "$T/salida.log" || falla "no avisó que la VM quedó prendida"
echo "PRUEBA OK"
