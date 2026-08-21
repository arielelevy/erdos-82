# ★★★ El cap de §7, con el cuantificador bien puesto: no hacía falta el worst-case — hacía falta INVERTIR la dirección. Y §7 queda CERTIFICADA a `m` finito

> **Qué es esto.** El ítem 3 del plan unificado: *«hoy el cap `p ≤ 2^{−2/C}` es para bloques
> ALEATORIOS (primer momento). El worst-case es Erdős–Szemerédi cuantitativa / biased-Ramsey.
> Sólo puede ENSANCHAR la ventana ⟹ empeorar el `C₀` ⟹ la conclusión de §7 es robusta, pero
> el enunciado hay que escribirlo con el cuantificador correcto.»*
>
> Al escribirlo con el cuantificador correcto apareció que **el problema no era el
> worst-case**: «la ventana de densidad» son **dos enunciados distintos y no equivalentes**, el
> repo escribió uno y probó el otro, y **§7 usa el que está probado**. ⟹ el residuo worst-case
> **sale del camino crítico del paper**, y §7 pasa de asintótica a **certificada a `m` finito**.
>
> Etiquetas: **(IN) Probado (primer momento, rincón saturado a error `4e-15`) + CERTIFICADO
> por CP-SAT (UNSAT en las dos direcciones, 6/6 filas) / (OUT) sólo lo que da Erdős–Szemerédi,
> y no alcanza para nada (§4) / la auditoría de dirección: 3 enunciados a reescribir, 4
> intactos — y los intactos son todos los que el paper usa / la tierra de nadie `2 < C <
> 4,55`: ABIERTA, y ahora con número.**

---

## 1. ⚠⚠ Las dos ventanas, que el repo venía usando como una

```
(IN)  ACHIEVABILITY.  Para todo C > 2 EXISTE un grafo C-Ramsey cuyas densidades de bloque
      llegan al borde h(C) = 2^{-2/C}.
      <= primer momento sobre un bloque ALEATORIO.  ★ ES LO QUE ESTA PROBADO.

(OUT) RESTRICTION.  TODO grafo C-Ramsey tiene sus densidades de bloque DENTRO de [1-h, h].
      <= pide una cota INFERIOR de hom para grafos ARBITRARIOS de densidad dada, o sea
         Erdos-Szemeredi cuantitativa.  ★ ES LO QUE EL REPO ESCRIBIO.
```

`R1_cap_en_C_2026-08-21.md` §2 dice, textual: *«`hom ≤ C·log₂m` **fuerza** `p ≤ h(C)`»*. Eso
es **(OUT)**. Y su prueba —primer momento sobre un bloque aleatorio— da **(IN)**: exhibe un
grafo cuya densidad llega al borde, no prohíbe densidades más allá. **Es una inversión de
dirección**, y del género que este repo ya tiene catalogado (⚠⚠ de `CLAUDE.md`: *un detector
que es cota INFERIOR no sirve como detector de RESTRICCIÓN* — acá es la misma confusión un
nivel más arriba, sobre el enunciado en vez de sobre el instrumento).

## 2. ★ (IN) es un rincón SATURADO — y por eso es exactamente el extremal

El rincón anti-comunidad balanceado (`β = ½`, `p_in = 1−h`, `p_cruce = h`) tiene **toda
densidad `≤ h` y toda CO-densidad `≤ h`**. Primer momento en las dos direcciones:

```
E[#K_k]  <=  C(m,k) h^{k(k-1)/2} < 1   para  k > 2 log2 m / log2(1/h) = C log2 m
E[#I_k]  <=  C(m,k) h^{k(k-1)/2} < 1   idem, porque 1 - p_in = h
```

⟹ `ω` y `α` tienen el **MISMO** techo y ese techo es **exactamente `C·log₂m`**: verificado a
error `≤ 4,4e−15` en 12 valores de `C` (`[W-1]`). O sea el rincón no es un punto cualquiera de
la familia: es el punto donde las dos cotas se tocan, y por eso es donde `κ` se maximiza.

> **Lema (IN), Probado.** Para todo `C > 2` y `m` grande hay un grafo de `m` vértices con
> `hom(G) ≤ C·log₂m` (whp, primer momento) y modularidad `κ₁(G) = 2^{−2/C} − ½ − o(1)`.

## 3. ★★★ Y a `m` finito está CERTIFICADO — §7 deja de ser asintótica

