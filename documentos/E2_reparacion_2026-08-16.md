# La reparación de E.2: la expansión en `T` es innecesaria — el objeto es una correlación de DOS bloques disjuntos, y el Lema D la mata

**2026-08-16.** Respuesta al hueco que HG9 abrió (`huecos_medidos_2026-08-16.md`
§3quinquies: la serie de E.2 crece ~8× de `k=4` a `k=5` ⟹ E.2 no cierra como está
escrito). **El diagnóstico completo invierte la conclusión**: lo que falla no es el
enunciado del ensamble sino **la ruta de prueba**, y la ruta correcta **elimina la
expansión entera**. Etiquetas: **Probado (la identidad, dos líneas) / Reducción (E.2 al
Lema D) / MEDIDO (las dos piezas)**. Código: `e2_cancelacion_vm.jl` (HG10).
Estado global: `estado_2026-08-09.md`.

## 1. El objeto del ensamble NO necesita la expansión — **Probado (por definición)**

> ⚠⚠ **CORRECCIÓN (HG11, el mismo día)**: la primera versión de esta sección afirmaba la
> identidad `Σ_T λ_T·corr_T = Avg[ω·dev²]/Avg[dev²]` como exacta. **El test la refuta**
> (error relativo `0,12–0,53` en hosts sanos, criterio `≤ 1e−12`), y la razón es una
> confusión de medidas **del género que el repo tiene fichado**: la expansión
> `ω = Σ_T λ_T φ_T` es exacta con `λ_T = E_μ̄[ω·φ_T]` en la **medida producto sesgada
> `μ̄`** — no en la **medida empírica** de las tuplas del host, que es sobre la que corre
> `Avg`. Con la empírica los `φ_T` no son ortonormales (las tuplas comparten vértices) y
> la identidad falla. **Registrado como error propio.**

**Pero la reparación no dependía de esa identidad — es más simple.** El objeto del
ensamble es, **por definición de promedio condicionado**:

> **Identidad E.2′.**
> ```
> Avg_adm[dev²]      Avg[ω·dev²]
> ─────────────  =  ───────────────────
>   Avg[dev²]        Avg[ω] · Avg[dev²]
> ```
> ⟹ lo que hay que probar **no es** una suma sobre `2^{n_c}` términos: es que
> **`ω` y `dev²` están casi decorreladas**.

**Ésa es toda la reparación.** La ruta anterior expandía en `T`, acotaba término a término
por valor absoluto (`|λ_T/λ_∅| ≤ ρ^{|T|}`) y sumaba `Σ_s C(n_c,s)ρ^s|corr_s|` — un objeto
que **crece con `k` aunque el original decrezca**, porque tirar el signo destruye la
independencia estructural. HG9 midió exactamente eso: la cota, no el objeto.

## 2. Por qué la correlación es chica: es el LEMA D — **Reducción**

`ω` es la admisibilidad de ventana: una función booleana de las **aristas internas** de
`F₀`. `dev²` suma sobre vértices **externos** `v ∉ F₀`, leyendo las aristas `v→F₀` y
`v→{a,b}`. Por el **Lema D (disyunción de coordenadas)** los dos conjuntos de coordenadas
son **disjuntos**:

- **host producto**: independencia **exacta** ⟹ el cociente es **1**, sin error;
- **bajo el perfil**: el acople son correlaciones centradas genuinas (sin diagonales)
  entre dos bloques disjuntos — **de orden bajo**, el género que el stack acota, y **no**
  una suma en `n_c` slots.

⟹ **E.2 se reduce al Lema D + una correlación de dos bloques**, y desaparece toda la
maquinaria de la expansión (BK-W.1′ para el ensamble, la serie en `n_c`, el término plano).
⚠ Y esto explica por qué el gate encontró que **el Lema D no está citado en ningún
documento del 15/08** siendo load-bearing: es exactamente la pieza que sostiene este paso.

## 3. Lo medido (HG10 + HG11, VM, enumeración exacta) — **dos criterios pasan, uno falla**

