# Frente B (adversario) — INFORME

Procedencia: frente B de la factory 2026-11-11, Claude (claude-fable-5-2), 2026-11-11.
**Sin gate.** Una sola sesión, sin revisión independiente. Etiquetas por enunciado:
Probado (prueba escrita acá) / Reducción / Condicional / Medido / Abierto.
Código y logs: `codigo/factory_2026-11-11/B/`. #82 sigue abierto.

## 0. Veredicto

**EST no está muerta; queda REFORMULADA.** Tres cosas:

1. **Tal como está escrita no alcanza para la cadena**: el descenso (2) no controla el spread, y el
   potencial de C3 (`log|H| − (1−a)·log spr`) puede reiniciarse en cada descenso. Hay que agregar
   `spr(G) ≤ κ(L)·spr(H)` (automático cuando `spr(H) ≥ |H|/κ(L)`, que es el caso de todas las
   familias del repo). Enunciado corregido **EST\*** en §1.4.
2. **EST\* es exactamente «halving en hosts λ-homogéneos»** (los que no tienen inducido grande con
   `F` una fracción menor). Los casi-extremales son homogéneos ⟹ el núcleo de EST\* es el halving
   en casi-extremales; lo demás es contabilidad. No es trivial ni vacía (§1.1–1.2).
3. **Ninguna construcción del repo ni sus perturbaciones la mata**: toda resistencia conocida viene
   de repetición modular, y la repetición fuerza el descenso (Lemas R y P, §2–3), incluso tras
   perturbar `H_r(G)` con cualquier grafo de grado `n^{o(1)}` (lo vuelve primo, no borra el descenso).
   Para matarla bajo ¬#82 hacen falta **dos hipótesis extra que ¬#82 no da** (HOM-∞ y AM, §3.1).
   Una refutación incondicional de EST\* refutaría #82 (§1.2).

## 1. (a) Trivialización y forma correcta

Notación: `f(n)=min F`, `c₀` con `f(n) ≥ c₀ ln n` (Ramsey), `λ(H)=F(H)/ln|H|`,
`a_L=log₂(1+ε(L))`. Bajo ¬#82, `C* = liminf f(n)/ln n < ∞`.

### 1.1 (2) no vale «por razón tonta» — **Probado**

**Prop. 1 (los casi-extremales no descienden).** Sea `H` de orden `m` con `F(H) ≤ (1+δ)f(m)`.
Para todo inducido `G` con `|G| ≥ m'`: `F(G) ≥ f(m')`. Luego si
`f(m/p)/f(m) > (1+δ)/λ₀`, **no existe** descenso `(λ₀,p)`.
Prueba: `F(G) ≥ f(|G|) ≥ f(m/p)` por monotonía de `f` (borrar un vértice no sube `F`). ∎

Bajo ¬#82, tomando `m=n_j` con `f(n_j) ≤ (C*+δ) ln n_j`: `f(m/p) ≥ (C*−δ)(ln m − ln p)` para `m`
grande, cociente `→ (C*−δ)/(C*+δ)`. ⟹ para todo `λ₀>1` fijo, y aun con `p = m^{η}` (η chico),
los hosts casi-extremales **no tienen descenso** y EST exige ahí el halving (1). Ni «cualquier
mitad» ni Ramsey dan (2): `F(G) ≤ F(H)` es lo único gratis.

También: (2) es **imposible** si `F(H) < λ₀·c₀·ln(|H|/p)` (piso de Ramsey), en particular en toda
clase `L < λ₀c₀`.

### 1.2 EST no es vacuamente falsa; refutarla sin condiciones refuta #82 — **Probado (lógica)**