Construido el rincón y preguntado a CP-SAT *«¿existe clique/independiente `≥ ⌊C·log₂m⌋+1`?»*
— **UNSAT certifica `hom ≤ cap`** (regla del repo: para acotar `hom` por arriba hace falta
infactibilidad, no un testigo):

```
    C      m    dens    cap    k   clique   indep  kappa_1  h-1/2   veredicto
4,546    128  0,4941  31,82   32    UNSAT   UNSAT   0,2413  0,2372  DENTRO cert. + ESCAPA
4,546    256  0,4991  36,37   37    UNSAT   UNSAT   0,2425  0,2372  DENTRO cert. + ESCAPA
6,000    128  0,4916  42,00   43    UNSAT   UNSAT   0,2911  0,2937  DENTRO cert. + ESCAPA
6,000    256  0,4973  48,00   49    UNSAT   UNSAT   0,2988  0,2937  DENTRO cert. + ESCAPA
8,000    128  0,4931  56,00   57    UNSAT   UNSAT   0,3336  0,3409  DENTRO cert. + ESCAPA
8,000    256  0,4980  64,00   65    UNSAT   UNSAT   0,3428  0,3409  DENTRO cert. + ESCAPA
```

**6/6 filas: `C`-Ramsey certificado por infactibilidad en las dos direcciones Y `κ₁` por
encima del umbral de escape `κ* = 0,2372`.** Eso es un **testigo a `m` finito** de que el
mecanismo de deslocalización del top-`r` no se puede usar dentro de la clase — antes el
argumento era el máximo de un grid sobre un *quotient* de graphon, o sea una asintótica.

⚠ **Con precisión, y es la fila que hay que leer con cuidado**: a `C = 4,546` el `κ` medido
excede `κ*` por `1,7 %`, que está **dentro de la fluctuación de tamaño finito** (el propio
`κ₁` medido difiere de `h−½` en `±2 %` con signos distintos según `C`). ⟹ **los testigos que
escapan de verdad son `C = 6` y `C = 8`**, donde el margen es `23 %` y `44 %`. El `C₀ = 4,546`
sigue siendo el número exacto del enunciado asintótico; el certificado finito lo confirma
recién un poco más arriba.

## 4. (OUT) con el mejor input conocido, y no alcanza para nada

**Erdős–Szemerédi 1972** (*On a Ramsey type theorem*, Periodica Math. Hungar. **2**, 295–299):
existe `c > 0` tal que todo grafo de `s` vértices y densidad de aristas `q = min(p, 1−p)`
cumple

```
hom(G)  >=  c · log s / (q · log(1/q))
```

⟹ con bloques de tamaño `s = εm` y `hom ≤ C·log₂m`: `ψ(q) := q·log₂(1/q) ≥ c/C`, o sea
`q ≥ q_ES(C) := ψ^{−1}(c/C)`. La ventana **(OUT)** es `[q_ES, 1−q_ES]`. Contra la **(IN)**:

```
    C    q_IN = 1-h    q_ES(c=1)   q_ES(c=0,5)   q_ES(c=0,1)   razon (c=1)
 2,05        0,4915       0,2302        0,0601        0,0068          2,13
 2,50        0,4257       0,1421        0,0446        0,0053          3,00
 3,00        0,3700       0,1006        0,0342        0,0042          3,68
 4,55        0,2628       0,0514        0,0193        0,0026          5,12
 6,00        0,2063       0,0342        0,0134        0,0018          6,03
12,00        0,1091       0,0134        0,0056        0,0008          8,15
```

★ **La razón `q_IN/q_ES` CRECE con `C`** (`2,13 → 8,15`), como `log C`: es exactamente el
factor `log(1/q)` que ES pierde contra el grafo aleatorio. ⟹ **(IN) y (OUT) no son la misma
ventana y la brecha se abre con `C`**; usarlas como si fueran la misma es el error del §2 de la
nota anterior, y no es cosmético.

## 5. ★★ Los dos `C₀`, y la TIERRA DE NADIE

El umbral de escape del Lema E3 es `κ* = √((1−θ)η̃)/4 → 0,2372`. Y acá está el punto fino de
dirección:

```
MUERTE del mecanismo  (kappa_max >= kappa*)  pide EXHIBIR un C-Ramsey con kappa grande  -> (IN)
VIDA   del mecanismo  (kappa_max <  kappa*)  pide PROHIBIR que exista                    -> (OUT)

C0(muerte)      = -2 ln2 / ln(kappa* + 1/2)      = 4,547     [(IN), PROBADO + certificado]
C0(vida, c=1)   = c / psi(1/2 - kappa*)          = 1,974     [(OUT), via ES]
C0(vida, c=0,5) =                                = 0,987
C0(vida, c=0,1) =                                = 0,197
```

