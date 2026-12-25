#!/usr/bin/env bash
# Enjambre aparte para el paper de MAPO dentro de erdos4. No comparte carpeta ni sesión de tmux con el de Erdős.
# Cada encargo corre dos sesiones de Claude Code en la misma carpeta, una detrás de la otra y en modelos
# distintos: el autor y, si el autor terminó bien, el refutador (sección «Refutación» del encargo).
# La carpeta de cada frente sale de un tar de archivos versionados, sin historia de git.
#
#   bash enjambre_mapo.sh lanzar <repo.tgz> <plazo_s> <id> [<id> ...]   ids como 01-afirmaciones
#   bash enjambre_mapo.sh reanudar <plazo_s> [máximo]                   retoma los que no cerraron con rc=0
#   bash enjambre_mapo.sh estado | juntar | parar
set -euo pipefail

BASE="$HOME/mapo82"
SESION="mapo82"
DIR_ENC="review/paper-enjambre"
YO="$(readlink -f "$0")"
FABLE="claude-fable-5-2"
OPUS="claude-opus-5-6"

_sesion() {
  tmux has-session -t "$SESION" 2>/dev/null || tmux new-session -d -s "$SESION" -n control "sleep 14400; tmux kill-session -t $SESION"
}

_ventana() {  # id plazo
  local id="$1" plazo="$2" n="${1%%-*}" autor refut
  if (( 10#$n % 2 )); then autor="$FABLE"; refut="$OPUS"; else autor="$OPUS"; refut="$FABLE"; fi
  : > "$BASE/logs/$id.vivo"
  tmux new-window -d -t "$SESION" -n "m$n" "bash '$YO' _frente '$id' '$autor' '$refut' '$plazo'"
}

lanzar() {
  local tgz="${1:?falta el tar del repo}" plazo="${2:?falta el plazo}" id dir k=0; shift 2
  [[ -f "$tgz" ]] || { echo "no existe $tgz"; exit 2; }
  [[ "$plazo" =~ ^[0-9]+$ ]] && (( plazo >= 300 && plazo <= 7200 )) || { echo "plazo de 300 a 7200 s"; exit 2; }
  mkdir -p "$BASE/frentes" "$BASE/logs"
  _sesion
  for id in "$@"; do
    dir="$BASE/frentes/$id"
    [[ -e "$dir" ]] && { echo "$id ya existe: se saltea"; continue; }
    mkdir -p "$dir"; tar -xzf "$tgz" -C "$dir"
    [[ -f "$dir/$DIR_ENC/encargos/$id.md" ]] || { echo "falta el encargo de $id"; rm -rf "$dir"; continue; }
    touch "$BASE/logs/$id.marca"
    _ventana "$id" "$plazo"; k=$((k + 1))
  done
  echo "lanzados $k frentes de MAPO, plazo $plazo s"
}

reanudar() {
  local plazo="${1:?falta el plazo}" max="${2:-0}" d id k=0
  tmux has-session -t "$SESION" 2>/dev/null || rm -f "$BASE"/logs/*.vivo
  _sesion
  for d in "$BASE"/frentes/*/; do
    id="$(basename "$d")"
    [[ -f "$BASE/logs/$id.vivo" ]] && continue
    [[ -f "$BASE/logs/$id.fin" && "$(cut -d' ' -f1 "$BASE/logs/$id.fin")" == 0 ]] && continue
    _ventana "$id" "$plazo"; k=$((k + 1))
    (( max > 0 && k >= max )) && break
  done
  echo "reanudados $k frentes de MAPO, plazo $plazo s"
}

_correr() {  # id fase modelo plazo texto_de_rol
  local id="$1" fase="$2" modelo="$3" plazo="$4" rol="$5" rc=0 herr="Read,Glob,Grep,Write,Edit,Bash" p="$BASE/logs/$1.$2"
  local -a extra=()
  # Los encargos que tienen que abrir fuentes en la web van con web y sin consola: un texto ajeno no puede
  # hacerles ejecutar comandos en una máquina donde está el login de Claude.
  if grep -qiE 'arxiv|la web|URL' "$DIR_ENC/encargos/$id.md"; then herr="Read,Glob,Grep,Write,Edit,WebSearch,WebFetch"; fi
  # --continue sigue la conversación más reciente de esta carpeta: sólo si esta fase llegó a guardar una.
  if [[ -f "$p.iniciado" ]] && compgen -G "$HOME/.claude/projects/$(pwd | sed 's|[^A-Za-z0-9]|-|g')/*.jsonl" > /dev/null; then
    extra=(--continue)
    printf '%s\n' 'La sesión anterior se cortó por el límite de uso. Seguí el mismo encargo desde donde quedaste, sin' \
      'rehacer lo hecho. Primero guardá tu salida con lo que tengas y volvé a guardarla cada pocos minutos.' \
      "Tenés $(( plazo / 60 )) minutos." "$rol" > "$p.prompt"
  else
    {
      printf '%s\n' 'Trabajás solo, sin subagentes, en una copia del repositorio que trae sólo archivos versionados, sin' \
        'historia de git y sin los archivos de la prueba ciega. Respondé en español. No uses git. No escribas fuera' \
        'de esta carpeta, no instales nada, no leas ~/.claude ni ninguna credencial, no llames a modelos ni a' \
        'servicios pagos y no nombres el proyecto ni a personas privadas en un servicio externo.' \
        'Creá tu archivo de salida apenas tengas un esqueleto y volvé a guardarlo cada pocos minutos: la sesión' \
        "puede cortarse por el límite de uso y se retoma después. Tenés $(( plazo / 60 )) minutos." '' "$rol" ''
      cat "$DIR_ENC/README.md"; echo; echo '---'; echo; cat "$DIR_ENC/encargos/$id.md"
    } > "$p.prompt"
    : > "$p.iniciado"
  fi
  timeout --signal=TERM --kill-after=60 "$plazo" \
    claude -p "${extra[@]}" --model "$modelo" --permission-mode acceptEdits --allowedTools "$herr" \
    < "$p.prompt" > "$p.salida" 2> "$p.err" || rc=$?
  echo "$rc $(date -u +%FT%TZ)" > "$p.fin"
  return "$rc"
}

_frente() {
  local id="$1" autor="$2" refut="$3" plazo="$4" rc=0
  cd "$BASE/frentes/$id"
  if ! [[ -f "$BASE/logs/$id.autor.fin" && "$(cut -d' ' -f1 "$BASE/logs/$id.autor.fin")" == 0 ]]; then
    _correr "$id" autor "$autor" "$plazo" \
      'Tu rol: AUTOR. Hacé el encargo hasta «Terminado cuando». La sección «Refutación» no es tuya: la hace otro agente después.' || rc=$?
  fi
  if (( rc == 0 )); then
    _correr "$id" refuta "$refut" "$plazo" \
      'Tu rol: REFUTADOR. La pieza del autor ya está escrita en esta carpeta, en la ruta de «Salida» del encargo. Hacé sólo la sección «Refutación»: no edites la pieza, escribí tu archivo .refuta.md y cerrá con el VEREDICTO.' || rc=$?
  fi
  echo "$rc $(date -u +%FT%TZ)" > "$BASE/logs/$id.fin"
  rm -f "$BASE/logs/$id.vivo"
}

_nuevos() { (cd "$BASE/frentes/$1" && find . -type f -newer "$BASE/logs/$1.marca" | sed 's|^\./||' | sort); }

estado() {
  local d id a r e
  for d in "$BASE"/frentes/*/; do
    id="$(basename "$d")"
    a="$(cut -d' ' -f1 "$BASE/logs/$id.autor.fin" 2>/dev/null || true)"; r="$(cut -d' ' -f1 "$BASE/logs/$id.refuta.fin" 2>/dev/null || true)"
    if [[ -f "$BASE/logs/$id.vivo" ]]; then e="corriendo"; else e="terminó rc=$(cut -d' ' -f1 "$BASE/logs/$id.fin" 2>/dev/null || echo '?')"; fi
    echo "$id · $e · autor rc=${a:--} · refutador rc=${r:--} · archivos nuevos: $(_nuevos "$id" | wc -l)"
  done
}

juntar() {
  local d id f
  rm -rf "$BASE/resultados"; mkdir -p "$BASE/resultados/logs"
  for d in "$BASE"/frentes/*/; do
    id="$(basename "$d")"
    while IFS= read -r f; do
      mkdir -p "$BASE/resultados/salidas/$id/$(dirname "$f")"; cp "$d$f" "$BASE/resultados/salidas/$id/$f"
    done < <(_nuevos "$id")
    cp "$BASE"/logs/"$id".*.salida "$BASE"/logs/"$id".*.fin "$BASE/resultados/logs/" 2>/dev/null || true
  done
  estado > "$BASE/resultados/estado.txt"
  tar -C "$BASE" -czf "$BASE/resultados.tgz" resultados
  echo "listo: $BASE/resultados.tgz ($(find "$BASE/resultados/salidas" -type f 2>/dev/null | wc -l) archivos nuevos)"
}

case "${1:-}" in
  lanzar)   shift; lanzar "$@" ;;
  reanudar) shift; reanudar "$@" ;;
  _frente)  shift; _frente "$@" ;;
  estado)   estado ;;
  juntar)   juntar ;;
  parar)    tmux kill-session -t "$SESION" 2>/dev/null && echo "enjambre de MAPO cortado" || echo "no hay enjambre de MAPO corriendo" ;;
  *) echo "uso: bash enjambre_mapo.sh lanzar <repo.tgz> <plazo> <id>... | reanudar <plazo> [máximo] | estado | juntar | parar"; exit 2 ;;
esac
