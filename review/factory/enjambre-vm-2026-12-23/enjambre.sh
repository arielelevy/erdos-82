#!/usr/bin/env bash
# Enjambre de trece Claude Code en erdos4 · Erdős #82 · objetivo 2f665948 · 23/12/2026
#
# Corre DENTRO de la VM, como azureuser. No copia, no lee y no escribe credenciales:
# el login de Claude lo hace Ariel a mano, y no hay credencial de GitHub en la VM.
# El repo llega como bundle de git (sólo archivos versionados) y los resultados vuelven por ssh.
#
#   bash enjambre.sh instalar                    tmux y Claude Code, sin login
#   bash enjambre.sh arrancar <bundle> [plazo]   trece sesiones en tmux; plazo en segundos (por defecto 10800)
#   bash enjambre.sh reanudar [plazo]            retoma, con su conversación, los frentes que no terminaron con rc=0
#   bash enjambre.sh estado                      una línea por frente
#   bash enjambre.sh juntar                      arma ~/enjambre82/resultados.tgz con lo que haya; sirve también
#                                                a mitad de la corrida, para ir trayendo los informes
#   bash enjambre.sh parar                       corta todas las sesiones
#
# Tope de gasto: la VM cuesta unos 4,84 USD/h y el tope diario es de 30 USD. Con el plazo por defecto
# (3 h) más instalación, login y recolección, la VM queda prendida a lo sumo 3 h 45 min: unos 18 USD.
# El plazo máximo que acepta este script es 12600 s (3 h 30 min). La VM NO se desasigna sola:
# eso se hace desde la PC al terminar.
set -euo pipefail

BASE="$HOME/enjambre82"
SESION="enjambre82"
PLAZO_DEF=10800
PLAZO_MAX=12600
DIR_ENC="review/factory/enjambre-vm-2026-12-23"
YO="$(readlink -f "$0")"

# encargo:modelo. Los gates van en un modelo distinto del que escribió las notas (claude-opus-5-6).
FRENTES=(
  "01_tasa_tilt_window:claude-fable-5-2"
  "02_tasa_choose_width:claude-fable-5-2"
  "03_tasa_get_smalls:claude-opus-5-6"
  "04_tasa_piso_del_metodo:claude-opus-5-6"
  "05_potencia_barrera_del_metodo:claude-fable-5-2"
  "06_potencia_estructura_bajo_F_chico:claude-fable-5-2"
  "07_potencia_regular_menos_vertice:claude-opus-5-6"
  "08_gate_ciego_H_K_43:claude-fable-5-2"
  "09_gate_ciego_N_v3:claude-fable-5-2"
  "10_antecedentes:claude-opus-5-6"
  "11_gate_ciego_enunciados_lean:claude-opus-5-6"
  "12_cotejo_de_citas:claude-fable-5-2"
  "13_techo_bajo_raiz_de_n:claude-opus-5-6"
)
# Segunda tanda (24/12): gates cruzados de lo que entregó la primera, cada uno en el modelo que no lo escribió.
# No la lanza 'arrancar': se agrega con 'sumar' a un enjambre que ya existe.
TANDA2=(
  "14_gate_lean_extraccion_simultanea:claude-fable-5-2"
  "15_gate_lean_choose_sparse:claude-opus-5-6"
  "16_umbral_con_los_dos_recortes:claude-fable-5-2"
  "17_gate_barrera_cuadratica:claude-opus-5-6"
  "18_gate_techo_bajo_raiz:claude-fable-5-2"
  "19_gate_tilt_window:claude-opus-5-6"
)
# Tanda 3 (24/12, objetivo 17442acd): los 249 umbrales en siete rangos, cada uno leído por los dos modelos (20–33);
# los cuatro gates que faltaban (34–37); ataques a los cuellos (38–40) e ideas hacia n^c (41–42).
TANDA3=(
  "20_umbrales_000_007_a:claude-fable-5-2"          "21_umbrales_000_007_b:claude-opus-5-6"
  "22_umbrales_008_009_a:claude-fable-5-2"          "23_umbrales_008_009_b:claude-opus-5-6"
  "24_umbrales_010_013_a:claude-fable-5-2"          "25_umbrales_010_013_b:claude-opus-5-6"
  "26_umbrales_014_017_032_033_a:claude-fable-5-2"  "27_umbrales_014_017_032_033_b:claude-opus-5-6"
  "28_umbrales_028_029_a:claude-fable-5-2"          "29_umbrales_028_029_b:claude-opus-5-6"
  "30_umbrales_030_031_a:claude-fable-5-2"          "31_umbrales_030_031_b:claude-opus-5-6"
  "32_umbrales_034_036_a:claude-fable-5-2"          "33_umbrales_034_036_b:claude-opus-5-6"
  "34_gate_piso_del_metodo:claude-fable-5-2"
  "35_gate_regimen_F_chico:claude-opus-5-6"
  "36_gate_regular_menos_vertice:claude-fable-5-2"
  "37_gate_resto_de_la_barrera:claude-opus-5-6"
  "38_lean_tres_recortes_juntos:claude-opus-5-6"
  "39_recorte_pattern_uniform:claude-fable-5-2"
  "40_recorte_prior_density:claude-opus-5-6"
  "41_potencia_dentro_de_la_arquitectura:claude-fable-5-2"
  "42_potencia_ruta_nueva:claude-opus-5-6"
)
# Tanda 4: refutadores de 41 y 42 (en el otro modelo) y conciliación de las catorce tablas. Va después de la 3.
TANDA4=(
  "43_refutador_de_41:claude-opus-5-6"
  "44_refutador_de_42:claude-fable-5-2"
  "45_conciliacion_de_umbrales:claude-fable-5-2"
)
TODOS=("${FRENTES[@]}" "${TANDA2[@]}" "${TANDA3[@]}" "${TANDA4[@]}")
# Tandas 5 en adelante: una lista «encargo:modelo» por línea en tandas/tandaN.lista, junto a este script.
DIR_TANDAS="$(dirname "$YO")/tandas"
for _l in "$DIR_TANDAS"/tanda*.lista; do
  [[ -f "$_l" ]] || continue
  mapfile -t _x < "$_l"; TODOS+=("${_x[@]}")