⟹ **el mecanismo está probado muerto para `C ≥ 4,55` y probado vivo para `C ≤ ~2c ≈ 2`
(o menos, según la constante de ES). En medio hay una TIERRA DE NADIE `2 < C < 4,55` donde no
está ni una cosa ni la otra** — y como la ES cuantitativa es lo mejor conocido en worst-case,
**esa franja no se cierra con las herramientas de hoy**. Es el residuo (i) de
`R1_deloc_cuantificada` §6, ahora con número y con la razón: falta el `log(1/q)`.

⚠ Y nótese la dirección del daño: la tierra de nadie **no** amenaza la conclusión de §7 (que es
la muerte, y usa (IN)). Lo que impide es afirmar que el mecanismo **funciona** en algún `C > 2`
— o sea impide el enunciado optimista, no el pesimista.

## 6. ★★ La auditoría de dirección: qué del repo hay que reescribir, y qué está intacto

```
afirmacion                                                    pide      veredicto
R1_cap_en_C §2 «hom <= C log2 m FUERZA p <= h(C)»            (OUT)   MAL ESCRITA: su prueba da (IN)
R1_cap_en_C §3 «kappa_max(C) = h - 1/2» como IDENTIDAD    las dos   degradar a «>=» (el «<=» pide OUT)
R1_cap_en_C §4 «la deslocalizacion se VACIA en C0 = 4,546»    (IN)   ✓ INTACTA
plan §1(7)(b) «la ventana ES |1-2q| <= 2^{1-2/C} - 1»        (OUT)   reescribir: «la clase ADMITE»
plan §1(7) union «§6 pide O(m^{-1/6}), §7 ofrece constante»    (IN)   ✓ INTACTA (pide EXISTENCIA)
R1_b8_dos_umbrales §5 «lo que C-Ramsey ENTREGA»                (IN)   ✓ OK leyendo «entrega» = «admite»
R1_matricial_cruda §6 «B_spec cruda FALLA por densidad sola»   (IN)   ✓ INTACTA (es un testigo)
```

⟹ **3 de 7 a reescribir, 4 intactas — y las 4 intactas son TODAS las que el paper usa como
conclusión.** El error estaba en la *motivación* del cap, no en su *uso*. Por eso §7 no sólo
sobrevive: mejora, porque el enunciado que necesita es más débil que el que estaba escrito y
además está certificado a `m` finito.

★ Y la ⚠ del grid exhaustivo de `R1_cap_en_C` §3 queda al revés de lo que parecía: el grid
maximiza `κ` **sobre la región (IN)**, así que su resultado es una **cota inferior** de
`κ_max`. Cotas inferiores de `κ_max` son justamente lo que mata el mecanismo. El grid está
bien; lo que estaba mal era llamarlo identidad.

## 7. Lo que esto le cambia al paper unificado

- **§7 se enuncia con (IN)** —*existe un `C`-Ramsey con `κ ≥ 2^{−2/C} − ½`*— que es un lema de
  primer momento de tres líneas, más el certificado CP-SAT a `m = 128, 256`. **El residuo
  worst-case sale del camino crítico**: el paper ya no depende de Erdős–Szemerédi cuantitativa
  ni de biased-Ramsey.
- **§12 gana un abierto con número**: la tierra de nadie `2 < C < 4,55`, o sea *«¿cuál es la
  ventana de densidad worst-case de la clase `C`-Ramsey?»*, con la observación de que cerrarla
  pide sacarle el `log(1/q)` a Erdős–Szemerédi.
- **La unión §6+§7 no se toca** (usa (IN)), o sea el hilo del plan §1(7) queda como está.

## 8. Código

```
codigo/R1_cap_worstcase.py   (W-1) el rincon saturado a 4e-15 · (W-2) el certificado CP-SAT
                             + kappa medido, 6 filas · (W-3) la ventana (OUT) via ES y su
                             divergencia · (W-4) los dos C0 y la tierra de nadie ·
                             (W-5) la auditoria de direccion. Determinista salvo el rincon
                             (semilla 82 fija).
```

## 9. Fuentes

- P. Erdős, E. Szemerédi, *On a Ramsey type theorem*, Periodica Mathematica Hungarica **2**
  (1972) 295–299 — la cota `hom ≥ c·log n/(ε·log(1/ε))` para densidad `ε`.
