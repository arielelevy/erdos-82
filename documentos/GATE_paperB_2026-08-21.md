# GATE del paper B: 17 BLOQUEANTES, 43 graves, 14/14 verificados — B NO se publica, y hay tres correcciones al ESTADO

> **Qué es esto.** El gate adversarial sobre los bloques de enunciados del paper B
> (7 referees Opus + verificadores escépticos; 22 agentes, 550 tool-calls, 3,2 M tokens).
> Resultado: **17 bloqueantes y 43 graves, con 14/14 verificaciones confirmadas y ninguna
> refutada**. El veredicto sobre el paper es claro: **B no se publica en este estado** —
> lo que falla no son detalles de redacción sino piezas del marco. Y tres hallazgos
> corrigen el **estado del proyecto**, no sólo el borrador.
> JSON completo: `codigo/resultados_funsearch/gate_paperB_2026-08-21.json`.

---

## 1. ★★★ LAS TRES CORRECCIONES AL ESTADO (las que importan más allá del paper)

### (a) ⚠⚠⚠ «`B_spec` global es FALSA dentro de la clase» queda RETIRADA — su contraejemplo está FUERA de clase

`R1_bspec_falsa_en_clase_2026-08-19.md` refutó `B_spec` global con el host `2com`
(mitad con densidad interna `¾`). **Dos hallazgos independientes del gate lo tumban:**

1. **BUG DE CÓDIGO (confirmado, mío)**: en `codigo/R1_deloc.py` la función
   `comunidades(m, [0.75], seed)` tomaba `k = len(dens) = 1` ⟹ `h = m` ⟹
   `P[0:m,0:m] = 0.75`: **el host llamado `2com` era un `G(m,0.75)` HOMOGÉNEO**, sin dos
   comunidades. Verificado (densidades medidas `0.749/0.748/0.752` en los tres bloques).
   ⟹ la fila `2com` de `R1_deloc_cuantificada` §5 midió el host equivocado. **Corregido**
   (`k = max(2, len(dens))`; verificado `0.749 / 0.498 / 0.502`).
2. **Y el `2com` BIEN construido no está en la clase, con certificado**: su bloque denso
   (`n = m/2`, `p = ¾`) tiene `ω ≈ 2\ln n/\ln(4/3) ≈ 43` por primer momento a `m = 1024`;
   **testigo CP-SAT: clique de 26, verificado a mano (0 no-aristas), contra el cap
   `2,5·log₂1024 = 25`** ⟹ FUERA de clase.

**Y el cierre cuantitativo**: con `p_in` DENTRO del cap de densidad de la clase
(`2^{−2/C} = 0,574` a `C = 2,5`), la modularidad da
`κ = λ_max/m = 0,044 / 0,031 / 0,024` a `m = 512/1024/2048` — **muy por debajo del
umbral de escape `0,237`** (Lema E3), y decreciendo con `m`.

```
⟹ NO hay contraejemplo conocido a B_spec global DENTRO de la clase.
⟹ la cadena de casi-gemelos vuelve a colgar de UNA hipótesis (B_spec, Medida no
   Probada) en lugar de TRES (defl + deslocalización + p₀).
⟹ la DEFLACIÓN y la «hipótesis de deslocalización» pierden su motivación: quedan como
   robustez, no como necesidad.
```

⚠ Con precisión: esto **no prueba** `B_spec` en clase — dice que la refutación del 19/08
no vale y que su mecanismo (comunidades) está capeado por la propia clase. El estado es
**mejor** de lo que el repo creía, y por la razón que `R1_deloc` §3 ya había medido
(`κ_max = 0,074 < 0,237`) sin conectarlo con el contraejemplo.

### (b) ⚠⚠ B2 y «(ND-w) es EL hueco» están DOMINADOS por literatura que el repo ya citaba

KSSS §4.1 (Def. 4.3 + Lema 4.4, que es Kwan–Sudakov sobre la *diversity* de
Bukh–Sudakov): todo `C`-Ramsey contiene un inducido de orden **lineal** que es
`(δ,ρ,1/5)`-rich ⟹ `min(deg, m−1−deg) ≥ ρm` salvo `m^{1/5}` vértices. Eso **domina el
Lema 2 del repo en los dos parámetros** (umbral lineal contra `δm/log m`; excepciones
subpolinomiales contra `Θ(m)`). Peor: **iterando el lema `w` veces se obtiene un
`w`-conjunto con las `2^w` clases de patrón de tamaño `Ω_C(m)`** — que es exactamente
`(ND-w)`, lo que el repo declara ABIERTO y `MAPA.md` llama «EL frente». Y pasar a un
inducido lineal es gratis en R1 (`F` monótona; un inducido de tamaño `αn` de un
`C`-Ramsey es `(C/α)`-Ramsey).
⟹ **`(ND-w)` en su forma de TAMAÑO de clases probablemente ya está resuelto.** Lo que
queda abierto es la versión **cuantitativa** (anti-concentración conjunta de `w` grados =
los arcos de orden `w` = `(LOW-W)`/`(M4-j3)`), que es otra cosa. ⚠ Hay que leer §4.1
completa de KSSS antes de tocar el mapa: el repo leyó §1, §10 y §13.

### (c) ⚠⚠ El WLOG C-Ramsey tiene un cap potencial en `C` — el mismo género que capeó a (RAM)