Si #82 vale, la clase `F ≤ L ln m` es vacía desde algún orden y EST vale vacuamente. ⟹ toda
familia que refute EST es, o bien condicional a ¬#82, o bien un contraejemplo a #82. El criterio de
corte de FACTORY §2 («incondicional o bajo ¬#82») sólo puede cumplirse en su rama condicional.
En `H_r(G)` vale (2) con `λ₀=2r`, `p=4r ≤ 2L/c₀` (§2), así que tampoco es vacuamente falsa bajo ¬#82.

### 1.3 `F` contra `F`, no `λ` contra `λ` — **Probado / Reducción**

Con `p=p(L)` y `|H|→∞`, `ln|G| = ln|H| − O_L(1)`: las dos versiones difieren en `1+o(1)` y son
equivalentes cambiando `λ₀` por `λ₀(1±o(1))`. La que sirve para la cadena es **`F` contra `F`**:
`F` es monótona por inducidos (los halvings no la suben), está acotada abajo por `c₀ ln|H|`, y por
tanto cuenta los descensos: `#descensos ≤ log_{λ₀}(F(G₀)/F(H_final)) ≤ log_{λ₀}(K ln n/(c₀ ln M))`.
`λ` en cambio SUBE en cada halving (factor `ln|H|/ln|S|`) y no sirve de potencial.
La comparación debe ser contra `F(H)` real, no contra la cota de clase `L ln|H|` (con esta última
`G=H` trivializa (2) en todo host con `λ(H) ≤ L/λ₀`). FACTORY ya lo escribe bien.

### 1.4 El hueco: (2) no controla el spread — **Reducción (la cuenta no cierra sin esto)**

El invariante de la cadena de C3 §3 con `θ=½` es `Ψ(H)=ln|H| − (1−a_L)·ln max(spr H,1)`:
un halving con retención `(1+ε)/2` no lo baja (`ρ·2^{1−a}=1`), `Ψ(G₀) ≥ a ln n`, y al terminar
`ln M ≥ Ψ`. Un descenso (2) cuesta `ln p(L)` en `ln|H|`, **pero el spread no es monótono por
inducidos**: `spr(G)` puede valer hasta `|G|−1` aunque `spr(H)` sea chico. En ese caso
`Ψ(G)` cae a `a·ln|G|`: el exponente se **multiplica** (`n^{a} → n^{a²}`) en vez de perder `O_L(1)`.
Con `D` descensos el tamaño garantizado es `n^{a^{D+1}}`, y la salida de clase pide
`L·a_L^{D+1} > K` con `D ≈ log_{λ₀}(L/c₀)`: sólo cierra si `a_L > 1/λ₀` (ε constante grande),
no con `ε(L)→0`. La afirmación de FACTORY §2 «costo total `O_L(1)`» necesita la hipótesis extra.

**EST\* (enunciado corregido).** Existen `λ₀>1` y funciones `ε(L)>0`, `p(L)`, `κ(L)`, con
`L·log₂(1+ε(L))` no acotado, tales que todo `H` con `|H| ≥ m₀(L)`, `F(H) ≤ L ln|H|`, `spr(H)>1` cumple:
1. **(halving)** hay `S`, `|S| ≥ (1+ε(L))|H|/2`, `spr(H[S]) ≤ spr(H)/2`; o
2. **(descenso\*)** hay `G` inducido con `|G| ≥ |H|/p(L)`, `F(G) ≤ F(H)/λ₀` **y
   `spr(G) ≤ κ(L)·spr(H)`**. (Forma general: `Ψ(G) ≥ Ψ(H) − c(L)`.)

Si `spr(H) ≥ |H|/κ(L)` la condición nueva es automática (`spr(G) < |G| ≤ |H|`); sólo pesa en hosts
de spread sublineal. Contabilidad (bosquejo; la escritura completa es del frente C): fijar `L` con
`L·a_L > K`; halving conserva `Ψ`; descenso\* cuesta `c(L)=ln p+(1−a)ln κ`; `D=O_{L,K}(1)`;
`ln|H_i| ≥ a_L ln n − D·c(L)`; halvings totales `≤ log₂ n + D log₂ κ`. Salida de clase:
`F(G₀) ≥ F(H) > L ln|H| ≥ L a_L ln n − O(1) > K ln n`. Terminal: Q. ⟹ **EST\* ∧ Q ⟹ #82**.

Relajación que el defensor puede pedir gratis: `|G| ≥ |H|^{1−η(L)}` con `η(L)·D(L) ≤ a_L/2`
(descenso polinomial); la Prop. 1 sigue bloqueando el descenso en casi-extremales.

## 2. Qué dice EST\*: halving en hosts homogéneos

**Def.** `H` es `(λ₀,p)`-**homogéneo** si todo inducido `G` con `|G| ≥ |H|/p` tiene
`F(G) > F(H)/λ₀`. Tautológicamente, **EST\* ⟺ «todo host homogéneo de clase `L` (o sin descenso
con spread controlado) admite halving con `ε(L)`»**. Casi-extremales ⟹ homogéneos (Prop. 1).

**Lema R (repetición ⟹ descenso) — Probado.** Si `H` contiene dos conjuntos disjuntos `A,B`,
completamente unidos o completamente no adyacentes, con `H[A] ≅ H[B] ≅ G`, entonces
`F(H) ≥ 2F(G)`. Con `k` copias, `F(H) ≥ kF(G)`.
Prueba: si `U` es `d`-regular máximo en `G`, las copias dan un `d`-regular (no adyacentes) o
`(d+|U|)`-regular (unidas) de orden `2|U|`. ∎
⟹ `G` es descenso con `λ₀=2` (o `k`) siempre que `|G| ≥ |H|/p(L)`.

Verificación de EST\* en las familias-obstrucción del repo (**Probado** con Lema R; la retención
es la de las notas citadas, no se rehízo salvo `H_r`):

| Host | retención | descenso | `λ₀` | `p` | spread |
|---|---|---|---|---|---|
| `H_r(G)` | `≤ ½+1/r` | `G` (un módulo) | `2r` (dos puntas `= 2rG`) | `4r ≤ 2L/c₀` | `spr(G) ≤ n ≤ spr(H)` |
| `Q_t[G]` | `< ½+(2+σ₂)/t` | `G` | `t` (bajos `I_t[G] = tG`) | `2t` | idem |
| `Q4[R_r[G]]` | `→7/12` | `R_r[G]` (un módulo de `Q4`) | `4` (bajos `= 4·R_r[G]`) | `8` | idem |
| `J⊔(J∨J)`, `(J∨J)⊔kJ`, `kG` | (hay halving) | `J`, `G` | `2`, `k` | `3`, `k+2`, `k` | idem |

(`Q_t` con `2t` vértices: altos `K_t`, bajos `I_t`.) En todas `p(L)=O(L)` porque `F(H) ≥ r·c₀ ln n` obliga `r ≤ L/c₀·(1+o(1))`.
`G⊔Ḡ` y el complemento no multiplican `F` por Lema R, pero tampoco tienen cota de retención.

## 3. (b) Intentos de matar EST\*

Para refutar hace falta, para cada `λ₀>1`, `p`, `κ`: hosts **homogéneos** de clase `L→∞` con exceso
de halving `ε ≤ c/L`. El único mecanismo de resistencia probado en el repo es modular.

### 3.1 Módulos distintos: `H_r` heterogéneo

`H = P4[G_1⊔…⊔G_r, G_{r+1}∨…∨G_{2r}, G_{2r+1}∨…∨G_{3r}, G_{3r+1}⊔…⊔G_{4r}]`, `4r` grafos
**arbitrarios y distintos** de orden `n`, `N=rn`.

**Lema H-het (Probado + fuerza bruta).** Toda `S` admisible (`spr(H[S]) ≤ D=⌊spr(H)/2⌋`) cumple
`|S| ≤ 2N+4n−4`; retención `≤ ½+1/r−1/N`, uniforme en los `4r` módulos.
Prueba. Grado de punta `∈[N, N+n−1]`, de centro `∈[3N−n, 3N−1]` ⟹ `spr(H) ≤ 2N−1`, `D ≤ N−1`.
Sean `a₁,b₁,b₂,a₂` los tamaños de `S` en las partes. En `H[S]`: un vértice de la punta 1 tiene grado
`≤ n−1+b₁`; uno del centro 1 tiene grado `≥ b₁−n+a₁+b₂` (su módulo aporta `≤ n` al total `b₁`).
Si ambas partes están activas, `a₁+b₂ ≤ D+2n−1`; simétricamente `a₂+b₁ ≤ D+2n−1`. Con las cuatro
activas, `|S| ≤ 2D+4n−2 ≤ 2N+4n−4`. Con tres o menos activas la misma comparación acota dos de
los sumandos por `D+2n−1` y el tercero por `N`: `|S| ≤ 2N+2n−2`; dos partes no adyacentes: `≤ 2N`. ∎
Sólo usa «grado interno `∈[0,n−1]`» y el tamaño del módulo: por eso tolera módulos distintos.
Fuerza bruta propia (`B_hetero_Hr.jl`, todo `S`): `(r,n)=(2,2)` las 256 asignaciones, máx 12 = cota;
`(3,2)` las 4096, máx **16 = cota** (ajustada; el caso homogéneo daba 14); `(2,3)` 40 muestras,
máx 18 ≤ 20; `(4,2)` 4 muestras, máx 18 ≤ 20. **0 violaciones.**

**Cuánto vale `F`.** `F(H) ≤ Σ_i F(G_i)`. Piso de Ramsey (**Probado**): las dos puntas son `2r`
módulos no adyacentes; cada uno tiene homogéneo de tamaño `k=⌈½log₂n⌉`, `≥ r` del mismo tipo;
cliques de tamaño exacto `k` o independientes se unen en un regular ⟹ `F(H) ≥ r·½log₂ n`.
Luego `λ(H) ≥ 0,72·r(1−o(1))` y `p=4r ≤ 5,6·L`.

**Condición de muerte.** Con `ε ≤ 2/r`, `L·ε` acotado pide `F(H) ≤ κ·r·ln n`; y sin descenso pide
`F(G_i) > F(H)/λ₀` para todo módulo (cada módulo es un inducido de tamaño `|H|/4r`). O sea:
- **(HOM-∞)** existen grafos homogéneos de `λ` arbitrariamente grande (`λ(G_i) ≈ κ r/λ₀ → ∞`); y
- **(AM, anti-multiplicación)** `4r ≈ λ` de ellos, del mismo orden, con
  `F(H_het) ≤ λ₀·min_i F(G_i)`: los perfiles `d ↦ F_d(G_i)` (y sus co-perfiles en los joins) deben
  ser casi incompatibles, porque `F(⊔G_i)=max_d Σ_i F_d(G_i)`.

Ninguna sale de ¬#82: de ¬#82 sólo se conocen los `G_j` (λ acotado por `C`), y **toda construcción
con módulos grandes tomados de una clase `C` fija tiene descenso al módulo** apenas
`F(H) ≥ λ₀·C ln n`, cosa que el piso de Ramsey fuerza para `r ≥ 1,39·λ₀·C`. **Abierto**, no refutación.

Dos cuentas que acotan el testigo:
- *El mecanismo existe fuera de la clase* (**Probado**, trivial): `F(K_n ⊔ I_n)=n+1` con `F=n` en
  cada sumando; perfiles `(1,2,…,n)` y `(n,0,…,0)`.
- *Separar por densidad no alcanza* (**Heurística**, no probado): si los regulares grandes del
  módulo `i` tienen densidad `≈ q_i`, entonces `F_d(G_i) ≈ d/q_i` y a grado común
  `Σ_i F_d ≈ F·Σ_i q_min/q_i`. Densidades admisibles `q_i ∈ [c/λ, 1−c/λ]` (si no, `α` u `ω` sacan de
  clase) dan a lo sumo `O(ln λ/δ)` escalas separadas por `(1+δ)` y suma `≈ F/δ`: con `r` módulos,
  `F(H) ≳ (r/ln λ)·F`, descenso con `λ₀ ≈ r/ln λ → ∞`. AM necesita incompatibilidad de orden
  superior al primero.
- *Medido (`B_censo_perfiles.jl`, exhaustivo etiquetado `n ≤ 7`)*:
  `min F(G_1⊔…⊔G_k)/min_i F(G_i)` sobre k-uplas de grafos con `F ≤ f(n)+1`:

  | `n` | `f(n)` | k=2 | k=3 | k=4 |
  |---|---|---|---|---|
  | 4 | 2 | 1,667 | 2,333 | 3,0 |
  | 5 | 3 | 1,5 | 2,0 | 2,5 |
  | 6 | 3 | 1,5 | 2,0 | 2,5 |
  | 7 | 4 | 1,4 | 1,8 | 2,2 |

  Crece `≈ 0,4–0,5` por módulo: a estos tamaños **hay** multiplicación. ⚠ Pero `F ≈ hom+1` para
  `n ≤ 7`, así que el incremento coincide con el piso de Ramsey y **no separa** «multiplica `F`» de
  «multiplica sólo `hom`» (que es compatible con AM). Sin restricción de `F` el mínimo es
  `(n+1)/n` (`K_n ⊔ I_n`). No es evidencia asintótica.

### 3.2 Perturbar `H_r(G)` (volverlo primo, romper módulos) — **Probado: no borra el descenso**

**Lema P.** Sea `H` con `2r` módulos-copia de `G` (orden `n`) dos a dos no adyacentes (las puntas de
`H_r(G)`), y `H' = H Δ P` con `P` cualquier grafo sobre `V(H)` de grado máximo `k`. Si
`n/(2rk+1) ≥ 4r·F(G)³`, entonces
1. `F(H') ≥ 2r·f(⌊n/(4rk+2)⌋)`;
2. hay `W ⊆ V(G)`, `|W| ≥ n/(2rk+1)`, con `H'[φ₁(W)] ≅ G[W]`, y por tanto `F ≤ F(G)`.

Prueba. Proyectar `P` sobre `V(G)`: `v ~_Π w` (`v≠w`) si alguna copia de `v` es `P`-adyacente a
alguna copia de `w`. `Δ(Π) ≤ 2rk` ⟹ hay `W` independiente en `Π` con `|W| ≥ n/(2rk+1)`; (2) sale
porque `P` no toca pares dentro de `φ₁(W)`. En `G[W]` extraer vorazmente regulares máximos
disjuntos mientras quede la mitad de `W`: son `≥ |W|/(2F)` conjuntos, cada uno de tamaño
`≥ f(|W|/2)`; hay `≤ F²` pares (tamaño, grado) ⟹ `≥ |W|/(2F³) ≥ 2r` disjuntos con el mismo
`(u,d)`. Poner el `i`-ésimo en la copia `i`: los pares entre copias distintas proyectan a pares de
vértices distintos de `W`, sin arista de `P`; dentro de cada copia tampoco. El inducido en `H'` es
el de `H`: `2r` copias no adyacentes de `d`-regulares de orden `u`. ∎

Consecuencia: con `G` casi-extremal, `F(H')/F(G[W]) ≥ 2r(1−o(1))` para toda perturbación de grado
`k = n^{o(1)}`; en general `≥ 1,44·r/C`. La perturbación sólo mueve grados `O(k)`, así que el Lema
H-het sigue dando resistencia, y **el host primo perturbado también cumple (2\*)** con
`p ≤ 4r(2rk+1)`. La multiplicación de `F` la cargan conjuntos de tamaño `O(log n)`, invisibles a
una perturbación rala. La laguna «inducidos de primos» de la consulta 10/10 **no** es una laguna de
EST\*: el descenso es hereditario, la primalidad no lo afecta.

### 3.3 Cruces no modulares — **Probado (cota) / Abierto**

Con cruce no modular se pierde el único control de `F`. Caso mínimo: `G □ K₂` (dos copias más
emparejamiento `v⁰v¹`). Si `U` es regular en `G□K₂`, cada capa induce en `G` un subgrafo de spread
`≤ 1` ⟹ `F(G□K₂) ≤ 2·F^{≤1}(G)`, con `F^{≤1}` = máximo inducido de spread `≤ 1`. Es un objeto de
**endgame**: bajo Q con `h(m)=m^γ`, `F^{≤1}(G) ≤ (C ln n)^{1/γ}`, polilogarítmico, y el host puede
salir de toda clase `L` (y entonces no es testigo); sólo `γ=1` lo mantendría adentro. Lo mismo para
doble cubierta y tensor: no hay cota `F(H) ≤ c·F(G)` sin un insumo tipo Q. Cruce de Walsh a nivel
de vértices: igual, ningún control de `F`. **No hay testigo por esta vía sin controlar `F^{≤k}`.**

### 3.4 Cociente externo grande (`R[G]`, `G_i[G_j]`) — **Probado: desciende**

`F(R[G]) ≥ F(R)·F(G) ≥ 2F(G)` para `|R| ≥ 2` (regular en `R`, mismo regular en cada módulo), y
`G` es inducido de tamaño `|H|/|R|`. Con `|R|=t(L)` fijo, `p(L)=t` y `λ₀=2`: descenso. Con
`t→∞` junto con `n`, `F` sale de clase salvo que `R` mismo sea F-chico, y entonces `R` (un vértice
por módulo) es el inducido candidato. Profundidad de sustitución no acotada multiplica `F` y sólo
suma en `ln`: fuera de clase (coincide con la cota de ancho modular del 07/10).

## 4. (c) ¿EST ya equivale a #82?

- `#82 ⟹ EST*` (vacía) y `#82 ⟹ Q`; `EST* ∧ Q ⟹ #82` (§1.4). ⟹ **`EST* ∧ Q ⟺ #82`**, trivial
  en la vuelta. **Reducción.**
- `P_L[θ=½]` con `L a_L` no acotado `⟹ EST*` (nunca usa (2)). `P_L` solo ya es `⟺ #82`
  (consulta 10/10). **EST\* sola: no se sabe.** `EST* ⟹ #82` sin Q equivale a que, bajo ¬#82,
  existan hosts homogéneos resistentes con `L→∞`, es decir a (HOM-∞)+(AM) o al testigo T2 de §5.
  Con lo conocido, el mundo «¬#82 ∧ EST\* ∧ ¬Q» no se excluye. **Abierto.**
- Valor: EST\* es estrictamente más débil que `P_L` frente a todo lo construido (sobrevive a `H_r`,
  que mata `P_L`), y **contiene** el problema duro: halving con `ε>0` en casi-extremales de spread
  `>1`. Si (HOM-∞) es falsa (todo host de `λ` grande desciende), EST\* se reduce a «halving con un
  `ε₀>0` fijo en hosts homogéneos de `λ ≤ L₀`», y `L·ε(L)→∞` es automático.
- Precisión cuantitativa (**Reducción**, mismo argumento de C3 §3): con `sup_L L·a_L = A` finito,
  `P_L ∧ Q` da `f(n) ≥ (A−o(1)) ln n`; `H_r` da, bajo ¬#82, `A ≤ 4r·log₂(1+2/r)·C* ≤ 11,6·C*`.
  Una tasa acotada mejora la constante, no cierra #82: por eso EST necesita la rama (2).

## 5. (d) Los tres testigos más peligrosos, para la ola 2

**T1 — `H_r` heterogéneo con anti-multiplicación.** `4r` módulos homogéneos de `λ ≈ κ r`,
`F(H_het) ≤ (1+η)·min F(G_i)`. Cuentas: retención `≤ ½+1/r` (Lema H-het, Probado); piso
`F ≥ 0,72 r ln n`; `L·ε ≤ 2λ(H)/r`. Falta: (i) regímenes con `F ≫ hom` (`n=16–40`, CP-SAT por
decisión): para módulos de `F` casi mínimo y distintos, medir el incremento
`F(G_1⊔…⊔G_k) − F(G_1⊔…⊔G_{k−1})` y decidir si escala con `F` (EST\* viva) o con `hom` (AM posible),
**estratificado por `n`**, con control `k` copias del mismo grafo; (ii) lo mismo para joins
(co-perfiles) y para el `P4` completo; (iii) un lema de «ancho de perfil» bajo F chico: cota
inferior de `F_d(G)` para `d` en un rango lineal en `F`. Prömel–Rödl sólo da `c(λ) ln n` con
`c(λ)→0`, insuficiente.

**T2 — casi-extremales en un mundo con `f` oscilante.** ¬#82 sólo da `liminf f/ln < ∞`; si
`limsup f(m)/ln m = ∞` (p. ej. `f` escalonada entre `n_j` y `n_{j+1}`), los extremales `E_m` en
órdenes con `f(m/p) ≥ f(m)/λ₀` son homogéneos (Prop. 1) con `λ→∞`, y EST\* les exige halving con
`L·ε(L)` no acotado: es `P_L` sobre extremales, sin vía de escape. Falta: censo exacto de los
minimizadores de `F` (frente D). Medido acá, exhaustivo etiquetado: la retención mínima de halving
entre hosts de spread `>1` **se alcanza en los minimizadores de `F`** en `n=4..7`
(`3/4, 4/5, 4/6, 4/7`; a `n=7` sólo los de `F=4=f(7)` bajan a `4/7`; `F=5` da `5/7`, `F=6` da `6/7`).
⚠ `4/7 > ½` y cuatro tamaños: orientativo. Lo que decide es si en `n=8–10` la retención de los
minimizadores sigue pegada a `½+Θ(1/n)` o se despega.

**T3 — cruce por emparejamiento / doble cubierta sobre `H_r`.** Único candidato no modular con
cota escrita: `F ≤ 2F^{≤1}`. Mata sólo si `F^{≤1}(G) = O(F(G))` en los `G_j`, que es una forma
fuerte de Q al revés. Falta: `F^{≤1}` exacto contra `F` en F-minimizadores chicos y, si
`F^{≤1}/F` crece, se entierra.

Descartados con prueba: perturbaciones de grado `n^{o(1)}` (Lema P), cocientes externos acotados o
grandes (§3.4), las 4 operaciones y `Q_t`, `H_r`, `Q4[R_r]` (Lema R).

## 6. Cómputo (local, Julia sin paquetes, 1 hilo, segundos)

- `B_hetero_Hr.jl r n [muestras] [seed]` — fuerza bruta sobre todo `S`; logs `hetero_*.log`.
- `B_censo_perfiles.jl n` — perfiles `F_d`, `f(n)`, halving óptimo exacto, razones de unión;
  logs `censo_4_6.log`, `censo_7.log`. Control: `f(n)` y retenciones mínimas a `n=4,5,6` coinciden
  con C3 §5 (`2,3,3`; `3/4, 4/5, 2/3`).
- Sin corridas vivas al cierre. Lemas R, P, H-het y Prop. 1 son pruebas escritas de una sesión.