done

instalar() {
  command -v node >/dev/null || { echo "falta Node: correr antes la instalación de erdos4 de Lienzo"; exit 2; }
  command -v tmux >/dev/null || sudo apt-get install -y -q tmux
  if ! command -v claude >/dev/null; then
    npm install -g @anthropic-ai/claude-code || sudo npm install -g @anthropic-ai/claude-code
  fi
  claude --version
  tmux -V
  echo "instalado; falta el login de Claude, que hace Ariel a mano"
}

arrancar() {
  local bundle="${1:?falta el bundle del repo}" plazo="${2:-$PLAZO_DEF}" c par id modelo dir enc
  [[ "$plazo" =~ ^[0-9]+$ ]] || { echo "el plazo tiene que ser un entero de segundos"; exit 2; }
  (( plazo >= 600 && plazo <= PLAZO_MAX )) || { echo "plazo fuera de rango: de 600 a $PLAZO_MAX s"; exit 2; }
  for c in git tmux claude timeout; do
    command -v "$c" >/dev/null || { echo "falta $c: correr 'instalar'"; exit 2; }
  done
  [[ -f "$bundle" ]] || { echo "no existe el bundle $bundle"; exit 2; }
  bundle="$(readlink -f "$bundle")"
  if tmux has-session -t "$SESION" 2>/dev/null; then echo "ya hay un enjambre corriendo: 'parar' antes"; exit 2; fi
  [[ ! -e "$BASE/frentes" ]] || { echo "ya existe $BASE/frentes: moverlo antes de arrancar de nuevo"; exit 2; }
  mkdir -p "$BASE/logs"
  _login
  mkdir -p "$BASE/frentes"
  for par in "${FRENTES[@]}"; do
    id="${par%%:*}"; dir="$BASE/frentes/$id"
    # El bundle se arma con «git bundle create <archivo> main»: trae la rama pero no HEAD, por eso va -b main.
    git clone -q -b main "$bundle" "$dir"
    enc="$dir/$DIR_ENC/encargos/$id.md"
    [[ -f "$enc" ]] || { echo "falta el encargo $enc"; exit 2; }
    { cat "$dir/$DIR_ENC/comun.md"; echo; cat "$enc"; } > "$BASE/logs/$id.prompt"
  done
  date -u +%s > "$BASE/inicio"; echo "$plazo" > "$BASE/plazo"
  # La ventana de control corta todo cinco minutos después del plazo, aunque un frente no obedezca a timeout.
  tmux new-session -d -s "$SESION" -n control "sleep $((plazo + 300)); tmux kill-session -t $SESION"
  for par in "${FRENTES[@]}"; do
    id="${par%%:*}"; modelo="${par##*:}"
    tmux new-window -d -t "$SESION" -n "${id%%_*}" "bash '$YO' _frente '$id' '$modelo' '$plazo'"
  done
  echo "lanzados ${#FRENTES[@]} frentes, plazo $plazo s; seguir con 'estado'"
}