```
 host      m  k1  nb   R1 (identidad)  E_rel      Σ|λ·corr| real   con ρ^{|T|}   factor
 gnp      24  3   9    1,213e−01       0,09508      0,335            13,364       39,9×
 gnp      30  3   9    1,834e−01       0,04260      0,358            10,056       28,1×
 gnp      36  3   9    5,666e−02       0,00216      0,120             7,066       58,7×
 gnp      42  3   9    9,839e−02       0,00470      0,163             8,271       50,6×
 gnp      30  4  14    3,529e−01       0,00356      0,613            94,043      153,5×
 gnp      36  4  14    1,436e−01       0,00611      0,213            54,442      255,4×
 bloques  30  3/4      —               0,06045 → 0,01024 (k1=3→4)
 twin     30  3/4      —               0,08083 → 0,00392    Σ|λ·corr| = 13,4 / 35,8
```

- **R1 (la identidad) FALLA** ⟹ §1 corregido: era mi error de medida, no un defecto del
  ensamble.
- **★ R3 (lo decisivo) PASA fuerte**: `E_rel(k1=4)/E_rel(k1=3) = 0,084` (gnp, `m=30`) y
  `0,17` (bloques) ⟹ **el objeto real DECRECE con `k` por 6–12×**, mientras la **cota**
  de HG9 **crecía 8×**. Objeto y cota van en direcciones opuestas: **el Teorema del
  ensamble se sostiene; lo que estaba roto era la ruta.**
- **R2 (Lema D) PASA en tendencia**: `E_rel` decae con `m` (gnp `k1=3`:
  0,095 → 0,043 → 0,0022 → 0,0047), consistente con que el error sea de **tamaño finito**
  (las tuplas comparten vértices) y no estructural.
- **★ R5 cuantifica el culpable**: con los `λ_T` **reales** la suma en valor absoluto es
  **0,12–0,88**; con la cota `ρ^{|T|}` de BK-W.1′ la misma suma da **7–140**. ⟹
  **BK-W.1′ pierde un factor 27–255×** en este uso — dos órdenes de magnitud. Ésa es,
  cuantificada, la razón por la que la ruta vieja diverge.

⚠ **R4 (control twin) FALLA y acota el alcance**: `E_rel` del twin (0,004–0,081) **no se
separa** de los sanos ⟹ con la `ω` simplificada de este test (`e(F₀) = w` fijo) y combo
fijo, `E_rel` **no discrimina**. Lo que sí discrimina es `Σ|λ·corr|` (13–43 en twin contra
0,12–0,88 en sanos, **30×**). ⟹ **este test no cierra la validación**: hay que rehacerlo
con la `ω` real de S1.1 antes de declarar la reparación verificada. Lo que **sí** queda
firme es la separación objeto↔cota (R3, R5), que es lo que decide el destino de E.2.

## 4. Estado propio

```
El objeto = Avg[ω·dev²]/(Avg[ω]Avg[dev²])   PROBADO (por definición; no necesita expansión)
"Σ_T λ_T corr_T = ese objeto"                ⚠ REFUTADO por HG11 — vale en la medida
                                             PRODUCTO μ̄, no en la empírica. Error propio,
                                             registrado (género: confusión de medidas)
E.2 ⟸ Lema D + correlación de 2 bloques      REDUCCIÓN — falta la cota del acople bajo
                                             el perfil (orden bajo, género del stack)
El ensamble (S2b-cond)                       SE SOSTIENE — el objeto DECRECE con k
                                             (6–12×) mientras la cota CRECE (8×)
La ruta vieja (expansión en T)                MUERTA — y el culpable está cuantificado:
                                             BK-W.1′ pierde 27–255× contra los λ_T reales
Validación de la reparación                  ⚠ INCOMPLETA — el control twin no discrimina
                                             con la ω simplificada: rehacer con la ω de S1.1
Lema D                                        ⚠ METERLO al cuerpo: es el instrumento de
                                             este paso y no se cita en los docs del 15/08
```

**Lo que queda de E.2**, en orden: **(1)** rehacer HG11 con la **`ω` real de S1.1** (sin
eso la validación no cierra — el control twin no discrimina hoy); **(2)** escribir la cota
del acople `ω ↔ dev²` bajo el perfil (dos bloques disjuntos, correlaciones centradas de
orden bajo). **Ya no hace falta una idea nueva**: el instrumento es el Lema D, que estaba
en la cadena desde el 14/08 sin que ningún documento del 15/08 lo citara — y el diagnóstico
de por qué la ruta vieja falla está cuantificado (BK-W.1′, dos órdenes de magnitud).
El estado global vive en `estado_2026-08-09.md`.
