#!/usr/bin/env bash
# Pasada corta por erdos4, desde la PC y sin modelo. Necesita la VM ya prendida (la prende Ariel).
#   bash review/factory/enjambre-vm-2026-12-23/cierre_vm.sh
# 1. Compila en la VM el Lean de los frentes 02 y 03 (review/enjambre/_gate_lean/) contra ~/howe82.
# 2. Trae los registros de la compilación y la carpeta _lean del frente 03.
# 3. Trae los informes de MAPO con el script de esa coordinadora, si está.
# 4. Desasigna la VM y verifica «VM deallocated». Esto corre SIEMPRE, también si algo de lo anterior falla.
# No toca la sesión de Claude guardada en la VM ni borra nada ahí.
# Que compile no es un gate: falta que otro agente coteje los enunciados con los del proyecto.
set -uo pipefail
SUB="${AZ_SUB:?Falta AZ_SUB: id de la suscripción de Azure}"; RG="ERDOS_EUS2"; VM="erdos4"
AQUI="$(cd "$(dirname "$0")" && pwd)"
REPO="$(cd "$AQUI/../../.." && pwd)"
GATE="$REPO/review/enjambre/_gate_lean"
MAPO="D:/Apps/MAPO/.temp/revision-erdos4/traer-informes.sh"

estado_vm() {
  az vm get-instance-view --subscription "$SUB" -g "$RG" -n "$VM" \
    --query "instanceView.statuses[?starts_with(code,'PowerState')].displayStatus" -o tsv 2>/dev/null | tr -d '\r'
}
desasignar() {
  local rc=$? e
  trap - EXIT
  echo "--- desasignando $VM"
  az vm deallocate --subscription "$SUB" -g "$RG" -n "$VM" >/dev/null 2>&1 || echo "az vm deallocate devolvió error"
  e="$(estado_vm)"
  echo "estado final: ${e:-desconocido}"
  if [ "$e" != "VM deallocated" ]; then echo "ATENCION: la VM NO quedó desasignada; avisar ya a la supervisora"; exit 9; fi
  exit "$rc"
}
trap desasignar EXIT

CFG="$(python -c "import os;print(os.path.expanduser('~/.lienzo/erdos_vms.json').replace(chr(92),'/'))")"
leer() { python -c "import json,sys,os;d=json.load(open(sys.argv[1],encoding='utf-8'));v=d if isinstance(d,list) else d.get('vms',d);x=(v if isinstance(v,list) else list(v.values()))[0];print(os.path.expanduser(str(x[sys.argv[2]])).replace(chr(92),'/'))" "$CFG" "$1"; }
HOST="$(leer host)"; CLAVE="$(leer clave)"
case "$HOST" in *@*) DEST="$HOST" ;; *) DEST="azureuser@$HOST" ;; esac
OPC=(-i "$CLAVE" -o StrictHostKeyChecking=accept-new -o ConnectTimeout=20 -o BatchMode=yes -o LogLevel=ERROR)

e="$(estado_vm)"
echo "estado inicial: ${e:-desconocido}"
if [ "$e" != "VM running" ]; then echo "la VM no está prendida: no hay nada que traer"; exit 3; fi
for f in Sparse02.lean Flat03.lean; do
  if [ ! -f "$GATE/$f" ]; then echo "falta $GATE/$f"; exit 2; fi
done

falla=0
echo "--- compilar el Lean de 02 y 03"
ssh "${OPC[@]}" "$DEST" 'mkdir -p ~/gate_enjambre' || exit 4
scp "${OPC[@]}" "$GATE/Sparse02.lean" "$GATE/Flat03.lean" "$AQUI/cierre_vm_remoto.sh" "$DEST:gate_enjambre/" || exit 4
ssh "${OPC[@]}" "$DEST" 'bash ~/gate_enjambre/cierre_vm_remoto.sh' || { echo "la compilación falló o no terminó"; falla=1; }
for f in version.log Sparse02.log Flat03.log lean_frente03.tgz; do
  scp "${OPC[@]}" "$DEST:gate_enjambre/$f" "$GATE/" 2>/dev/null || { echo "no pude traer $f"; falla=1; }
done
for f in Sparse02 Flat03; do
  if [ -f "$GATE/$f.log" ]; then echo "$f: $(tail -n 1 "$GATE/$f.log")"; fi
done

echo "--- informes de MAPO"
if [ -f "$MAPO" ]; then
  bash "$MAPO" || { echo "el script de MAPO devolvió error"; falla=1; }
else
  echo "no está $MAPO: avisar a MAPO-coordinadora-2"; falla=1
fi
exit "$falla"
