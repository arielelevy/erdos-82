"""Consolidacion del MAPA (2026-08-08): archiva secciones historicas, comprime la de hoy.

- 4bis..4septies  -> historia/mapa_secciones_4bis_4septies.md  (registro de sesiones viejas)
- 4novies         -> bloque compacto que apunta a documentos/sintesis_RAM_2026-08-08.md
- 1..4, 4octies, 5 quedan en MAPA (vigentes: normalizacion N1/N2, T1/determinante, plan)

No se pierde nada: todo lo archivado queda en historia/ con encabezado y punteros.
"""
import io
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAPA = os.path.join(RAIZ, "MAPA.md")
ARCH = os.path.join(RAIZ, "historia", "mapa_secciones_4bis_4septies.md")

COMPACTO = """## 4novies. Sesiones 2026-08-07 (tarde) y 2026-08-08 — resumen; el detalle está en la síntesis

**★ Documento de entrada de esta línea: `documentos/sintesis_RAM_2026-08-08.md`.** Consolida
trece notas con todas las demostraciones. Resumen en diez líneas:

- **Plan vigente**: `documentos/plan_iteraciones_2026-08-07.md` (27 propuestas con criterio de
  corte + 10 iteraciones). I1, I2, I3 hechas; I5 hecha y adelantada.
- **La vara baja (Probado)**: T1-débil con **cualquier** `g = ω(log)` + T2 ⟹ #82. El `2/3`
  queda para optimalidad, no para resolver.
- **Arquitectura de dos rondas (Probada salvo un nodo)**: Teoremas 1 y 2, Lemas E1, E2, E3′
  (el steering de `e(G[T])` resultó **innecesario**) y F ⟹ **(EQ) ⟹ T1-débil para `ε < 1/2`**.
- **(EQ) resistió por el régimen `t ≪ k`**, forzado por Ramsey; los **tres** accesos quedan
  cerrados (arcos menores piden `η ≳ k/t`; la inclinación deja el mismo CLT local; greedy
  muere por conteo). Para #82 hace falta una idea nueva ahí.
- **★ Teorema de umbral (Probado y medido)**: los 1-swaps existen sii `y < log₂ m`, y **eso
  unifica cuatro negativos** sueltos del proyecto. Álgebra: un swap mueve exactamente dos
  grados ⟹ genera el **subretículo de suma par** = lo que la paridad permite.
- **★ Pivote a (RAM)** (`f ≥ (½+δ)log₂n`, primera cota **no heredada** de Ramsey): cae del lado
  **constructivo** del umbral. **Lema D** (distancia media entre filas `≤ m/2`, dos líneas) +
  **Lema A1** ⟹ **Teorema T v2**: `F ≥ ηm` o `E[#swaps] = Ω(y²)`. Steering = **b-matching**.
- ⚠ **Hueco cuantificado**: la clausura del steering falla por un **factor ≈3** y el Lema D es
  ajustado ⟹ hace falta **estructura**, no conteo.
- **Cerradas con razón (7)**: Prömel–Rödl (**vacuo**: universalidad `≤ hom`), formas fijas
  (capadas en `hom`), VC/shattering (sólo `loglog m`), clique+genérico (saturación de grado),
  pigeonhole de `S`-gemelos solo (`c < 1/3`), y los tres accesos a (EQ).
- **Medido**: B1 en cinco escalas (`m = 20…36`, bandas planas, salto de paridad donde `(*)` lo
  pone); identidad P7 exacta 6/6; swaps vs predicción (error `≤ 7 %` en `c ≤ 1.25`); retículo
  sin degeneración rala (21 grafos). ⚠ Dos autocorrecciones registradas: la medición de energía
  era coincidencia de `k = 8`, y la abundancia por par no estaba probada.
- **Infra**: `m=64` repescado (`F: 20 → 24`, ratio 1.5 — el piso 1.25 era saturación por tercera
  vez); VM apagada; paquete arXiv verificado y **mail a McKay enviado** (números del mail
  chequeados contra el `.tex`: `0.99986`, `9/163`, Remark 3.8, 106 certificados).
  ⚠ **El dataset crudo de los 106 se había perdido** (no estaba en repo, git ni blob): se está
  **regenerando** con `transicion_heterogeneidad.py --seed 82` (ahora guarda el grafo en el
  JSON) para poder publicarlo como gist.

"""

PUNTERO = """## 4bis–4septies. Registro de sesiones 2026-08-04 → 2026-08-06 → **archivado**

Movido a **`historia/mapa_secciones_4bis_4septies.md`** para reducir contexto. Nada se perdió;
el índice de lo que contiene:

- **4bis** Ruta B y la curva de compromiso `c_t` (retomable; es la iteración I4 del plan).
- **4ter** Spread 1: `⌊m/2⌋` exacto hasta `m=28`, el mecanismo `t/d = 0.50`, refutación en 32 y
  36, y la familia (H)/(H′) con su cierre.
- **4quater** La constante de Dyson–McKay: dónde hay margen (el cubrimiento del Lema 2.3) y
  dónde no (cambiar la distribución de los `a_i` está descartado).
- **4quinquies** `N_{≥7} ≥ 31`: la reducción a SAT y su cierre por conteo de cláusulas.
- **4sexies** Las nueve ramas del 2026-08-05 con veredicto: la regularidad como **una** ecuación
  (`F` = mayor submatriz principal con `1` como autovector), la barrera de formas, el patrón
  autorreferencial `x_v` (círculo / Chevalley–Warning / Fourier), y la Rama 9 (Motzkin–Straus).
- **4septies** (H″), la escalera de ventanas, la constante `A ≈ 3.96`, CP-SAT validado.

⚠ Sigue vigente de ahí: el **patrón `x_v`** (por qué las tres maquinarias se detienen en el
mismo lugar), la **barrera de formas**, y **(H) cerrada con razón**. Todo lo demás es registro.

"""


def main():
    with io.open(MAPA, encoding="utf-8") as fh:
        L = fh.readlines()
    assert L[334].startswith("## 4bis"), L[334][:40]
    assert L[787].startswith("## 4octies"), L[787][:40]
    assert L[863].startswith("## 4novies"), L[863][:40]
    assert L[1031].startswith("## 5."), L[1031][:40]

    archivado = L[334:787]
    with io.open(ARCH, "w", encoding="utf-8") as fh:
        fh.write("# MAPA — secciones 4bis a 4septies (archivadas el 2026-08-08)\n\n")
        fh.write("> Registro de las sesiones 2026-08-04 → 2026-08-06, movido acá para reducir\n"
                 "> el contexto que se carga en cada request. **No es histórico muerto**: lo\n"
                 "> vigente de estas secciones está resumido en `MAPA.md` §4bis–4septies\n"
                 "> (bloque puntero) y en `documentos/sintesis_RAM_2026-08-08.md`.\n\n---\n\n")
        fh.writelines(archivado)

    nuevo = L[:334] + [PUNTERO] + L[787:863] + [COMPACTO] + L[1031:]
    with io.open(MAPA, "w", encoding="utf-8") as fh:
        fh.writelines(nuevo)
    print(f"MAPA: {len(L)} -> {sum(1 for _ in io.open(MAPA, encoding='utf-8'))} lineas")
    print(f"archivado: {len(archivado)} lineas -> {os.path.relpath(ARCH, RAIZ)}")


if __name__ == "__main__":
    raise SystemExit(main())
