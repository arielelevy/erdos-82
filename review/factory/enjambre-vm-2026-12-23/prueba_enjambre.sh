#!/usr/bin/env bash
# Prueba local de enjambre.sh con tmux y claude simulados. No toca la VM ni llama a Claude.
set -euo pipefail
ORIGEN="$(cd "$(dirname "$0")" && pwd)"
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
mkdir -p "$T/bin" "$T/home" "$T/repo/review/factory"

# tmux simulado: sin sesión previa; new-window ejecuta el comando en el acto; el resto no hace nada.
printf '%s\n' '#!/usr/bin/env bash' \
  'case "$1" in' \
  '  has-session) exit 1 ;;' \
  '  new-window) bash -c "${@: -1}" ;;' \
  '  *) exit 0 ;;' \
  'esac' > "$T/bin/tmux"
# claude simulado: registra sus argumentos, lee el encargo y escribe el informe en la ruta que el encargo pide.
printf '%s\n' '#!/usr/bin/env bash' \
  'p="$(cat)"' \
  'if [ -f "$HOME/sin_login" ]; then echo "sin login" >&2; exit 1; fi' \
  'echo "$*" >> "$HOME/args.log"' \
  'f="$(printf "%s" "$p" | grep -o "review/enjambre/[0-9][0-9]_[A-Za-z0-9_]*\.md" | tail -n 1 || true)"' \
  'if [ -n "$f" ]; then mkdir -p "$(dirname "$f")"; printf "informe\nESTADO: PARCIAL simulado\n" > "$f"; fi' \
  'echo ok' > "$T/bin/claude"
chmod +x "$T/bin/tmux" "$T/bin/claude"

mkdir -p "$T/repo/review/factory/enjambre-vm-2026-12-23"; cp -r "$ORIGEN/." "$T/repo/review/factory/enjambre-vm-2026-12-23/"
echo "archivo existente" > "$T/repo/AGENTS.md"
git -C "$T/repo" init -q -b main
git -C "$T/repo" -c user.name=prueba -c user.email=prueba@example.invalid add -A
git -C "$T/repo" -c user.name=prueba -c user.email=prueba@example.invalid commit -q -m prueba
git -C "$T/repo" bundle create "$T/repo.bundle" main 2>/dev/null

export HOME="$T/home" PATH="$T/bin:$PATH"
S="$T/repo/review/factory/enjambre-vm-2026-12-23/enjambre.sh"
falla() { echo "FALLA: $1"; exit 1; }

bash "$S" arrancar "$T/repo.bundle" 99999 >/dev/null 2>&1 && falla "aceptó un plazo mayor que el máximo"
bash "$S" arrancar "$T/no-existe.bundle" 600 >/dev/null 2>&1 && falla "aceptó un bundle inexistente"
touch "$HOME/sin_login"; rc=0
bash "$S" arrancar "$T/repo.bundle" 600 >/dev/null 2>&1 || rc=$?
[ "$rc" = 3 ] || falla "sin login debería salir con 3 y salió con $rc"
[ ! -e "$HOME/enjambre82/frentes" ] || falla "sin login no debería crear ningún frente"
rm "$HOME/sin_login"
bash "$S" arrancar "$T/repo.bundle" 600 || falla "arrancar devolvió error"
bash "$S" arrancar "$T/repo.bundle" 600 >/dev/null 2>&1 && falla "arrancó dos veces sobre la misma carpeta"
bash "$S" estado
[ "$(bash "$S" estado | grep -c 'terminó rc=0 · informe de 2 líneas · ESTADO: PARCIAL simulado')" = 13 ] || falla "no hay trece frentes terminados con informe"
bash "$S" juntar
[ "$(tar -tzf "$HOME/enjambre82/resultados.tgz" | grep -c 'resultados/informes/[0-9][0-9]_.*\.md$')" = 13 ] || falla "el tgz no trae trece informes"
[ "$(grep -c -- '--allowedTools Read,Glob,Grep,Write,Edit,Bash$' "$HOME/args.log")" = 11 ] || falla "once frentes deberían ir con consola y sin web"
[ "$(grep -c -- '--allowedTools Read,Glob,Grep,Write,Edit,WebSearch,WebFetch$' "$HOME/args.log")" = 2 ] || falla "los frentes 10 y 12 deberían ir con web y sin consola"
[ "$(grep -c -- '--model claude-fable-5-2' "$HOME/args.log")" = 7 ] || falla "deberían ser siete frentes en Fable"
[ "$(grep -c -- '--model claude-opus-5-6' "$HOME/args.log")" = 6 ] || falla "deberían ser seis frentes en Opus"
grep -q '?? review/enjambre/' "$HOME/enjambre82/resultados/logs/01_tasa_tilt_window.status" || falla "el estado de git no muestra el informe nuevo"
# A mitad de la corrida: un frente sin terminar y sin informe no impide traer lo de los otros doce.
rm "$HOME/enjambre82/frentes/03_tasa_get_smalls/review/enjambre/03_tasa_get_smalls.md" "$HOME/enjambre82/logs/03_tasa_get_smalls.fin"
# Sin «grep -q» sobre la tubería: corta la lectura, estado muere por SIGPIPE y pipefail lo cuenta como falla.
[ "$(bash "$S" estado | grep -c '^03_tasa_get_smalls · corriendo · sin informe$')" = 1 ] || falla "estado no muestra al frente 03 corriendo y sin informe"
bash "$S" juntar >/dev/null
[ "$(tar -tzf "$HOME/enjambre82/resultados.tgz" | grep -c 'resultados/informes/[0-9][0-9]_.*\.md$')" = 12 ] || falla "a mitad de la corrida el tgz debería traer doce informes"
echo "PRUEBA OK"
