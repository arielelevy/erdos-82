#!/bin/bash
# C4 EN LA BANDA — la grilla de puntos que son simultaneamente:
#   (a) y > hom(gnp)          (si no, F >= y ya lo da hom y no dice nada)
#   (b) y <= 1,3 sqrt(m)      (el techo derivado: arriba de ahi la arquitectura no afirma nada)
#   (c) c = y/log2(m) <= c_4 = 2,138   (lo maximo que k <= 4 puede servir, y k=4 es el ultimo
#                                       k con enumeracion COMPLETA — mas alla no hay instrumento)
# Esas tres dejan UN y por m:
#   m=256  -> y=17 (c=2,125)    m=512 -> y=19 (c=2,111)    m=1024 -> y=21 (c=2,100)
# El punto de operacion viejo (m=80, y=12, c=1,898) tenia la banda VACIA (1,3 sqrt 80 = 11,6).
#
# ─────────────────────────────────────────────────────────────────────────────────
# CRITERIOS, FIJADOS ANTES DE CORRER
#  (J-1) CONTROL DE COMPARABILIDAD: el greedy k=1 tiene que seguir BAJO (<= 10 %) en cada
#        (m,y) nuevo. Si salta, la dinamica de descenso cambio de regimen y la comparacion
#        con m=40/80 NO es directa: se reporta, no se reinterpreta.
#  (J-2) frac_bajada se espera SATURADA (100 % para k >= 2; ya lo estaba a m=40 y m=80) y por
#        lo tanto NO informa. Queda declarado ANTES para que un "100 %" no se lea como logro.
#        La medida que informa es el EXITO DEL GREEDY (que el descenso TERMINE en spread 0).
#  (J-3) VEREDICTO: el exito del greedy con k <= 4 debe quedar >= 50 % en los puntos nuevos.
#        Si se derrumba al crecer m a c fijo, el paso (2) de la ruta de cota inferior NO
#        sobrevive a la banda. Si se mantiene, la ruta vive a c ~ 2,1 y la pregunta abierta se
#        corre a c creciente — que pide k creciente, y ahi ya no hay instrumento.
#  (J-4) NO se lee ningun k sin enumeracion completa. Acá k <= 4 la tiene por construccion;
#        cruzar a k >= 5 por muestreo es exactamente la falla registrada de K3' (cobertura
#        0,8 % / 0,06 %). No se cruza.
# ─────────────────────────────────────────────────────────────────────────────────

cd ~ || exit 1
P=python3
lanzar () {  # lanzar <etiqueta> <comando...>
  local et="$1"; shift
  setsid nohup bash -c "$* > c4b_${et}.log 2>&1" > /dev/null 2>&1 &
  echo "  lanzado $et"
}

# --- lo que INFORMA: el greedy (que el descenso termine) ---
lanzar g256   "$P c4_greedy_k.py 256  17 1,2,3 20 150"
lanzar g256k4 "$P c4_greedy_k.py 256  17 4      8  60"
lanzar g512   "$P c4_greedy_k.py 512  19 1,2,3 12 120"
lanzar g1024  "$P c4_greedy_k.py 1024 21 1,2   20 200"

# --- disponibilidad (con su control k=1 incorporado); se espera saturada ---
lanzar a256   "$P c4_kswaps_enumerados.py 256  17 1,2,3,4 10 2"
lanzar a512   "$P c4_kswaps_enumerados.py 512  19 1,2,3,4  8 2"
lanzar a1024  "$P c4_kswaps_enumerados.py 1024 21 1,2,3    6 2"

sleep 3
echo "--- procesos vivos ---"
pgrep -af "c4_(greedy_k|kswaps_enumerados)" | wc -l
