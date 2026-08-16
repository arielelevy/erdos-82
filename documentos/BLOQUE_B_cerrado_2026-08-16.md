# Bloque B **CERRADO**: los tres mecánicos, y T2 queda condicional sólo a la vara

**2026-08-16 (cierre).** Los tres ítems que `PLAN_T2_incondicional` puso como Bloque B.
Etiquetas por ítem abajo. Scripts: `codigo/antigemelos_espejo.py`, `b2_dicb31.py`,
`b3_reentrada.py`. Estado global: `estado_2026-08-09.md`.

---

## B.1 — Anti-gemelos: **nada que bancar** *(Cerrado)*

`L22_ventana` §129 ya lo había resuelto el 15/08: **el gap va de un solo lado**. Con `|w̄|`
el enunciado sería **falso** —los anti-gemelos existen y están en clase—, pero `1+w_v ≥ 0`
vale siempre para `z` normalizado, así que `Π(1+w_v)` no se descontrola por abajo y alcanza
con `w̄ ≤ 1−2ε₀` haciendo el paso sobre `Δ⁺`.

⟹ **los anti-gemelos no violan (H1) y no hay que bancarlos.** Que sean "imbancables" es
irrelevante. Hecho: **(a)** el chequeo de que ningún consumidor vivo use `|w̄|` —pasa, los
cinco son unilaterales— y **(b)** la tercera rama escrita en `DIC_B1B2` §6.

*(El lema espejo que derivé para bancarlos —banco bicolor sobre `S = N(u)∩N̄(v)`, cota
idéntica a DIC-B4— queda archivado: es correcto y resuelve un caso que no ocurre.)*

## B.2 — `|B_R − B_B| ≤ 2g·L_f`: **PROBADA, y sin hipótesis sobre los colores** *(Cerrado)*

El plan pedía *"probarla desde la construcción del banco, o enunciarla y verificar el uso"*.
Sale probada, y por una razón más simple de la esperada — **la cota vale incluso en el
reparto de colores peor posible**:

```
1.  |B_R − B_B| ≤ B_R + B_B = B            desigualdad triangular, sin hipótesis
2.  B = σ·log₂n  con σ ≤ 0,032              el balance de DIC-B5
3.  2g·L_f = 2g(1−σ)·log₂n ≥ 1,00·log₂n
⟹  |B_R − B_B| ≤ 0,032·log₂n  ≪  1,00·log₂n = 2g·L_f        ∎
```

**No hace falta ninguna hipótesis sobre cómo se reparten los colores**: vale aunque el
adversario los elija todos del mismo. Lo que la salva es que **el banco total es diminuto
comparado con el host final**. Margen: `31,6×` a `δ*`, `166,9×` a `δ′`.

⚠ **Y eso identifica el "32× medido" que circulaba**: era esta cuenta. Coincide a la
primera cifra (`31,6` contra `32`). **Es una prueba, no una medición**, y hay que
re-etiquetarla.

*Queda aparte* el encogimiento por `η` (`∂ℛ`, no `ℛ_*`) que `DIC_B1B2` §6 menciona: es una
corrección al **dominio** del lema, no a esta hipótesis.

## B.3 — La re-entrada: **el presupuesto es `0,187` bits/vértice** *(Cerrado)*

**Por qué AKS no se re-paga por escala** — y no es un detalle, es la diferencia entre que
la línea viva o muera:

```
si AKS se re-pagara:  log₂(1/γ) = 2,76·10⁴ bits por escala
                      × 0,0461·log₂n escalas
                      = 1,27·10³ · log₂n          ← FATAL, es Θ(log n)
```

`DIC_B1B2` §2quater lo resuelve: **en una escala de bancado no corre la cadena
probabilística**, sólo hace falta la ventana de grados, y **DIC-B5 la restablece sin AKS**.
AKS se paga **una vez**, en (P2), y entra en el `n₀` — **no en la tasa**.

**El presupuesto real**, calculado barriendo el overhead del balance:

```
overhead (bits/vért)    piso      excedente sobre GNNW
     0,000            0,52238        +0,00309
     0,065            0,52130        +0,00201
     0,100            0,52072        +0,00143
     0,187            0,51929         0,00000   ← el techo
```

⟹ **`0,187` bits/vértice de presupuesto**. El peel reparado cuesta `0,13–0,46` bits **por
escala**, y con `b = ω(1)` vértices bancados por escala el costo **por vértice es `o(1)`**:
entra holgado.

⚠ **Precisión sobre la fuente**: `DIC_B1B2` §2quinquies dice que el peel sin reparar
(`0,065–0,23` bits/vértice) da *"piso 0,52130 → tasa NEGATIVA ⟹ T2 MUERE"*. El `0,52130`
corresponde al extremo **bajo** (`0,065`) y **sí bate a GNNW** (`+0,00201`); lo que muere
ahí no es T2 sino el `0,5224`. **T2 muere en el extremo alto** (`0,23 > 0,187`). Vale
corregir el enunciado: el rango tiene los dos comportamientos, no uno.

---

## Estado tras el Bloque B

```
B.1 anti-gemelos            ✔ CERRADO — nada que bancar; rama escrita
B.2 |B_R−B_B| ≤ 2g·L_f      ✔ PROBADA — sin hipótesis de colores, margen 31,6×
B.3 re-entrada              ✔ CERRADO — presupuesto 0,187 b/v, el peel entra en o(1)
```

⟹ **T2 queda condicional a UNA sola cosa: la vara.** Ya no hay ítems mecánicos abiertos
entre el resultado de hoy y `f_𝒞(n) ≥ 0,5224·log₂n` sin hipótesis de host.

**Y la vara, a su vez, es `(H_w-cond)`** (`vara_es_Hw_2026-08-16.md`), cuya versión **en
media está probada incondicional**. Lo medido esta noche: en la franja media —la única zona
que la prueba necesita— `ϱ_eff ≈ 0,088` contra la vara `0,910`, **un orden de magnitud**.