#82 pide `F ≥ K log n` para todo `K`, así que la dicotomía entrega la hipótesis **con la
constante del blanco**: hace falta «`K`-Ramsey ⟹ `F ≥ K log n`» para `K → ∞`. Y en este
corpus las constantes **degradan con `C`**: `R1_deloc` §3 mide `κ_max = 0 / 0,074 /
0,130` a `C = 2,0 / 2,5 / 3,0` contra el escape `0,237` ⟹ por extrapolación de su propia
tabla el argumento de deslocalización se vacía en `C ≈ 3,5–4`; y `q̄₀(C) → 0` en la
ventana de densidad. Casi toda la evidencia del corpus está tomada a `C = 2` ó `2,5`.
⟹ **el pitch «R1 no capea nada» necesita el cuantificador explícito**, y hay que marcar
qué piezas degradan con `C` (y hasta qué `C₀` valen). No es fatal —la arquitectura no
tiene un techo demostrado como (RAM)— pero deja de ser gratis.

## 2. Los otros bloqueantes (paper B, por bloque)

```
B3 + Cor.2   FALSO como identificación: los gemelos ADYACENTES (cerrados) rompen la
             equivalencia (contraejemplo m=5 ejecutado). El arreglo es el PREORDEN
             VICINAL clásico (u ≼ v ⟺ N(u)∖{v} ⊆ N(v)∖{u}), cuyas cadenas inducen
             grafos THRESHOLD (split ⟹ |C| ≤ 2·hom): la conclusión sobrevive con factor
             2, pero el enunciado y la prueba hay que rehacerlos — y NADA de eso es
             nuestro (Chvátal–Hammer, Mahadev–Peled).
B3 cuantit.  «anticadena ≥ m/hom» no está probado: Mirsky sobre un PREORDEN no aplica;
             el argumento da m/(2·hom²).
B5           el «⟺» de la degeneración vale SÓLO a y=3 (nivel two-graph); a y general
             (lo que usa el Lema 10) no está probado como equivalencia.
B5'          la aplicación de KSSS Lemma 10.1 NO cumple su hipótesis (pide rank ≤ r en
             TODOS los bloques de una partición en partes iguales con n^δ/2 ≤ m ≤ 2n^δ;
             la familia degenerada no es rank-2 en ese sentido — verificado).
B7           la «salvedad de siempre» del centrado produce una desigualdad FALSA: la
             cadena |Σ'ρ³| ≤ Σ'ρ² ≤ σ_max² usa |ρ| ≤ 1 y ‖M‖_F² = m² de la matriz ±1
             CRUDA; sustituir σ_max por el del objeto centrado no es válido.
B8           el «⟺» es FALSO en clase, con contraejemplo medido: (M4-j3) vale y el
             blanco reducido falla (los dos lados piden balance de densidad con fuerzas
             distintas).
B10          falta un condicional, y es el que ata: la ventana FUERTE de densidad. Y el
             paso determinista no está escrito en la convención de producto — el código
             lo vuelve tautología.
B11          publica como «techo de la ventana operativa» lo que es sólo el cruce del
             piso L² de Fourier — arquitectura que el propio paper entierra en B13. Y
             las dos notas que lo sustentan difieren 26 % en la constante (1,65 vs 1,32).
B12          enunciado falso como está (un C-Ramsey tiene inducidos de densidad 0: sus
             independientes); y el teorema de Liu está mal transcripto (su rango k ≤
             n/(3C) con C=0,01 daría k ≤ 33n: vacuo).
A1           NO puede «reemplazar el ingrediente (A)»: el consumidor (switching) pide un
             CONTEO y la arquitectura entrega una EXISTENCIA.
A2           «espacio de probabilidad idéntico» es FALSO en las dos coordenadas (KSSS es
             p-binomial con p constante; su único teorema de tamaño fijo es el 1.5, sin
             cota inferior). Y la CORRESPONDENCIA #2 de la tabla es FALSA — refutada por
             nuestra propia nota del mismo día (`KSSS_s10`: 10.1 es la dirección
             OPUESTA a B_spec).
mult2        fuera de clase exactamente en el tamaño donde se toma la decisión del
             empalme (m=4096).
```

## 3. Veredicto y plan

**El paper B no se publica.** No es cuestión de pulir: el marco (B2/B3/B5) hay que
reescribirlo sobre literatura clásica y sobre KSSS §4.1, el pitch necesita el
cuantificador en `C`, y varias piezas de la tabla del contrato son falsas como estaban
escritas. Lo que **sí** sobrevive y es publicable en algún formato: la dualidad de
momentos con su descomposición (B7 con la parte matricial reescrita), la reducción de
`(M4-j3)` a un enunciado F₂ de un lado (B8 con el `⟺` degradado a `⟸`), los lemas E1/E2,
los entierros con certificado (B13, que el gate no tumbó), y el hecho medido de que el
2º momento es ciego a los adversariales de `j=3`.

**Orden de trabajo propuesto:**
1. Propagar las tres correcciones del §1 a `CLAUDE.md`, `MAPA.md`, `R1_INDICE` y las
   notas fuente. ⚠⚠ **Al escribir esto puse «(hecho en este commit)» y era FALSO**: el commit
   `c22818d` tocó sólo `CLAUDE.md`, `MAPA.md`, `codigo/R1_deloc.py` y la nota de `B_spec` —
   `R1_INDICE` y las otras nueve notas fuente quedaron afirmando conclusiones retiradas, y lo
   detectó la relectura del repo (no yo). **Propagado de verdad el 21/08 más tarde**: 19 notas
   con aviso al inicio. La lección es la del propio repo, cometida en el documento que la
   enuncia: *una corrección no está hecha hasta que llega a los documentos que se leen*, y
   escribir «hecho» no la hace.
2. Leer KSSS §4.1 completa y decidir qué queda de `(ND-w)`.
3. Recién entonces re-planear B — probablemente mucho más chico y sobre otro eje.

⚠ El paper A **no está afectado**: su gate fue independiente, no usa `B_spec`, ni
`(ND-w)`, ni la arquitectura de bloques, ni `2com`.
