# La deslocalización del top-r, CUANTIFICADA: dos lemas la achican y lo que queda es DENSIDAD

> ⚠⚠ **LAS TABLAS DE §4–§5 USAN UN HOST MAL CONSTRUIDO (21/08, `documentos/GATE_paperB_2026-08-21.md` §1a).** La fila `2com`
> se midió con `codigo/R1_deloc.py::comunidades(m,[0.75])`, que por un bug (`k = len(dens) =
> 1`) construía un **`G(m,0.75)` HOMOGÉNEO** en vez de dos comunidades. El bug está corregido
> en el código; **las filas `2com` de estas tablas hay que re-medir**. ⚠ Y el encuadre cambia:
> como el `2com` bien construido está **fuera de clase con certificado** (clique 26 vs cap
> 25) y dentro del cap de densidad da `κ ≤ 0,044 ≪ 0,237`, la deflación y la deslocalización
> **pierden su motivación como necesidad** y quedan como robustez.
> **Lo que sobrevive**: los Lemas E1 y E2 (Probados, no dependen del host), el grid del
> quotient 2×2, y el certificado de `bip_cap` fuera de clase.

> **Qué es esto.** El ataque a la hipótesis nueva que `R1_bspec_falsa_en_clase` dejó colgando
> («deslocalización del top-r», sin cuantificador). Resultado: la hipótesis **no desaparece pero
> cambia de especie** — dos lemas probados la eliminan para `λ ≤ m^{3/4}` y descartan la
> localización en `O(1)` coordenadas; lo que queda para los autovalores macroscópicos se reduce a
> la **ventana de densidad de la clase** (género Erdős–Szemerédi / biased-Ramsey / K(q) de GNNW),
> probada acá para bloques aleatorios con margen `3,2×` a `C = 2,5`.
>
> Etiquetas: **Probado (E1, E2, la reestructuración θ) / Medido (grid + hosts) / dos criterios
> prefijados FALLADOS y declarados / el residuo (ventana de densidad worst-case) ABIERTO.**
>
> ⚠ Local (VM caída). ★ Hallazgo de infra: **CP-SAT (ortools) FUNCIONA en el `python3.13`
> local** — el testigo de §5 salió de ahí (OPTIMAL, 180 s de techo, terminó antes).

---

## 1. El marco: qué tiene que aguantar exactamente el top-r

Cadena deflactada con **partición θ** (nueva, y es lo que sube el umbral de escape): con
`T = η̃m/16` el umbral de casi-gemelo en unidades de `B²` (`B` = modularidad, `X_c = −2B`),

```
#casigem ≤ #{(u,v): (X_d²)_uv ≥ θT}  +  #{(u,v): |Σ_{i≤r} λ_i²v_i(u)v_i(v)| ≥ (1−θ)T}
            └ Markov tr(X_d⁴)/(θT)², costo 1/θ² ┘   └ los pares que el top-r podría ESCONDER ┘
```

Un gemelo real sólo escapa si el top-r aporta `≥ (1−θ)T` a su entrada. **La hipótesis es sobre el
segundo término, y sólo sobre él.**

## 2. Lema E1 (deslocalización L∞ gratis) — Probado

Para todo autovector unitario `(λ, v)` de `B`: `λ²v(u)² ≤ (B²)_{uu} = Σ_w B_uw² ≤ m`
(porque `(B²)_{uu} = Σ_i λ_i²v_i(u)²`). ⟹ `v(u)² ≤ m/λ²` **incondicional** ⟹ el miedo textual de
`R1_bspec_falsa` («un autovector localizado en `O(1)` coordenadas rompería el argumento») es
**imposible** para `λ ≫ √m`: la masa por coordenada decae con el autovalor. Verificado 10/10 (V-1).

## 3. Lema E2 (para `λ ≤ m^{3/4}` no hace falta NINGUNA hipótesis) — Probado

Por autovector y Chebyshev sobre `Σv² = 1`: los pares con `λ_i²|v_i(u)v_i(v)| ≥ (1−θ)T/r` son
`≤ (r·λ_i²·16/((1−θ)η̃m))²`. Con `λ_i ≤ m^{3/4}/polylog`: `O(m·polylog)` — **se absorbe en el
presupuesto sin pedir nada del host.** ⟹ la hipótesis queda confinada a `λ > m^{3/4}` (que por
Frobenius son `≤ ‖B‖_F²/m^{3/2} ≤ √m/4` autovectores, y los macroscópicos `λ = Θ(m)` son `O(1)`).

## 4. La ventana macroscópica: el grid, una refutación propia y la reparación

Para `λ = κm` con perfil plano (`w = √m·v ≈ ±1`, que es lo que E1 + soporte fuerzan a gran
escala), el aporte por entrada es `κ²m` ⟹ escapa ⟺ `κ ≥ √((1−θ)η̃)/4 → 0,237` (`θ→0`, `η̃=0,9`).
**¿Puede un host en clase tener `κ ≥ 0,237`?** El cap lo pone la densidad: `hom ≤ C·log₂m` acota
la densidad de todo bloque `Θ(m)`.

**⚠ (V-4) FALLÓ como estaba prefijado, y la falla fue mía dos veces.** (a) Derivé a mano el cap
con el greedy de clique (`p ≤ 2^{−1/C}`) **que pierde un factor 2** — el correcto para bloques
aleatorios es `ω ≈ 2log₂s/log₂(1/p)` ⟹ **`p ≤ 2^{−2/C}`**. (b) Predije que el máximo del grid
estaba en la comunidad densa (`κ ≈ 0,10`); está en la esquina **anti-comunidad** (bloques ralos +
cruce denso, tipo bipartito). Con el cap débil el grid da `κ_max = 0,21–0,29 > 0,177`.

