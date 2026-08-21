"""Cierra los huecos de la tabla del §6 del paper unificado, en modo DECISION.

Los hosts `aks`, `explotado` y `2com` de la tabla de R1_dualidad_tensor no viven como .txt:
se generan con semilla fija (82) desde ese mismo script. Los reconstruyo IDENTICOS
importando sus constructores, y les pregunto la decision de clase (no el maximo):

    hom(G) <= 2,5 log2 m ?   <=>   NO existe clique NI independiente de tamano floor(cap)+1

UNSAT en las dos = DENTRO (certificado por infactibilidad).  SAT = FUERA (testigo
verificado arista por arista).  TIMEOUT no decide.

★ El punto: `j3_m256_d11` estaba «sin decidir, va a la VM» desde el 17/08 porque se lo
atacaba MAXIMIZANDO alpha (19 por greedy contra el cap 20). En modo decision cerro en
6,6 s en local. Asi que estos tres tambien deberian ser locales.

USO
    python certificar_clase_tabla6.py [limite_s]
"""

import json
import math
import sys

from certificar_clase import decidir
from R1_dualidad_tensor import aks, dos_com, explotado, gnp

LIMITE = float(sys.argv[1]) if len(sys.argv) > 1 else 900.0

CASOS = [
    ("gnp", 128, lambda: gnp(128, 82)),
    ("gnp", 256, lambda: gnp(256, 82)),
    ("aks", 256, lambda: aks(256, 82)),
    ("explotado", 256, lambda: explotado(256, 82)),
    ("2com", 256, lambda: dos_com(256, 82)),
]

print("LOS HUECOS DE LA TABLA DEL §6, EN MODO DECISION")
print("=" * 84)
out = []
for nb, m, f in CASOS:
    A = f()
    A = (A != 0).astype("int8")
    cap = 2.5 * math.log2(m)
    k = int(math.floor(cap)) + 1
    dens = A.sum() / (m * (m - 1))
    print(f"\n=== {nb}  m = {m}  dens = {dens:.4f}  cap = {cap:.2f}  pregunta: >= {k}?",
          flush=True)
    fila = {"host": nb, "m": m, "cap": cap, "k": k, "densidad": round(float(dens), 4)}
    for clique in (True, False):
        nom = "omega" if clique else "alpha"
        est, S, dt = decidir(A, k, clique, LIMITE)
        fila[nom], fila[nom + "_s"] = est, round(dt, 1)
        if S is not None:
            fila[nom + "_testigo"] = [int(v) for v in S]
        print(f"    {nom:>5} >= {k} ?  {est}"
              f"{'' if S is None else f'  TESTIGO tamano {len(S)} (verificado)'}"
              f"   [{dt:.1f} s]", flush=True)
    if fila["omega"] == "UNSAT" and fila["alpha"] == "UNSAT":
        fila["veredicto"] = "DENTRO (certificado por infactibilidad)"
    elif "SAT" in (fila["omega"], fila["alpha"]):
        fila["veredicto"] = "FUERA (testigo verificado)"
    else:
        fila["veredicto"] = "SIN DECIDIR (timeout)"
    print(f"    ==> {fila['veredicto']}", flush=True)
    out.append(fila)
    with open("certificacion_clase_tabla6.json", "w") as fh:
        json.dump(out, fh, indent=1)
print("\nguardado en certificacion_clase_tabla6.json")
