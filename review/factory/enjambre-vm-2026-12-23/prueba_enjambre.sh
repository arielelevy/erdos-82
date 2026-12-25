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
# Reanudar: sólo los frentes sin fin (03) o con rc distinto de 0 (05), con --continue y guardando lo anterior.
echo "1 2026-12-24T03:20:00Z" > "$HOME/enjambre82/logs/05_potencia_barrera_del_metodo.fin"
bash "$S" reanudar 99999 >/dev/null 2>&1 && falla "reanudar aceptó un plazo mayor que el máximo"
# El 05 dejó conversación guardada y sigue con --continue; el 03 no dejó ninguna y arranca de cero con su encargo.
mkdir -p "$HOME/.claude/projects/$(cd "$HOME/enjambre82/frentes/05_potencia_barrera_del_metodo" && pwd | sed 's/[^A-Za-z0-9]/-/g')"
: > "$HOME/.claude/projects/$(cd "$HOME/enjambre82/frentes/05_potencia_barrera_del_metodo" && pwd | sed 's/[^A-Za-z0-9]/-/g')/s.jsonl"
antes="$(wc -l < "$HOME/args.log")"
bash "$S" reanudar 600 || falla "reanudar devolvió error"
[ "$(grep -c -- '-p --continue --model' "$HOME/args.log")" = 1 ] || falla "sólo el frente con conversación guardada debería llevar --continue"
[ "$(tail -n +$((antes + 1)) "$HOME/args.log" | grep -c -- '--model claude-opus-5-6 .*Edit,Bash$')" = 1 ] || falla "el frente 03 debería reanudarse en Opus y con consola"
[ "$(tail -n +$((antes + 1)) "$HOME/args.log" | grep -c -- '--model')" = 3 ] || falla "reanudar debería hacer la consulta de login y lanzar exactamente dos frentes"
[ -f "$HOME/enjambre82/logs/05_potencia_barrera_del_metodo.fin.1" ] || falla "reanudar no guardó el registro anterior del frente 05"
[ "$(bash "$S" estado | grep -c 'terminó rc=0')" = 13 ] || falla "tras reanudar deberían quedar los trece con rc=0"
[ "$(bash "$S" reanudar 600 | grep -c 'no hay frentes cortados')" = 1 ] || falla "con todo terminado no debería reanudar nada"
[ "$(grep -c -- '--continue' "$HOME/args.log")" = 1 ] || falla "la segunda llamada a reanudar lanzó frentes"
# Sumar: la segunda tanda agrega seis frentes al enjambre existente, tres por modelo, sin tocar los trece.
antes="$(wc -l < "$HOME/args.log")"
bash "$S" sumar "$T/no-existe.bundle" 600 >/dev/null 2>&1 && falla "sumar aceptó un bundle inexistente"
bash "$S" sumar "$T/repo.bundle" 600 || falla "sumar devolvió error"
[ "$(( $(wc -l < "$HOME/args.log") - antes ))" = 7 ] || falla "sumar debería hacer la consulta de login y lanzar seis frentes"
[ "$(tail -n 6 "$HOME/args.log" | grep -c -- '--model claude-fable-5-2 .*Edit,Bash$')" = 3 ] || falla "la segunda tanda debería llevar tres frentes en Fable con consola"
[ "$(bash "$S" estado | grep -c 'terminó rc=0')" = 19 ] || falla "tras sumar deberían verse diecinueve frentes terminados"
[ "$(bash "$S" estado | grep -c '^1[4-9]_.* · informe de 2 líneas')" = 6 ] || falla "los seis frentes nuevos deberían tener informe"
[ "$(bash "$S" sumar "$T/repo.bundle" 600 | grep -c 'ya está lanzada')" = 1 ] || falla "sumar dos veces no debería relanzar"
# Tanda 3: veintitrés frentes más, elegidos por el tercer argumento; el 36 va con web y sin consola.
antes="$(wc -l < "$HOME/args.log")"
bash "$S" sumar "$T/repo.bundle" 600 99 >/dev/null 2>&1 && falla "sumar aceptó una tanda que no existe"
bash "$S" sumar "$T/repo.bundle" 600 3 || falla "sumar la tanda 3 devolvió error"
[ "$(( $(wc -l < "$HOME/args.log") - antes ))" = 24 ] || falla "la tanda 3 debería hacer la consulta de login y lanzar veintitrés frentes"
[ "$(tail -n 23 "$HOME/args.log" | grep -c -- 'WebSearch,WebFetch$')" = 1 ] || falla "sólo el frente 36 debería ir con web y sin consola"
[ "$(tail -n 23 "$HOME/args.log" | grep -c -- '--model claude-opus-5-6 ')" = 12 ] || falla "la tanda 3 debería llevar doce frentes en Opus"
[ "$(bash "$S" estado | grep -c 'terminó rc=0')" = 42 ] || falla "tras la tanda 3 deberían verse cuarenta y dos frentes terminados"
[ ! -e "$HOME/enjambre82/frentes/45_conciliacion_de_umbrales" ] || falla "la tanda 4 no debería lanzarse con la 3"
bash "$S" juntar >/dev/null
[ "$(tar -tzf "$HOME/enjambre82/resultados.tgz" | grep -c 'resultados/informes/[0-9][0-9]_.*\.md$')" = 42 ] || falla "el tgz debería traer cuarenta y dos informes (el 03 rehízo el suyo al arrancar de cero)"
# Juntar: el informe propio de un frente manda sobre un borrador suyo sembrado en otro clon, aunque el borrador
# tenga fecha posterior (pasó el 24/12: llegaban 10 líneas de un informe de 190).
F="$HOME/enjambre82/frentes"
printf '%s\n' 'informe final del frente 01' 'ESTADO: PROBADO real' > "$F/01_tasa_tilt_window/review/enjambre/01_tasa_tilt_window.md"
touch -d '2026-12-24 12:00' "$F/01_tasa_tilt_window/review/enjambre/01_tasa_tilt_window.md"
echo 'borrador viejo del 01' > "$F/20_umbrales_000_007_a/review/enjambre/01_tasa_tilt_window.md"
bash "$S" juntar >/dev/null
grep -q 'ESTADO: PROBADO real' "$HOME/enjambre82/resultados/informes/01_tasa_tilt_window.md" || falla "juntar trajo el borrador sembrado en otro clon en vez del informe propio"
echo "PRUEBA OK"