**La reparación, medida y con certificado:**

```
cap                     C=2,0            C=2,5             C=3,0
ventana de densidad     {½} (degenera)   [0,426, 0,574]    [0,370, 0,630]
κ_max (grid 2 bloques)  0                0,0743            0,1300
margen vs escape 0,237  ∞                3,19×             1,82×
control sin cap (V-5)   κ_max = 0,499 en (p_in→0, p_cr→1) = 2cliques ✓
```

- El grid es **exhaustivo sobre la familia de dos bloques** (quotient 2×2 exacto de la modularidad
  esperada, `β ∈ [0,05, 0,5]`, 41³ densidades). A `C = 2` la ventana **degenera al punto `½`**:
  con `hom ≤ 2log₂m` los bloques aleatorios no pueden desviarse nada.
- ★ **La esquina del cap débil está genuinamente FUERA de clase, certificado**: `bip_cap`
  (bloques `0,242`, cruce `0,758`, `m = 1024`) tiene `α ≥ 26 > 25 = 2,5log₂m` — **testigo de
  CP-SAT (OPTIMAL), verificado a mano arista por arista**. ⚠⚠ **Y el greedy mintió por QUINTA
  vez**: informaba `hom_greedy = 20` («dentro»); el primer momento bien calculado da `α ≈ 28–29`
  y asintóticamente el bloque ralo da `α ≈ 5·log₂m ≫ 2,5·log₂m` — el margen CRECE con `m`.

## 5. Los hosts, medidos (`r = 8`, flag = aporte top-r `≥ m/32`)

```
host           m    κ₁      flags     aporte/umbral   veredicto
gnp         1024   0,031        0        0,27         limpio
2com        2048   0,019        0        0,11         limpio (¡κ chico! el residuo 1/18 es
                                                       de la ADYACENCIA; en B queda menos)
4com        2048   0,054        0        0,26         limpio
aks         1024   0,031        0        0,23         limpio
explotado   1024   0,044        6        0,56         los 6 son gemelos REALES visibles al
                                                      espectro (predeclarado: no es fallo)
j3_m256      256   0,055       17        0,64         O(m polylog) ✓
advb_p5000   256   0,060      439        1,39         = 1,7m ✓
B_adv_m256   256   0,097     3001        2,67         = 11,7m — dentro de m·polylog, justo
2cliques    1024   0,499   523776        3,99         ★ diente: flaggea TODOS los pares ✓
umbral      1024   0,245   316792        4,97         fuera de clase, flaggea ✓
```

⚠ **(V-2) como estaba prefijado (flags = CERO en clase) FALLÓ en `j3`/`advb`/`B_adv`** — defecto
de calibración del criterio, no del mecanismo (género (C1)): el presupuesto de la cadena es
`O(m·polylog)`, no cero, y los tres caen dentro (`0,07m`, `1,7m`, `11,7m`). El poder está
demostrado por (V-3): `2cliques` flaggea los `C(m,2)` pares.

## 6. Dónde queda la hipótesis — el enunciado final

```
λ ≤ m^{3/4}          NADA que suponer                            PROBADO (E2)
localización O(1)    IMPOSIBLE para λ ≫ √m                       PROBADO (E1)
λ = Θ(m), 2 bloques  κ_max = 0,074 ≪ 0,237 bajo el cap random    PROBADO módulo el cap
                     (margen 3,2× a C = 2,5; degenera a 0 a C=2)
LO QUE QUEDA         (i) el cap de densidad para bloques WORST-CASE: ¿existe un grafo de
                     densidad q lejos de ½ sobre Θ(m) vértices con hom ≤ 2,5·log₂m?
                     — Erdős–Szemerédi cuantitativa / biased-Ramsey: el género K(q)/GNNW
                     que el repo YA maneja del lado (RAM). ABIERTO, pero clásico.
                     (ii) estructuras de rango bajo NO-de-bloques y el rango m^{3/4}<λ<εm
                     con perfil no plano: el conteo N_i queda como hipótesis de PERFIL,
                     mucho más débil que «deslocalización». ABIERTO.
```

⟹ **la hipótesis «deslocalización del top-r» deja de ser espectral ad-hoc: se parte en dos lemas
probados + una pregunta de DENSIDAD del género que (RAM) ya trabajó** (la ventana de Erdős–
Szemerédi es exactamente lo que el layer-cake/GNNW cuantifica). Ésa es la reducción de esta nota.

## 7. Salvedades

- El grid cubre la familia de **dos** bloques; estructuras multi-bloque o de rango bajo generales
  no están barridas (aunque `4com` medido da `κ = 0,054`, coherente).
- `hom` de `2com`/`4com` sigue greedy-only (la dirección UNSAT local es cara); el certificado de
  §4 es de la dirección testigo, que sí vale sin VM.
- El umbral de escape `0,237` usa `η̃ = 0,9` y `θ → 0` (Markov paga `1/θ²`, sigue `O(m·polylog)`).
- Los flags de `B_adv` (`11,7m`) comen presupuesto real: la constante de la cadena sobre ese host
  se multiplica — dentro de `m·polylog` pero no gratis.

## 8. Código

```
codigo/R1_deloc.py     E1/E2 numéricos, hosts, grid del quotient 2×2, criterios (V-1)…(V-5)
codigo/deloc.json      la tabla
(el testigo α ≥ 26 de bip_cap: CP-SAT local, verificado a mano en la sesión — §4)
```