# Sin login no se lanza nada: una consulta mínima tiene que responder.
_login() {
  if ! printf 'Respondé sólo: ok\n' | timeout 120 claude -p --model claude-haiku-5-5 >/dev/null 2>"$BASE/logs/login.err"; then
    echo "Claude no responde: falta el login o falló la consulta de prueba (detalle en $BASE/logs/login.err)"; exit 3
  fi
}

# Agrega la segunda tanda: clona del bundle nuevo (que ya trae los informes de la primera) y lanza sólo los
# frentes de la tanda pedida (por defecto 2) que todavía no tienen carpeta. Si el enjambre sigue corriendo, suma ventanas a esa sesión.
sumar() {
  local bundle="${1:?falta el bundle del repo}" plazo="${2:-$PLAZO_DEF}" tanda="${3:-2}" par id dir enc x
  local -a pend=()
  [[ "$plazo" =~ ^[0-9]+$ ]] || { echo "el plazo tiene que ser un entero de segundos"; exit 2; }
  (( plazo >= 600 && plazo <= PLAZO_MAX )) || { echo "plazo fuera de rango: de 600 a $PLAZO_MAX s"; exit 2; }
  [[ "$tanda" =~ ^[0-9]+$ ]] || { echo "la tanda tiene que ser un número"; exit 2; }
  local -a lista=()
  if (( tanda >= 2 && tanda <= 4 )); then local -n _t="TANDA$tanda"; lista=("${_t[@]}")
  elif [[ -f "$DIR_TANDAS/tanda$tanda.lista" ]]; then mapfile -t lista < "$DIR_TANDAS/tanda$tanda.lista"
  else echo "no existe la tanda $tanda"; exit 2; fi
  [[ -f "$bundle" ]] || { echo "no existe el bundle $bundle"; exit 2; }
  bundle="$(readlink -f "$bundle")"
  [[ -d "$BASE/frentes" ]] || { echo "no hay enjambre al que sumar: primero 'arrancar'"; exit 2; }
  for par in "${lista[@]}"; do
    id="${par%%:*}"
    [[ -e "$BASE/frentes/$id" ]] || pend+=("$par")
  done
  (( ${#pend[@]} > 0 )) || { echo "la tanda $tanda ya está lanzada"; return 0; }
  _login
  for par in "${pend[@]}"; do
    id="${par%%:*}"; dir="$BASE/frentes/$id"
    git clone -q -b main "$bundle" "$dir"
    enc="$dir/$DIR_ENC/encargos/$id.md"
    [[ -f "$enc" ]] || { echo "falta el encargo $enc"; exit 2; }
    { cat "$dir/$DIR_ENC/comun.md"; echo; cat "$enc"; } > "$BASE/logs/$id.prompt"
    # Siembra: los informes que otros frentes ya entregaron quedan a la vista del nuevo, sin pisar nada.
    mkdir -p "$dir/review/enjambre"
    for x in "$BASE"/frentes/*/review/enjambre; do
      [[ "$x" == "$dir/review/enjambre" ]] || cp -rn "$x/." "$dir/review/enjambre/" 2>/dev/null || true
    done
  done
  if ! tmux has-session -t "$SESION" 2>/dev/null; then
    date -u +%s > "$BASE/inicio"; echo "$plazo" > "$BASE/plazo"
    tmux new-session -d -s "$SESION" -n control "sleep $((plazo + 300)); tmux kill-session -t $SESION"
  fi
  for par in "${pend[@]}"; do
    id="${par%%:*}"
    tmux new-window -d -t "$SESION" -n "${id%%_*}" "bash '$YO' _frente '$id' '${par##*:}' '$plazo'"
  done
  echo "sumados ${#pend[@]} frentes de la tanda $tanda, plazo $plazo s; seguir con 'estado'"
}

# Retoma, en su misma carpeta y con su misma conversación, los frentes que no terminaron con rc=0
# (por ejemplo, cortados por el límite de uso). Los registros de la corrida anterior quedan con sufijo .1.
reanudar() {
  local plazo="${1:-$PLAZO_DEF}" max="${2:-0}" par id x viva=0
  local -a pend=()
  [[ "$plazo" =~ ^[0-9]+$ ]] || { echo "el plazo tiene que ser un entero de segundos"; exit 2; }
  (( plazo >= 600 && plazo <= PLAZO_MAX )) || { echo "plazo fuera de rango: de 600 a $PLAZO_MAX s"; exit 2; }
  [[ "$max" =~ ^[0-9]+$ ]] || { echo "el máximo de frentes tiene que ser un entero"; exit 2; }
  [[ -d "$BASE/frentes" ]] || { echo "no hay frentes que reanudar: primero 'arrancar'"; exit 2; }
  # Con un máximo se entra por bloques: la sesión puede estar viva y los frentes que corren (.vivo) se saltean.
  if tmux has-session -t "$SESION" 2>/dev/null; then
    (( max > 0 )) || { echo "ya hay un enjambre corriendo: 'parar' antes, o reanudar por bloques con un máximo"; exit 2; }
    viva=1
  else rm -f "$BASE"/logs/*.vivo; fi
  for par in "${TODOS[@]}"; do
    id="${par%%:*}"
    [[ -d "$BASE/frentes/$id" ]] || continue
    if [[ -f "$BASE/logs/$id.fin" && "$(cut -d' ' -f1 "$BASE/logs/$id.fin")" == 0 ]]; then continue; fi
    [[ -f "$BASE/logs/$id.vivo" ]] && continue
    # SOLO="99 100 167" limita la reanudación a esos números de encargo, para entrar por prioridad.
    [[ -z "${SOLO:-}" || " $SOLO " == *" ${id%%_*} "* ]] || continue
    pend+=("$par")
  done
  if (( max > 0 )); then pend=("${pend[@]:0:max}"); fi
  (( ${#pend[@]} > 0 )) || { echo "no hay frentes cortados: todos terminaron con rc=0"; return 0; }
  _login
  printf '%s\n' \
    'La sesión anterior se cortó antes de terminar, por el límite de uso de la cuenta. Seguí el mismo encargo desde' \
    'donde quedaste, sin rehacer lo que ya está hecho. Rigen las mismas reglas comunes y la misma ruta de entrega.' \
    'Primero guardá en tu informe lo que ya tengas, con su ESTADO, y después seguí: puede volver a cortarse.' \
    "Tenés $(( plazo / 60 )) minutos." > "$BASE/logs/reanudar.prompt"
  if (( ! viva )); then
    date -u +%s > "$BASE/inicio"; echo "$plazo" > "$BASE/plazo"
    tmux new-session -d -s "$SESION" -n control "sleep $((plazo + 300)); tmux kill-session -t $SESION"
  fi
  for par in "${pend[@]}"; do
    id="${par%%:*}"
    : > "$BASE/logs/$id.vivo"
    for x in salida err fin; do
      if [[ -f "$BASE/logs/$id.$x" ]]; then mv "$BASE/logs/$id.$x" "$BASE/logs/$id.$x.1"; fi
    done
    tmux new-window -d -t "$SESION" -n "${id%%_*}" "bash '$YO' _frente '$id' '${par##*:}' '$plazo' continuar"
  done
  echo "reanudados ${#pend[@]} frentes, plazo $plazo s; seguir con 'estado'"
}

_frente() {
  local id="$1" modelo="$2" plazo="$3" rc=0 herramientas="Read,Glob,Grep,Write,Edit,Bash"
  local entrada="$BASE/logs/$id.prompt"
  local -a extra=()
  # Los frentes 10, 12, 36 y los que terminan en _web leen páginas de terceros: van con web y sin consola, para que un texto ajeno no pueda
  # hacerles ejecutar comandos en una máquina donde está el login de Claude.
  [[ "$id" == 10_* || "$id" == 12_* || "$id" == 36_* || "$id" == *_web ]] && herramientas="Read,Glob,Grep,Write,Edit,WebSearch,WebFetch"
  cd "$BASE/frentes/$id"
  # Se retoma la conversación sólo si quedó guardada; si el corte fue antes del primer turno, va de cero con su encargo.
  if [[ "${4:-}" == continuar ]] && compgen -G "$HOME/.claude/projects/$(pwd | sed 's/[^A-Za-z0-9]/-/g')/*.jsonl" > /dev/null; then
    extra=(--continue); entrada="$BASE/logs/reanudar.prompt"
  fi
  timeout --signal=TERM --kill-after=60 "$plazo" \
    claude -p "${extra[@]}" --model "$modelo" --permission-mode acceptEdits --allowedTools "$herramientas" \
    < "$entrada" > "$BASE/logs/$id.salida" 2> "$BASE/logs/$id.err" || rc=$?
  echo "$rc $(date -u +%FT%TZ)" > "$BASE/logs/$id.fin"
  rm -f "$BASE/logs/$id.vivo"
}

estado() {
  local ini plazo ahora par id e f r
  [[ -f "$BASE/inicio" ]] || { echo "no hay enjambre lanzado"; exit 2; }
  ini="$(cat "$BASE/inicio")"; plazo="$(cat "$BASE/plazo")"; ahora="$(date -u +%s)"
  echo "transcurrido: $(( (ahora - ini) / 60 )) min de $(( plazo / 60 ))"
  for par in "${TODOS[@]}"; do
    id="${par%%:*}"
    [[ -d "$BASE/frentes/$id" ]] || continue
    if [[ -f "$BASE/logs/$id.fin" ]]; then e="terminó rc=$(cut -d' ' -f1 "$BASE/logs/$id.fin")"; else e="corriendo"; fi
    f="$BASE/frentes/$id/review/enjambre/$id.md"
    if [[ -f "$f" ]]; then r="informe de $(wc -l < "$f") líneas · $(tail -n 1 "$f" | cut -c1-120)"; else r="sin informe"; fi
    echo "$id · $e · $r"
  done
}

juntar() {
  local par id d
  rm -rf "$BASE/resultados"; mkdir -p "$BASE/resultados/informes" "$BASE/resultados/logs"
  for par in "${TODOS[@]}"; do
    id="${par%%:*}"; d="$BASE/frentes/$id"
    [[ -d "$d" ]] || continue
    # Sólo la carpeta de entrega; el estado de git deja a la vista si un frente tocó algo más.
    # Cada clon trae sembradas copias de informes ajenos, a veces el borrador de un frente que después siguió:
    # de cada archivo queda la versión modificada más tarde (-u compara fechas y -p las conserva).
    if [[ -d "$d/review/enjambre" ]]; then cp -rup "$d/review/enjambre/." "$BASE/resultados/informes/"; fi
    if ! git -C "$d" status --porcelain > "$BASE/resultados/logs/$id.status"; then
      echo "ERROR: git status falló en $id; el estado del clon no se pudo leer" > "$BASE/resultados/logs/$id.status"
    fi
    for x in salida err fin; do
      if [[ -f "$BASE/logs/$id.$x" ]]; then cp "$BASE/logs/$id.$x" "$BASE/resultados/logs/"; fi
    done
  done
  # El informe propio de cada frente y su carpeta _gate<número> mandan sobre toda copia sembrada en otro clon:
  # una copia sembrada desde un juntado viejo puede tener fecha posterior a la del original.
  for par in "${TODOS[@]}"; do
    id="${par%%:*}"; d="$BASE/frentes/$id/review/enjambre"
    if [[ -f "$d/$id.md" ]]; then cp -p "$d/$id.md" "$BASE/resultados/informes/"; fi
    if [[ -d "$d/_gate${id%%_*}" ]]; then cp -rp "$d/_gate${id%%_*}/." "$BASE/resultados/informes/_gate${id%%_*}/"; fi
  done
  tar -C "$BASE" -czf "$BASE/resultados.tgz" resultados
  echo "listo: $BASE/resultados.tgz ($(find "$BASE/resultados/informes" -type f | wc -l) informes)"
}

parar() {
  if tmux has-session -t "$SESION" 2>/dev/null; then tmux kill-session -t "$SESION"; echo "enjambre cortado"; else echo "no hay enjambre corriendo"; fi
}

case "${1:-}" in
  instalar) instalar ;;
  arrancar) shift; arrancar "$@" ;;
  reanudar) shift; reanudar "$@" ;;
  sumar)    shift; sumar "$@" ;;
  _frente)  shift; _frente "$@" ;;
  estado)   estado ;;
  juntar)   juntar ;;
  parar)    parar ;;
  *) echo "uso: bash enjambre.sh instalar | arrancar <bundle> [plazo] | reanudar [plazo] [máximo] | sumar <bundle> [plazo] [tanda] | estado | juntar | parar"; exit 2 ;;
esac
