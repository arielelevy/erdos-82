# La iteración host → ensemble: el árbol original, sus gates y la reparación por raíces

> **Actualización 04/09 posterior a §11:** ver `iteracion_raices_2026-09-04.md`.
> La segunda CS se puede evitar: el error es `sqrt(e_bar) F(sqrt(Kw^2))` y la
> inducción usa `a(w)=Kw`, `c(w)=sqrt(Kw^2)`. Lema por filas uniforme a toda
> profundidad probado; transporte al `J0` real abierto. La prueba candidata
> de `torre_filas_2026-09-04.md` da `X_3>=1,048112` en la torre y
> `X_7>=0,986826` en la cadena M, con `J0` vacío y en subsucesiones explícitas.
> No pasó gate independiente. Las observaciones de dominancia por el tope de
> abajo describen **el rango finito medido**, no un teorema asintótico.

> **Qué es esto (03/09 noche).** Es la pieza que el gate del Lema Agregado dejó como «Esquema»
> (`lema_agregado_Hinf_2026-09-03.md` §8.2): el término principal del lema de un nivel es el
> modelo producto sobre las `(k−1)`-sub-cores **del host**, no el ensemble, y para llegar a
> T-ens hay que iterar. Acá la iteración queda **escrita** y con su condición de cierre
> reducida a **cantidades del modelo producto puro** (sin `m`, sin host), que se calculan
> exactas por programación dinámica.
>
> ⚠⚠ **Leer §8, §9 y §10 primero: la nota fue gateada dos veces (04/09) y los dos gates
> encontraron 3 BLOQUEANTES entre los dos — y §11 (posterior) **resuelve el primero en su
> forma**: el peor `J₀` tiene fórmula cerrada `x_max/k = (ℓ+2)/k` (celda de completación única),
> y la zona de falla se encoge a `w₀/k > 0,9529 − 2,19/k`. ⛔⛔ **ESA INFERENCIA ESTÁ RETRACTADA
> (05/09): medía el objeto equivocado; con el `J₀` condicionado la falla es genérica y aparece en
> `w₀/k = 0,50`. Ver §11.** La maquinaria (Lema A, Teoremas B y C) sobrevive y
> el instrumento quedó verificado por fuerza bruta independiente, pero **la cota NO está
> entregada**: falla el paso base con el `J₀` real de la celda, y el asintótico del árbol quedó
> abierto con la torre por encima del tope. Lo de abajo es la versión original, con las
> correcciones aplicadas en el texto y el saldo en §8–§10.
>
> Tres resultados:
> 1. **Teorema B (identidad, Probado).** `|par_host − par^𝒫| ≤ 4 Σ_ℓ √(ē_ℓ · R_ℓ^host)`, con
>    `R_ℓ^host` cocientes de segundo momento de las sub-cores del host de nivel `ℓ`. Todo host,
>    sin hipótesis inductiva, salvo `√(ē R^host) ≤ ½` por nivel (constante 4 y esa hipótesis:
>    correcciones del gate A).
> 2. **Teorema C (cierre, Probado módulo las constantes de §5).** Si para todo nodo `w` del
>    árbol binario de pesos `√(ē_ℓ R_w^𝒫) ≤ m^{−δ}`, todas las sumas del host son las del
>    producto a `1 ± O(k m^{−δ})` y `par_host = par^𝒫 ± 5 Σ_ℓ √(ē_ℓ R_ℓ^𝒫)`.
> 3. **Los cocientes `R^𝒫` (Medido exacto, DP validado exhaustivo a `k = 5`, `0/21`, y por fuerza bruta independiente a `k = 6`).** Para
>    `k ≤ 20` el peor nodo del árbol es el tope (`ℓ = k−1`, `R = 1/⟨μ⟩`), la torre de cuadrados
>    iterados **no explota**, y la suma sobre niveles es `1,6×` el tope. Con el tope
>    (`(1+κ(½))/2 = 0,7925`, probado en el producto) el cierre es `c < 0,63` y el exponente
>    `−0,086+η` en `c = 0,52`. ⚠ Los nodos `d = 2..4` de la torre suben con `k` y la brecha con
>    el tope se achica (`0,090` a `k = 16`, `0,027` a `k = 20`): si lo cruzan, el cierre baja.
>    Con estos `k` no se decide (§5.2).
>
> **⚠ Lo que esto NO es.** El punto 3 es exacto para `k ≤ 14` (`k ≤ 18` corriendo) en el modelo
> producto; el enunciado asintótico «para todo `k`» de los cocientes del árbol es **Cuenta**, no
> Probado (§6). Y el `η` de (H∞) tiene que ser `< 0,039` para que el error quede DEBAJO de la
> vara, no `< 0,08` (`lema_masa_admisible_2026-09-03.md` §4). La vara del lado host no sube de
> etiqueta hasta el gate.
>
> Código: `codigo/iteracion_mw_producto.jl` (DP; `--validar`, `--arbol`, `--noab`), logs en
> `codigo/resultados_funsearch/iteracion_mw/`. Test en hosts (agente, en curso):
> `codigo/test_iteracion_host.py` → `documentos/test_iteracion_host_2026-09-03.md`.

---

## 1. Setup: niveles, tipos, estados, pesos

Celda `(a, b, J₀)`, `|J₀| = w₀`, conjunto de vértices libres `Ω`, `m_Ω := |Ω|`. Rebanada fija
`(q, p_a, p_b)`: un `k`-conjunto `F ⊇ J₀` es **compatible** sii `α := |N(a)∩F| = q − p_a`,
`β := |N(b)∩F| = q − p_b`, `D_u := deg_F(u) + A_au + A_bu ∈ {q, q+1}` para todo `u ∈ F`, y
`#{u : D_u = q} = q + 1 − p_a − p_b` (`compat_slice` literal de `gate_lema_agregado_g2.py`).

**Niveles.** `ℓ = w₀, …, k`; `T` con `J₀ ⊆ T ⊆ J₀ ∪ Ω`, `|T| = ℓ`. **Tipo** `τ(T)` := `G[T]` con las
anclas etiquetadas más los bits `A_au, A_bu`, `u ∈ T`. **Estado** `s(T)` := (conteo de vértices por
déficit `δ_u := q + 1 − deg_T(u) − A_au − A_bu`, `d_a := α − |N(a)∩T|`, `d_b`). El estado es
función del tipo.

**Modelo producto `𝒫`.** Densidades de columna `p_i := |N(i) ∩ Ω| / m_Ω`; un vértice nuevo `x`
tiene bits independientes `Bernoulli(p_i)` hacia cada `i ∈ S_T := T ∪ {a, b}`;
`μ̄_T(π) := Π_{i∈S_T} p_i^{(π_i)}`. Se arranca en el `J₀` REAL del host (nivel `w₀`, un solo
`T`), y se agregan vértices uno a uno. Bajo (H∞) a orden 2 las `p_i` están a
`½ m^{−1/4+η/2}` de la media `p̄ ∈ [½, 0,544]` (G3), así que `𝒫` es `G(k, p̄)` condicionado más
bits de anclas, con tilt `e^{O(k² m^{−1/4})} = 1 + o(1)`: **`𝒫` es la ley del core del ensemble
de T-ens**. Para el DP de §5 se toma `p ≡ ½` (⚠ el instrumento **no** implementa otro `p`: la fila
`p = 0,544` de la primera versión estaba retirada por el gate A).

**Masa descendiente y admisibilidad.** `M_ℓ(s) :=` probabilidad, en `𝒫`, de que `k − ℓ`
vértices frescos completen un `T` de estado `s` a un core compatible. `T` es **tipo-admisible**
sii `M_ℓ(s(T)) > 0` (un booleano del estado; no depende de las `p_i`). `𝒯*_ℓ :=` los `T`
tipo-admisibles de nivel `ℓ`. `Π*_T :=` patrones `π ∈ {0,1}^{S_T}` con `T ∪ {x}` tipo-admisible.

> **Monotonía.** `R ∈ 𝒯*_{ℓ+1}`, `x ∈ R ∖ J₀` ⟹ `R ∖ x ∈ 𝒯*_ℓ` y `π_x := A_x|_{S_{R∖x}} ∈ Π*_{R∖x}`.
> *Prueba*: `M_ℓ(R∖x) = Σ_π μ̄(π) M_{ℓ+1}(R∖x, π) ≥ μ̄(π_x) M_{ℓ+1}(R) > 0`. ∎

**Pesos.** Para una función `w ≥ 0` de los tipos del nivel `ℓ+1`, sus dos empujes al nivel `ℓ`:
```
   a_w(T) := Σ_{π∈Π*_T} μ̄_T(π) · w(T, π)          (primer momento)
   b_w(T) := Σ_{π∈Π*_T} μ̄_T(π) · w(T, π)²         (segundo momento)          ;  a_w, b_w ≤ 1 si w ≤ 1.
```
Cadena de primer momento: `M_k := 1_compat`, `M_ℓ := a_{M_{ℓ+1}}` (es la masa descendiente).
Segundo momento de la masa: `M2_ℓ := b_{M_{ℓ+1}}`. **Torre**: `v_0 := 1_compat`,
`v_{d+1} := b_{v_d}` (nivel `k−1−d`). **Árbol `𝒲`**: todos los pesos generados desde `1_compat`
(y desde `1_{𝒯*_ℓ}` en cada nivel) por composiciones de `a` y `b`. Sumas del host:
`F_ℓ(w) := Σ_{T∈𝒯*_ℓ} w(T)`; del producto: `F_ℓ^𝒫(w)`. Promedios `⟨w⟩_ℓ := F_ℓ(w)/F_ℓ(1)`.

**Cociente de un peso.** `R_w := ⟨b_w⟩_ℓ / ⟨a_w⟩_ℓ²` (nivel `ℓ`, host o producto según el
superíndice). Para `w = 1_compat`: `a = b = μ(Π*_T)` y `R = 1/⟨μ⟩_{k−1}` — el cociente del
lema de un nivel. Para `w = M_{ℓ+1}`: `R_ℓ := ⟨M2_ℓ⟩/⟨M_ℓ⟩²`.

## 2. Lema A — el paso, exacto — **Probado**

Sea `m_ℓ := m_Ω − ℓ` y, para `T ∈ 𝒯*_ℓ`, `N_T(π) := #{x ∈ Ω∖T : A_x|_{S_T} = π}`. Parseval en el
sub-host `Ω∖T` (`lema_agregado_Hinf` §2, exacto): `N_T(π) = m_ℓ μ̄_T(π)(1 + D_T(π))`,
`Σ_π μ̄_T D_T² = e(S_T) =: e_T`. (Las densidades de `Ω∖T` difieren de las de `Ω` en `O(ℓ/m)`;
el reemplazo cuesta `(1 + O(k²/m))` por patrón y se absorbe. (H∞) sobre `Ω∖T` sale de Paso 1
de la nota del lema con `η` mayor en `o(1)`: borrar `ℓ` filas mueve cada sesgo centrado en
`≤ γ^{s}·ℓ/|U| = m^{c·log₂γ − 1} = m^{−0,769}` con `γ = 1,36`, que sí es `≪ m^{−1/2}`. ⚠ La versión
anterior de esta línea usaba `2,1^s` y daba `m^{−0,444}`, auto-refutante — corregido por el gate A.)

> **Lema A.** Para toda `w` sobre los tipos del nivel `ℓ+1` con `|w| ≤ w̄`, `w̄ ≥ 0`:
> ```
>    (ℓ+1−w₀) · F_{ℓ+1}(w)  =  m_ℓ · [ F_ℓ(a_w) + E ],      |E| ≤ √(ē_ℓ) · √( F_ℓ(1) · F_ℓ(b_{w̄}) ) ,
> ```
> con `ē_ℓ := max_{T∈𝒯*_ℓ} e(S_T)`. Bajo (H∞) a orden `ℓ+4`: `ē_ℓ ≤ (4/ε) 2^{ℓ+2} m^{−1+2η}`.
>
> *Prueba.* Forma (DIR) (exacta en enteros, G1/G2 `174/174`): cada `R ∈ 𝒯*_{ℓ+1}` se cuenta
> `ℓ+1−w₀` veces como `(R∖x, π_x)`, y por monotonía `R∖x ∈ 𝒯*_ℓ`, `π_x ∈ Π*_{R∖x}`;
> recíprocamente `(T, π ∈ Π*_T, x` con patrón `π)` da `T∪x ∈ 𝒯*_{ℓ+1}`. Luego
> `(ℓ+1−w₀)F_{ℓ+1}(w) = Σ_T Σ_{π∈Π*_T} N_T(π) w(T,π) = m_ℓ Σ_T [a_w(T) + Σ_π μ̄ D_T w]`.
> Cauchy–Schwarz por `T`: `|Σ_π μ̄ D_T w| ≤ √(Σ_π μ̄ w²) √(Σ_π μ̄ D_T²) ≤ √(b_{w̄}(T)) √(e_T)`;
> Cauchy–Schwarz en `T`: `Σ_T √(b_{w̄}(T) e_T) ≤ √(ē_ℓ) √(F_ℓ(1) F_ℓ(b_{w̄}))`. ∎

Es el lema de un nivel de `lema_agregado_Hinf` §8.1 con un peso arbitrario. **Sin peso**
(`w = 1_compat`, `ℓ = k−1`) es exactamente G2: error relativo `√(ē/⟨μ⟩_host)`.

## 3. Teorema B — la identidad de la paridad, sólo con cantidades del host — **Probado**

Sea `χ` la paridad (o cualquier estadístico de tipo con `|χ| ≤ 1`) sobre los cores compatibles,
`par_host := F_k(χ)/F_k(1_compat)`, y `par^𝒫 := F_k^𝒫(χ)/F_k^𝒫(1_compat)` (el del ensemble,
arrancando en el `J₀` real).

> **Teorema B.** Para todo host que cumpla `√(ē_ℓ R_ℓ^host) ≤ ½` en cada nivel:
> ```
>    | par_host − par^𝒫 |  ≤  4 · Σ_{ℓ=w₀}^{k−1} √( ē_ℓ · R_ℓ^host ) ,        R_ℓ^host := F_ℓ(1) F_ℓ(M2_ℓ) / F_ℓ(M_ℓ)² .
> ```
>
> *Prueba.* Sea `χ_ℓ := a∘…∘a(χ)` la cadena de primer momento de `χ` (nivel `ℓ`; `|χ_ℓ| ≤ M_ℓ`)
> y `ρ_ℓ := F_ℓ(χ_ℓ)/F_ℓ(M_ℓ)`. Entonces `ρ_k = par_host`, y `ρ_{w₀} = χ_{w₀}(J₀)/M_{w₀}(J₀) =
> par^𝒫` (un solo `T`; el modelo producto arranca ahí). Lema A con `w = χ_{ℓ+1}`, `w̄ = M_{ℓ+1}`
> (numerador) y con `w = w̄ = M_{ℓ+1}` (denominador), y `b_{M_{ℓ+1}} = M2_ℓ`, `a_{M_{ℓ+1}} = M_ℓ`:
> ```
>    ρ_{ℓ+1} = [F_ℓ(χ_ℓ) ± √(ē F_ℓ(1) F_ℓ(M2_ℓ))] / [F_ℓ(M_ℓ) ± √(ē F_ℓ(1) F_ℓ(M2_ℓ))]
>            = ρ_ℓ ± 4 √(ē_ℓ R_ℓ^host)         (|F_ℓ(χ_ℓ)| ≤ F_ℓ(M_ℓ) y √(ē R) ≤ ½ ⟹ 2u/(1−u) ≤ 4u).
> ```
> Telescopando de `w₀` a `k`. ∎

**Lectura.** El lado host de la vara queda reducido a **acotar `R_ℓ^host` por arriba** en cada
nivel; el tope (`ℓ = k−1`, `M2 = M = μ(Π*)`) es `R^host_{k−1} = 1/⟨μ⟩_host`, el cociente de G2.
Por debajo aparecen los segundos momentos `F_ℓ(M2_ℓ)` de la masa descendiente sobre las
sub-cores del host. **Esto es lo que el Esquema §8.2 no veía**: no basta «el mismo lema por
nivel», hay que controlar segundos momentos, y controlar un segundo momento desde abajo pide
cuartos, etc. — el **árbol** de §1. La pregunta es si el árbol cierra. En el modelo producto la
respuesta es sí (§5), y con eso:

## 4. Teorema C — el cierre por inducción sobre el árbol — **Probado módulo §5**

Para un nodo `w ∈ 𝒲` de nivel `ℓ+1` definimos su exponente (en bits)
```
   x_w := ( ℓ + 2 + log₂ R_w^𝒫 ) / 2 ,     de modo que   √(ē_ℓ R_w^𝒫) ≤ √(4/ε) · m^{ (x_w/k)·c − ½ + η } .
```

> **Teorema C.** Supongamos (H∞) a orden `k+3` con `η`, y que existe `δ > 0` con
> `(x_w/k)·c − ½ + η ≤ −δ` para todo `w ∈ 𝒲` (equivalentemente `max_w x_w/k < (½−η−δ)/c`).
> Entonces, para todo nodo `w` y todo nivel `ℓ`,
> ```
>    F_ℓ(w) = F_ℓ^𝒫(w) · (1 ± ε_ℓ),      ε_ℓ ≤ 3 Σ_{ℓ' < ℓ} max_{w' nivel ℓ'+1} √(ē_{ℓ'} R_{w'}^𝒫)  =  O(k m^{−δ}) ,
> ```
> y en particular `R_ℓ^host = R_ℓ^𝒫 (1 + O(k m^{−δ}))`, luego (Teorema B)
> ```
>    | par_host − par^𝒫 |  ≤  5 · Σ_{ℓ} √( ē_ℓ · R_ℓ^𝒫 ) .
> ```
>
> *Prueba.* Inducción en `ℓ`. Base `ℓ = w₀`: un solo `T = J₀`, `F_{w₀}(w) = w(J₀) = F^𝒫_{w₀}(w)`,
> `ε_{w₀} = 0`. Paso: para `w` de nivel `ℓ+1`, Lema A da
> `(ℓ+1−w₀) F_{ℓ+1}(w) = m_ℓ [F_ℓ(a_w) ± √(ē F_ℓ(1) F_ℓ(b_w))]`. Los tres `a_w, 1, b_w` son nodos
> del nivel `ℓ` (por eso el árbol se cierra bajo `a`, `b` y contiene los `1_{𝒯*}`), así que por
> hipótesis inductiva `F_ℓ(a_w) = F^𝒫(a_w)(1±ε_ℓ)`, `F_ℓ(1) ≤ F^𝒫(1)(1+ε_ℓ)`,
> `F_ℓ(b_w) ≤ F^𝒫(b_w)(1+ε_ℓ)`. Y `m_ℓ F^𝒫_ℓ(a_w) = (ℓ+1−w₀) F^𝒫_{ℓ+1}(w)` por construcción
> de `𝒫` (agregar un vértice con ley `μ̄` sobre `Ω∖T`, `|Ω∖T| = m_ℓ`). Dividiendo:
> `F_{ℓ+1}(w)/F^𝒫_{ℓ+1}(w) = 1 ± ε_ℓ ± (1+ε_ℓ)√(ē R_w^𝒫)`, con `R_w^𝒫 = F^𝒫(1)F^𝒫(b_w)/F^𝒫(a_w)²`.
> (La cadena de `χ` no es un nodo de `𝒲`: entra por el Teorema B, con `w̄ = M_{ℓ+1}` como
> dominante, que sí es un nodo. ⚠ La frase «para `w` con signo» de la primera versión era vacía
> y quedó borrada — gate A, GRAVE 9.) ∎

**Qué pide de verdad.** Que los cocientes del **modelo producto puro** `R_w^𝒫` — cantidades de
`G(k,½)` condicionado a ventanas de grados, sin `m`, sin host — cumplan `x_w/k < (½−η)/c`
uniformemente en el árbol. Para la vara hace falta más en la cadena de la paridad:
```
   3 Σ_ℓ √(ē_ℓ R_ℓ^𝒫)  ≤  0,94143^{r}  en la peor celda (r ≤ k)   ⟺   max_ℓ x_ℓ/k  ≤  (½ − η)/c − 0,0871 − o(1) .
```
Con `c = 0,5224` (T2) el lado derecho es `0,870 − 1,914 η`; con `c = 0,5356` (T1), `0,846 − 1,867 η`.

## 5. Los cocientes del modelo producto — **Medido exacto (DP), `k ≤ 14`; `k ≤ 22` corriendo**

`codigo/iteracion_mw_producto.jl`: estados = (conteo por déficit, `d_a`, `d_b`); forward `P_ℓ`,
backward `M_ℓ`, la familia `M^{(j)}` (masa a `j` pasos), la torre `v_d`, y el árbol completo
(`--arbol`). **Validación**: `k = 5` exhaustivo (`2^{20}` configuraciones), **21** rebanadas, conteo
entero de cores compatibles vs `P(compat)·2^{20}`: **0 fallas** — pero eso valida sólo
`P(compat)`. ★ El **gate B** validó por fuerza bruta independiente (`2^{27}` configuraciones,
`k = 6`, predicado reescrito desde `compat_slice`, sin usar el DP): `P(compat)`, `A_ℓ` (6/6),
`⟨M⟩_ℓ` (6/6), `⟨μ⟩`, `θ`, `⟨M2⟩_{k−2}` y `R_{k−2}` — **todos a todos los dígitos impresos**, y
tres caminos independientes (fuerza bruta, DP Julia, port Python del test en hosts) dan el mismo
número. Rebanadas imposibles por
paridad (`q(k−3)+k−1` impar) se filtran.

### 5.1 El tope: la masa admisible media — **CONFIRMADO por el gate B**

| `k` | `θ` (fracción libre) | `log₂⟨μ⟩_{k−1}/k` | `x_{k−1}/k` | cierre `c <` |
|---|---|---|---|---|
| 6 | 0,431–0,464 | −0,946..−0,995 | 1,056–1,081 | 0,465 |
| 8 | 0,396–0,408 | −0,886..−0,939 | 1,005–1,032 | 0,485 |
| 10 | 0,393–0,396 | −0,827..−0,847 | 0,964–0,973 | 0,514 |
| 12 | 0,372–0,382 | −0,802..−0,826 | 0,943–0,955 | 0,524 |
| 14 | 0,375–0,376 | −0,771..−0,781 | 0,921–0,926 | 0,540 |
| `∞` | `1/3` | `log₂(4/3) − 1 = −0,585` | `0,7925` | **0,631** |

(rangos sobre las rebanadas `(q, p_a, p_b)` centrales; `x` incluye el `+2` de `S = T∪{a,b}`.
★ El gate B ajustó `log₂⟨μ⟩ = −κk − C log₂k + c₀` sobre `k = 6..16`: `κ = 0,5937` libre,
`0,5922` con `k ≥ 10`, e indistinguible de forzar `κ = log₂(3/2) = 0,58496` (`rms 0,033`).
⟹ **`x_top/k → (1+κ)/2 = 0,7925` queda respaldado por la medición**, y el `0,62` de G2 es el
término `C log₂k/k`.)
La fracción libre baja como `θ ≈ 1/3 + 0,68/k`, y el exponente de la masa converge a
`κ(½) = log₂(3/2) = 0,585` — **el mismo número que el Lema de masa del ensemble de
`lema_masa_admisible_2026-09-03.md`** (agente hermano, funciones generatrices trinomial /
cuatro pasos), por un camino independiente. El `0,62` medido por G2 a `k = 6–8` es el término
finito. Con `p = 0,544`: `κ = 0,5906` (ídem).

### 5.2 La cadena de la paridad y la torre (rebanada central, `k = 13`)

```
  ℓ   d   log₂R_ℓ (cadena M)   log₂R_d (torre)   x/k (cadena)   x/k (torre)
 12   0      10,19                10,19            0,930          0,930      ← tope, el peor
 11   1       7,86                 7,86            0,802          0,802
 10   2       7,30                 8,65            0,742          0,794
  9   3       6,52                 8,86            0,674          0,764
  8   4       5,62                 8,37            0,600          0,707
  7   5       4,64                 7,35            0,524          0,629
  6   6       3,61                 6,28            0,447          0,549
  ...                                              ↓              ↓
```
- **La torre no explota.** `log₂R_d` de los cuadrados iterados sube apenas de `d = 1` a `d = 3`
  (`7,9 → 8,9`) y después baja. Mecanismo: al iterar cuadrados el peso se concentra en los
  estados óptimos y se vuelve casi indicador; entonces `b ≈ a` y `R ≈ 1/⟨a⟩ = 1/P(llegar a
  esos estados)`, que crece lento. La heurística lognormal (`R ≈ e^{4^d ℓ/2}`) era falsa.
- **Medición finita original, superada por los gates de abajo:** `x/k` decrecía con la profundidad, y la suma
  `Σ_ℓ 2^{x_ℓ − x_top}` es `1,57–1,66` en todas las corridas (`k = 6..14`, todas las rebanadas).
  La familia `M^{(j)}` (masa a `j` pasos) tiene su máximo en el peso completo en TODOS los
  niveles (`jmax = k−1−ℓ`).
- **Árbol completo** a `k = 8` (255 nodos): el peor camino en cada nivel es `a, ab, abb, abbb, …`
  — el primer paso `a ≡ b` (porque `1_compat² = 1_compat`) y después la torre pura. `k = 10`
  (todo el árbol, 1023 nodos) y `k = 12` (profundidad 9, 511 nodos): **ídem** — el peor camino
  por nivel es `a, ab, abb, abbb, …` (la torre; a `ℓ ≤ 4` aparece `aabbb…`, un `a` más, con `x`
  ya ≤ 0,44), el máximo global es el tope (`0,9635` a `k = 10`, `0,9426` a `k = 12`), y la
  cadena de la paridad (`x_puro_a/k`) va `0,943 → 0,804 → 0,718 → 0,634 → …` a `k = 12`.
- **La torre por debajo del tope SUBE con `k`.** `x_d/k` de la torre, rebanada central:

  | `k` | tope `d=0` | `d=1` | `d=2` | `d=3` | `d=4` | `d=5` | cadena `d=1` (puro `a`) |
  |---|---|---|---|---|---|---|---|
  | 10 | 0,964 | 0,798 | 0,753 | 0,685 | 0,598 | 0,492 | 0,798 |
  | 12 | 0,943 | 0,804 | 0,785 | 0,752 | 0,688 | 0,614 | 0,804 |
  | 13 | 0,930 | 0,802 | 0,794 | 0,764 | 0,707 | 0,629 | 0,802 |
  | 15 | 0,915 | 0,803 | 0,813 | 0,799 | 0,759 | 0,695 | 0,803 |
  | 16 | 0,910 | 0,805 | **0,820** | 0,818 | 0,785 | 0,735 | 0,805 |
  | 17 | 0,9025 | 0,8041 | **0,8269** | 0,8268 | 0,8006 | 0,7488 | 0,8041 |
  | 22 | 0,8203 | 0,8182 | — | — | — | — | 0,805 |

  ⚠⚠ **Las filas `--noab` de la primera versión están RETIRADAS** (BLOQUEANTE del gate B): en
  el modelo sin anclas `|S_T| = ℓ`, no `ℓ+2`, y el instrumento aplica el `+2` igual ⟹ esa fila
  sobreestima `x/k` en `1/k` y **no es comparable** con las de arriba. Con la corrección, el
  cruce torre/tope medido a `k = 22` sigue en pie (los dos bajan lo mismo), pero los valores
  absolutos de esa serie no se citan.

  El tope baja (hacia `0,7925 = (1+κ(½))/2` según §5.1) y los nodos `d = 2..4` de la torre
  suben; la brecha se cierra (`0,090` a `k = 16`, `0,027` a `k = 20`). **Hasta `k = 20` el peor
  nodo del árbol sigue siendo el tope**, en todas las corridas.

  ⚠ **La extrapolación NO está decidida con estos `k`, y el ajuste ingenuo no sirve**: un ajuste
  `a + b/k` sobre la torre da `a ≈ 0,93` para `d = 2`, `1,05` para `d = 3` y `1,12` para `d = 4`
  — valores crecientes con `d` y por encima de 1, o sea que la forma `a + b/k` **no describe**
  estos datos (el nivel `ℓ = k−1−d` se mueve con `k`, así que para `d` fijo el nodo no tiene un
  límite propio). Lo único que los datos dicen es (i) el tope domina hasta `k = 20`, (ii) la
  brecha se achica. Las dos lecturas compatibles son: todos los nodos convergen al mismo
  `(1+κ)/2` (y entonces el cierre es el del tope, `c < 0,63`), o la torre lo supera en algún
  punto. **Decidirlo es el objeto del gate B y de §6.1**; la nota no elige.

### 5.3 Cuenta de cierre (con `x_top/k → 0,7925`, torre dominada por el tope)

```
 error del tope         m^{0,7925 c − ½ + η}  =  m^{−0,086 + η}   (c = 0,52)
 suma sobre niveles     × 1,6
 cierre (o(1))          c < 0,631
 debajo de la vara      (½−η)/c − 0,0871 ≥ 0,7925  ⟺  η ≤ 0,5 − c(0,8796) = 0,0405 (T2, c = 0,5224) ; 0,0289 (T1)
```
`G(m,½)` tiene `η = o(1)` (`|bias̃_J| ≤ √(2K ln m/m)`), pero **`η < 0,08` no alcanza**: la
cláusula de (H∞) para T2 debe ser `η < 0,04` (ver `lema_masa_admisible` §4, que llega a
`0,039` con `p = 0,544`).

### 5.4 Test en HOSTS nivel por nivel — `documentos/test_iteracion_host_2026-09-03.md` (**Medido**)

G2 sólo había testeado el tope. El test por nivel (`codigo/test_iteracion_host.py`, gnp
`m ∈ {32,40,48,64}` × 3 seeds × 4 celdas, `k = 6, 7`, dos rebanadas, enumeración exhaustiva de
todos los `T`; más un host casi-regular `perfil(48,1,0,2)`) con criterios prefijados:

| | Criterio | Resultado |
|---|---|---|
| C1 | identidad entera `LHS_ℓ = (ℓ+1−w₀)·#𝒯*_{ℓ+1}` (la forma (DIR) del Lema A) | **848/848, 0 fallas** |
| C2 | «tipo-admisible» del DP ≡ predicado literal `Pi_de_T` en `ℓ = k−1` | **0 discrepancias** (16.018 `T` × 6 rebanadas) |
| C5 | `|err_ℓ| ≤` cota CS y `|errw_ℓ| ≤ CSw`, todos los niveles | **0/224 violaciones** |
| C0 | port del DP ≡ Julia (`P(compat)`, `⟨μ⟩_{k−1}`) | **OK 4/4** a 5 cifras |
| C4 | PREDICCIÓN `argmax_ℓ|err_ℓ| = k−1` en ≥ 80 % de las filas | **NO CUMPLE** fila a fila (71 % y 58 %); **sí en mediana** |
| C6 | signo sistemático del error | **no sistemático** |

⟹ **la identidad y la desigualdad del Lema A se verifican en hosts reales, nivel por nivel**, y
`⟨μ⟩` del host reproduce la del modelo producto al 10 %. Lo que el test **no** confirma es la
predicción fila a fila, y el motivo está medido: a `m ≤ 64` el error por nivel es fluctuación del
conteo `N_U` (`≤ 60` filas repartidas en `2^{ℓ+2}` patrones; cae como `1/√(#celdas)` y cambia de
signo entre hosts), no sesgo del modelo producto. ⚠ Y **la cota CS es vacua a estos `m`**: vale
`0,5–31` (supera 1 desde `ℓ = 3`) contra errores medidos de `0,01–0,10`, o sea `40–700×` de holgura.
El régimen `m^{−0,08}` no es medible ahí (`m^{−0,08} ∈ [0,72, 0,76]` a `m ≤ 64`). El test dice que
la hipótesis inductiva no se rompe en ningún nivel; no dice nada del asintótico.

### 5.6 ★ Qué ES `R_w`: el coeficiente de variación de `w` bajo la medida marcada `ν_ℓ` — **Probado (identidad)**

Sea `ν_ℓ` la medida sobre pares `(T, π)` con `T ∈ 𝒯*_ℓ`, `π ∈ Π*_T`: en el **host**
`ν_ℓ(T,π) := μ̄_T(π)/F_ℓ(1)` (conteo uniforme de tipos por la masa del patrón); en el
**producto** `ν^𝒫_ℓ(T,π) := P_ℓ(T)μ̄_T(π)/A_ℓ`, con `P_ℓ` la ley del tipo al agregar vértices
iid y `A_ℓ := P_ℓ(𝒯*_ℓ)` — que es lo que calcula el DP, y es consistente con la recursión
`m_ℓ F^𝒫_ℓ(a_w) = (ℓ+1−w₀) F^𝒫_{ℓ+1}(w)` (de donde `F^𝒫_ℓ(w) ∝ E_{P_ℓ}[w]`). En los dos casos un
par `(T,π)` **es** un tipo del nivel `ℓ+1` con un vértice marcado, y directamente de las
definiciones,
```
   ⟨a_w⟩_ℓ = E_{ν_ℓ}[w] ,      ⟨b_w⟩_ℓ = E_{ν_ℓ}[w²] ,      R_w = E[w²]/E[w]² = 1 + CV²_{ν_ℓ}(w) .
```
**El árbol entero es una pregunta sobre coeficientes de variación.** Reescribiendo el exponente:
```
   x_w/k < X   ⟺   log₂(1 + CV²_{ν_ℓ}(w))  <  (2X k) − ℓ − 2 .
```
Tres consecuencias inmediatas:
- **El tope es el caso `w = 1_compat`**: `CV² + 1 = 1/ν_{k−1}(compat) = 1/⟨μ⟩`, y ahí el lema de
  masa del ensemble (`lema_masa_admisible_2026-09-03.md`, `κ(p) = log₂(3/(4√(pq)))`) da la
  respuesta asintótica exacta. **Ese nodo está probado.**
- **La cota `L^∞` es `CV² ≤ ‖w‖_∞/E[w]`**, la desigualdad más floja posible entre `L²` y `L¹`
  — por eso §5.5 muere.
- **La torre `v_{d+1} = b_{v_d}` empuja `w` hacia el indicador de su argmax**, donde
  `R → 1/ν(argmax)`. Que sature en `≈ 0,82` y no explote es un enunciado de **no
  concentración de `ν_ℓ`**: los estados óptimos no son exponencialmente raros respecto de la
  masa. Ése es el contenido real de §6.1, y es del mismo género que el lema de masa (conteo de
  patrones admisibles por perfil de déficits), no de un momento de orden alto.

### 5.7 ★ `R_w` es una razón de DOS RÉPLICAS con prefijo común — el objeto de (n3), en el régimen que (n3) no cubrió

Con `w = M^{(j)}_{ℓ+1}` (masa de completar `j` pasos), la identidad de §5.6 se lee
probabilísticamente:
```
   E_ν[w²] = P( dos completaciones independientes de UN MISMO prefijo de tamaño ℓ+1 sean ambas admisibles )
   E_ν[w]² = P( dos completaciones de DOS prefijos independientes sean ambas admisibles )
   R_w     = P_{solapamiento ℓ+1} / P_indep .
```
Es exactamente el `P_t/P²` de `vara_n3_decorrelacion_2026-08-26.md` §2 (`P_t := P(ambos compat |
comparten t)`), con `t = ℓ+1`. **Pero en el régimen opuesto**: (n3) resuelve `t` chico con el
lema de fibras (`P_t ≤ C^{t²}P²`, McKay 2011, exhaustivo `k = 6,7`) y `t` grande con la cota
**cruda** `P_t ≤ P`. Acá el solapamiento es `t = k−1`, casi total, y la cota cruda da
`R ≤ 1/P` — que es **precisamente la vía 1 enterrada en §5.5** (`‖w‖_∞ ≤ 1`), y no alcanza fuera
del tope.

⟹ **§6.1 = decorrelación de dos réplicas con solapamiento `k−O(1)`, con precisión de segundo
momento**. El repo tiene el objeto y las herramientas (switching agregado MW, lema de fibras,
Ruta A/B — hoy CONGELADAS por `vara_adversario_dicotomia` §1), pero en el régimen `t` chico. El
régimen `t = k−1` no está escrito en ningún lado. Es el enunciado que falta, y ahora tiene
nombre, forma y precedente.

### 5.5 ⛔ ENTIERRO: el árbol NO se colapsa por `L^∞` — la cota trivial `b_w ≤ ‖w‖_∞ a_w` no cierra

La recursión del Teorema C sobre un árbol binario es incómoda: pide controlar segundos momentos
con cuartos, y así. Hay una salida aparente que evitaría el árbol entero: puntualmente
`b_w(T) = Σ_π μ̄ w² ≤ ‖w‖_∞ · a_w(T)`, luego `F_ℓ(b_w) ≤ ‖w‖_∞ F_ℓ(a_w)` y el error relativo del
paso queda `√(ē_ℓ ‖w‖_∞ / ⟨a_w⟩_ℓ)`. Con eso la inducción sólo necesitaría las **cadenas de
primer momento** (`O(k²)` pesos: `{χ_ℓ}`, `{M_ℓ}` y las `M^{(j)}` que arrancan en cada
`1_{𝒯*_{ℓ'}}`), y su peor punto asintótico ya está probado (el tope, `κ(p)`).

**Medido (DP exacto, `--sinfamilia` off, todas las cadenas `j = 0..k−1−ℓ`):**

| `k` | peor `x_sup/k` | dónde | tope `x/k` (2º momento) | cierre `c <` |
|---|---|---|---|---|
| 10 | 0,9635 | `ℓ = k−1`, `j = 0` | 0,9635 | 0,519 |
| 12 | 0,9699 | `ℓ = k−2`, `j = 1` | 0,9426 | 0,516 |
| 13 | 0,9688 | `ℓ = k−2`, `j = 1` | 0,9303 | 0,516 |
| 14 | 0,9684 | `ℓ = k−2`, `j = 1` | 0,9214 | 0,516 |
| 16 (`--noab`) | 0,9022 | `ℓ = k−2`, `j = 1` | 0,8419 | 0,554 |

**No cierra (vía 1).** Desde `k = 12` el peor punto se corre al nivel `k−2` con el peso `μ(Π*)`, y ahí
`x_sup/k` baja lentísimo (`0,9699 → 0,9684` entre `k = 12` y `14`; ajuste `a + b/k` da
`a ≈ 0,959`), muy por encima del `0,7925` del tope. El cierre queda en `c < 0,516`, **por debajo
de `c = 0,5224` (T2)**. Causa: `‖μ(Π*)‖_∞/⟨μ(Π*)⟩` es la dispersión `L^∞/L¹` de la masa
admisible sobre las sub-cores (un `T` con muchos libres tiene `μ` mucho mayor que la media),
mientras `⟨b⟩/⟨a⟩²` es `L²/L¹²`, que es mucho menor. **La CS pide `L²`, y sustituirla por `L^∞`
tira el margen entero.**

**Vía 2, también enterrada: la masa del conjunto de nivel.** De §5.6, para todo `w ≥ 0`,
`E[w²] ≤ ‖w‖_∞E[w]` y `E[w] ≥ ν(S)·min_S w` con `S := {w ≥ ‖w‖_∞/2}` dan
```
   R_w  ≤  2 / ν_ℓ( {w ≥ ‖w‖_∞/2} )                                            (Lema D, Probado)
```
— una reducción a **masas de conjuntos de nivel**, que en el tope es exacta
(`ν = ⟨μ⟩`, verificado `3,24e−3` contra `3,24e−3` a `k = 10`). Medido: peor `x_D/k` = **1,184**
(`k = 10`), **1,262** (`k = 12`), o sea cierre `c < 0,42` y `c < 0,40`. **Peor todavía que la
vía 1.**

⟹ **el árbol con segundos momentos genuinos es necesario**: el margen (`0,79–0,82` medido
contra `0,87` requerido) no tolera ninguna de las dos desigualdades groseras entre `L¹`, `L²` y
`L^∞`. Queda §6.1 en pie, y con él la etiqueta de Teorema C.

## 6. Lo que falta para que la vara del lado host sea PROBADA

0. ⛔ Descartado: colapsar el árbol por `L^∞` (§5.5) — el cierre cae a `c < 0,516 < 0,5224`.
1. **El lema asintótico del árbol (Cuenta → Probado).** Por §5.6 el enunciado es sobre
   **coeficientes de variación**: en el modelo producto homogéneo `p ∈ [½, 0,544]`, para todo
   nodo `w ∈ 𝒲` de nivel `ℓ+1`,
   ```
      log₂(1 + CV²_{ν_ℓ}(w))  ≤  2X·k − ℓ − 2 ,     X := (½−η)/c − 0,0871  (≈ 0,87 para T2 con η→0).
   ```
   El nodo `w = 1_compat` (el tope) ya está probado: es `1/⟨μ⟩ = m^{κ(p)c}` de
   `lema_masa_admisible`. Falta el resto de la familia, cuyo caso extremo es la torre
   (`w` → indicador del argmax, `CV² → 1/ν(argmax)`): es un enunciado de **no concentración de
   `ν_ℓ`**, del mismo género que el lema de masa (conteo por perfil de déficits), no un momento
   de orden alto. Y por §5.7 es **decorrelación de dos réplicas con solapamiento `k−O(1)`** —
   el `P_t/P²` de (n3) en el régimen que (n3) dejó con la cota cruda. Hoy: exacto por DP hasta `k = 20`, con `x_torre/k` subiendo hacia `≈ 0,82`
   contra el requisito `0,87`. Es **el único insumo no probado** de Teorema B → Teorema C.
2. ✅ **Test en hosts** nivel por nivel: HECHO (§5.4). Identidad 848/848, CS 0/224 violaciones,
   `⟨μ⟩_host ≈ ⟨μ⟩_𝒫` al 10 %. Pendiente: medir `R_ℓ^host` vs `R_ℓ^𝒫` directamente (el test midió
   `err_ℓ` y `errw_ℓ`, no los cocientes), y a `m` donde la cota CS no sea vacua.
3. **Propagar al enunciado de (H∞)**: `η < 0,04` (T2), orden `k+3`, sobre `Ω` (Paso 1).
4. **Gate** de esta nota (2–3 agentes): en particular el Lema A con peso con signo, el arranque
   en el `J₀` real, la absorción de `Ω∖T` vs `Ω`, y que el árbol de §1 es efectivamente cerrado
   bajo los tres términos del paso.

## 7. Etiquetas

```
 Lema A (paso con peso, forma DIR + CS)                  PROBADO
 Teorema B (identidad de la paridad, cantidades host)    PROBADO
 Teorema C (cierre por inducción sobre el árbol)         PROBADO módulo el lema asintótico del árbol (§6.1)
 masa admisible media, κ(p) = log₂(3/(4√(pq)))            PROBADO en el producto (hermano) + DP exacto k ≤ 14 (acá)
 cocientes del árbol, tope domina                         MEDIDO EXACTO k ≤ 20; ⚠ los nodos d=2..4 SUBEN con k
                                                          (0,75 → 0,82) y podrían pasar al tope: asintótico = ABIERTO
 Lema A verificado en hosts (identidad + CS)              MEDIDO: 848/848 y 0/224 (§5.4)
 par_host = par_ens ± m^{−0,086+η}                        CONDICIONAL a §6.1 (+ η < 0,04)
 vara del lado host                                       NO cambia de etiqueta hasta §6.1 + test host + gate
```

**Corrección al Esquema §8.2 de `lema_agregado_Hinf`**: «cada nivel con el mismo lema, costo
`k · m^{−0,08}`» era ingenuo — cada nivel pide segundos momentos del nivel de abajo (Teorema B)
y la inducción corre sobre un árbol de pesos (Teorema C). La conclusión sobrevive en forma más
fuerte: los errores son geométricos, dominados por el tope, total `≈ 1,6 ×` el tope.

---

## 8. POST-GATE A (04/09, `documentos/GATE_iteracion_MW_A_2026-09-03.md`) — 2 BLOQUEANTES, 9 GRAVES, 12 MENORES

La **mecánica sobrevive entera** (identidad (DIR) con peso, doble Cauchy–Schwarz, telescopio,
cierre del árbol bajo los tres términos, inducción, y la lectura `r = k−w₀ ≤ k` contra
`vara_teorema_ensemble`). Lo que falla es **medición contra enunciado**, y son dos cosas:

```
 ✔ Lema A: identidad (DIR) con peso, monotonia, doble CS, algebra de x_w            VERIFICADO
 ✔ aritmetica T1/T2 (0,870 − 1,914η ; η ≤ 0,0405 / 0,0289)                          VERIFICADO
 ✘✘ BLOQUEANTE 1: el DP arranca en T = ∅ y PROMEDIA; los Teoremas B y C arrancan en el J₀ REAL
    (un solo T) ⟹ (a) el termino ℓ = w₀ es un cociente PUNTUAL M2(J₀)/M(J₀)², que el
    instrumento nunca calculo; (b) los niveles ℓ > w₀ usan la distribucion incondicional, no la
    condicionada al tipo de J₀; (c) el teorema debe valer en la PEOR celda, no en promedio.
    Medido (probe_j0_gateA.jl): a k = 13 el peor J₀ da x/k = 0,923 (w₀ = 10) y 1,000 (w₀ = 11)
    contra el requisito fino 0,944 ⟹ FALLA para todo η ≥ 0; el p90 pesado ya es 0,889, o sea
    NO es medida cero. Y w₀ = 11 a k = 13 esta DENTRO de la franja media.
    ⟹ ★ «el tope domina en todo el arbol» queda REFUTADO: gana la BASE de la induccion.
 ✘✘ BLOQUEANTE 2: la torre d = 2..4 SUBE en todos los k medidos y en las dos variantes, sin un
    solo punto de aplanamiento (d=2: 0,753 → 0,785 → 0,793 → 0,8115 → 0,8203 en k = 10..16).
    «Si saturan en ≈ 0,82» es lectura del ultimo punto. Con la ley de convergencia que el propio
    proyecto midio (gap ~ k^{−0,7}) los ajustes dan asintota 0,98–1,00 ⟹ cierre c < 0,505
    (η = 0) o 0,465 (η = 0,04): T1 y T2 AFUERA. Es EL numero del que cuelga el Teorema C.
 ✘ GRAVE 1: la constante del Teorema B es 4, no 2 (2u/(1−u) ≤ 2u es falso).
 ✘ GRAVE 2: «para todo host SIN HIPOTESIS» es falso — usa √(ē R) ≤ ½.
 ✘ GRAVE 3: la justificacion de (H∞) sobre Ω∖T es AUTO-REFUTANTE (m^{1,07c−1} = m^{−0,444}
    NO es ≪ m^{−1/2}); con γ = 1,36 sale m^{−0,769} y el paso anda. Reescribir.
 ✘ GRAVE 4: §5.2 mezcla el modelo con anclas (k ≤ 15) con la fila k = 20 --noab y extrapola
    de la mezcla.
 ✘ GRAVE 5: «p = 0,544 como control» NO existe en el instrumento (p ≡ ½ hardcodeado): retirar.
 ✘ GRAVE 6: --validar da 0/21 (no 0/19) y valida SOLO P(compat), ninguna cantidad de §5.
 ✘ GRAVE 7: trampa del k chico no derivada — el requisito x_top/k ≤ 0,870 NO se cumple en
    NINGUN k medido; el cruce derivado esta en k ≈ 29, o sea m ≈ 10^{16}.
 ✘ GRAVE 8: «𝒫 = la ley del core del ensemble de T-ens» sigue siendo una ASERCION (el mismo
    bloqueante del gate anterior, un nivel mas abajo) y el criterio «tilt = 1+o(1)» es el
    equivocado (hace falta ≤ m^{−0,045}). ★ Hay un argumento mejor, del gate: sobre la familia
    compatible e(F) es constante, asi que el tilt homogeneo CANCELA exacto.
 ✘ GRAVE 9: la frase del Teorema C sobre pesos con signo es vacia o falsa (χ ∉ 𝒲): borrarla.
```

**Etiquetas corregidas.**

```
 Lema A                                          PROBADO (con GRAVE-3 reescrito)
 Teorema B                                       PROBADO bajo √(ē R^host) ≤ ½, constante 4
 Teorema C                                       PROBADO modulo el lema asintotico del arbol
 R^𝒫 del arbol                                   MEDIDO EXACTO (p = ½, SIN J₀, k ≤ 16 con anclas)
 «el tope domina en todo el arbol»               REFUTADO en el modelo J₀-condicionado   [B1]
 «la torre satura en 0,81–0,82»                  CUENTA sin sustento: sube en todo el rango [B2]
 par_host = par_ens ± m^{−0,086+η}               NO ENTREGADO: falla en la base (B1) y el
                                                 asintotico del arbol esta abierto (B2)
 vara del lado host                              NO cambia de etiqueta
```

**Lectura.** La iteración quedó **escrita y correcta como maquinaria**, y **no entregada como
cota**: el error del paso base (la celda con su `J₀` real, `w₀` en la parte alta de la franja
media) supera lo que la vara tolera, y el asintótico del árbol no está decidido. Los dos
bloqueantes tienen dirección de ataque:

1. **La base (B1)**: `√(ē_{w₀}M2(J₀))/M(J₀) ≤ √(ē_{w₀}/M(J₀))`, y `M(J₀)` chico significa
   **celda con pocos cores compatibles**, que en el layer-cake pesa poco (`den_c`). Ése es
   exactamente el argumento de contabilidad `ν_w` de A3 (`COLAe_A3_markov_layercake`, holgura
   `0,207`), que la nota no usó. Ruta: acoplar el término base al peso de la celda, en vez de
   pedirle a cada celda que cierre sola.
2. **El árbol (B2)**: correr `k = 18, 20, 22` **con anclas** y ajustar `a − Ck^{−0,7}` con
   criterio prefijado. Si el límite de la torre supera `0,87`, el Teorema C no sirve como está
   y hay que reemplazar la CS por algo que no pase por segundos momentos iterados.

★ **Dato posterior al gate (corrida `torre_noab_k22`, 04/09).** A `k = 22` sin anclas **la torre
CRUZA al tope**: el peor nodo pasa a ser `d = 3` con `x/k = 0,8349`, empatando exactamente al
tope (`0,8349`), después de `0,789` (`k=18`) y `0,809` (`k=20`). ⟹ el bloqueante 2 no es una
duda de extrapolación: **el cruce está medido**. El cierre a `k = 22` sigue siendo
`c < 0,599 > 0,52`, pero la cantidad que decide el Teorema C ya no es el tope (cuyo asintótico
está probado) sino la torre (cuyo asintótico está abierto).

**Qué correr (del gate, barato)**: (i) `P[1]` parametrizado por `s(J₀)` y `max` sobre estados
del nivel `w₀`; (ii) `k = 18,20,22` con anclas; (iii) validación por fuerza bruta de `A_ℓ`,
`⟨M⟩_ℓ`, `R_{k−1}`.


---

## 9. POST-GATE B (04/09, `documentos/GATE_iteracion_MW_B_2026-09-03.md`) — el instrumento es correcto; el veredicto numérico va en contra de la lectura optimista

**1 BLOQUEANTE + 4 GRAVES + 7 MENORES, ninguno de aritmética.** El DP calcula lo que la nota
dice: verificación por **fuerza bruta pura** (`2^{27}` configuraciones a `k = 6`, predicado
reescrito desde `compat_slice`, sin tocar el DP) con **0 fallas** en las nueve cantidades
(§5.1 fila `k = 6` queda certificada), invariancia de escala de `R` confirmada, y nada que
objetar en `transiciones`, `correr`, `torre` ni `arbol`.

```
 ✘✘ BLOQUEANTE: el «+2» de x_w se aplica tambien en --noab, donde |S_T| = ℓ (no ℓ+2) ⟹ esa
    serie sobreestima x/k en 1/k, y era la fila con la que §5.2 sostenia la saturacion. RETIRADA.
 ✘ GRAVE-2: `arbol` no recorre el 𝒲 de §1 — le faltan las semillas 1_{𝒯*_ℓ} intermedias.
 ✘ GRAVE-3: el barrido de rebanadas es de un solo q, y las de q EXTREMO son materialmente
    peores: a k = 8, q = 7 da x_top/k = 1,1250 contra 1,0052 de la central. ⚠ Importa porque el
    teorema debe valer en la PEOR celda. ★ Pero el maximo global sigue siendo el tope en 28/28
    rebanadas barridas.
 ✘ GRAVE-4: «el peor camino del arbol es la torre a, ab, abb, …» es FALSO fuera de la central
    (a k = 8, q = 7 se desvia ya en ℓ = 5, camino «aa»). No cambia el maximo global.
 ✘ GRAVE-2bis: `arbol` no siembra los 1_{𝒯*_ℓ} (los «255/1023 nodos» son 2^k−1, un SUBarbol).
    ★ El gate enumero 𝒲 ENTERO a k = 6 (120 nodos) y el resultado no cambia.
 ✘ GRAVE-5: la torre NO satura por debajo del tope (abajo).
```

### 9.1 Lo que el gate B DECIDE

- ★ **El tope converge a `0,7925` — CONFIRMADO.** Ajustando la forma que pide la teoría
  (`log₂⟨μ⟩ = −κk − C log₂k + c₀`) sobre `k = 6..16`: `κ = 0,5937` (libre), `0,5922` (`k ≥ 10`),
  indistinguible de forzar `κ = log₂(3/2)`. Los ajustes de dos parámetros (`a+b/k` da `0,822`,
  `a + b log₂k/k` da `0,702`) **no sirven para citar un número**; el de tres, con `k ≥ 12`,
  explota (`k` y `log₂k` son colineales en rango corto).
- ✘ **La torre queda POR ENCIMA del tope.** `d = 2` vale `0,8203` a `k = 16`, ya `+0,028` sobre
  `0,7925`, subiendo monótono (incrementos `0,0096 / 0,0088 / 0,0076`); `d = 3` sube más rápido.
  La brecha tope−torre ajusta a `−0,0069` (cruce `k ≈ 245` con anclas; `k ≈ 28` sin). Nuestra
  corrida `k = 22` lo confirma directamente: **ahí el peor nodo ya es `d = 3`**.
- ★ **Y no es artefacto de la rebanada elegida.** El gate repitió la serie sobre la **segunda**
  rebanada factible de cada `k` (`k=16`: `(9,0,1)` da tope `0,9102` y `d=2` `0,8209` contra
  `0,9099`/`0,8203`; `k=15`: `0,9203`/`0,8136`; `k=13`: `0,9376`/`0,7968`; `k=12`:
  `0,9434`/`0,7857`): dispersión `≤ 0,008` en el tope y `≤ 0,007` en `d = 2`. ⟹ la brecha que
  se cierra y el `d = 2` ya por encima de `0,7925` **no dependen de haber elegido `(q_c,0,1)`**.
- ⚠ **Lo indecidible**: para `d` fijo el nodo vive en `ℓ = k−1−d`, que se mueve con `k`, así que
  no hay razón para un límite propio; las extrapolaciones van de `0,70` a `1,37` con `rms`
  indistinguibles. Lo único determinado es **la dirección**: `d = 2` ya cruzó el `0,7925`.
- ★★ **Lectura finita del gate B.** La cadena de la paridad (peso completo, columna `x_l`) **sí** está
  dominada por el tope en toda la serie (`k = 16`: `0,9099 → 0,8051 → 0,7454 → …`, monótona), y
  el **Teorema B consume sólo esa cadena**. El exponente `−0,086+η` quedaba condicionado
  a prolongar esa dominancia asintóticamente; la prueba candidata del 04/09 cuestiona
  precisamente ese paso. La identidad de B no cambia. La reparación vigente usa raíces.

### 9.2 Números corregidos (si el máximo del árbol es `0,8203`, cota inferior del límite)

| | §5.3 decía | corregido |
|---|---|---|
| error del paso (`c = 0,52`) | `−0,086` | **`−0,0735`** |
| cierre `o(1)` | `c < 0,631` | **`c < 0,6095`** (sigue sobrando) |
| presupuesto `η`, T2 | `0,0405` | **`0,0260`** |
| presupuesto `η`, T1 | `0,0289` | **`0,0140`** |

El `o(1)` cierra igual; **el presupuesto de `η` se corta a la mitad** y eso se propaga al
enunciado de (H∞) en la clase `𝒞`.

## 10. Veredicto de la jornada

```
 Lema A (paso con peso, (DIR) + doble CS)     PROBADO
 Teorema B (identidad de la paridad)          PROBADO bajo √(ē R^host) ≤ ½, constante 4
 Teorema C (induccion sobre el arbol)         PROBADO modulo el lema asintotico del arbol
 instrumento (DP)                             VERIFICADO por fuerza bruta independiente (gate B)
 x_top/k → (1+κ)/2 = 0,7925                   CONFIRMADO (gate B) ; κ probado en el producto
 «el tope domina en todo el arbol»            REFUTADO por los dos gates (base J₀ [A]; torre [B])
 par_host = par_ens ± m^{−0,0735+η}           NO ENTREGADO: falla la base (A) y el asintotico
                                              del arbol esta abierto (B)
 vara del lado host                           NO cambia de etiqueta
```

**Lo que la jornada agrega**: la iteración dejó de ser un Esquema de una línea y es una
maquinaria escrita, verificada y gateada dos veces, con **los dos obstáculos exactos aislados y
medidos** (el paso base con el `J₀` real; el asintótico de la torre), con rutas nombradas para
los dos (contabilidad `ν_w` de A3 para el primero; §5.7 = decorrelación de réplicas con
solapamiento `k−O(1)` para el segundo). Lo que **no** agrega: la vara del lado host sigue sin
probarse, y hoy hay dos ítems abiertos donde ayer había uno mal contado.

---

## 11. Fórmula del paso base — alcance corregido el 05/09

> **La inferencia global de esta sección está retirada.** El umbral que
> sigue sólo controla `ell=w0`. Un J0 inicial central puede forzar todos
> los niveles siguientes: `raices_J0_forzado_2026-09-05.md` da `w0/k -> 1/2`
> con `X_top -> 1`, incluso con raíces. Además, unicidad del patrón de
> completación no significa `den_c=1` en el host.
>
> ★ **Y es GENÉRICO, no una familia a medida** (`GATE_iteracion_raices_2026-09-05` GRAVE 3):
> en la rebanada **central** `(8,3,0,1)`, condicionando a cada `J₀` admisible,
> ```
>    |J₀| = 3 :  84 estados,  max x/k = 1,0616
>    |J₀| = 4 : 249 estados,  max x/k = 1,1250 = (k+1)/k   ← SATURA, y w₀/k = 0,50
>    |J₀| = 5 : 471 estados,  max x/k = 1,1250
> ```
> y **58 de 9699 `J₀` GRÁFICOS** de tamaño `k/2` saturan (testigo explícito en el gate). En esos
> testigos la cadena condicionada **no** es de un solo estado: lo que colapsa es
> `μ(Π*_T) = 2^{−(ℓ+2)}` en el soporte del tope. **La condición que mata (RF) es «completación
> forzada en el tope», no «cadena degenerada»** — más débil, y por eso más frecuente.
> ⚠ Y el dato estaba en el bucle `k==8` de `iteracion_mw_raices.jl` del 04/09, que imprimió la
> razón mixto/puro en lugar del exponente: otra vez «el objeto medido no era el del enunciado».

El gate A midió el peor `J₀` en tres puntos y concluyó que la base gana al tope. Extendí la serie
a `k = 9..16` (`codigo/probe_j0_gateA.jl` adaptado, log `probe_j0_serie.log`) y el peor caso tiene
**fórmula cerrada exacta**:

```
   log₂ R_max(ℓ)  =  ℓ + 2      (9/9 casos: k = 9..14, ℓ = k−1 y k−2)
   ⟹  x_max(ℓ)/k  =  (ℓ + 2)/k                        [EXACTO, no ajustado]
```

**Causa.** `R_max = 2^{ℓ+2} = 1/μ_min`, con `μ_min = 2^{−(ℓ+2)}` la masa de **un solo patrón**
sobre `S_T` (que tiene `ℓ+2` coordenadas). O sea: **el peor `J₀` de cada nivel es aquel cuyo
conjunto de patrones admisibles es un ÚNICO patrón** — la celda cuya completación es forzada. Y
para ésa, `R = 1/μ` exactamente. No es un fenómeno de segundo momento: es una celda determinista.

**El umbral en `k`.** Igualando la fórmula con el requisito fino
`x/k ≤ 0,957 − 0,0871(1 − w₀/k)`:
```
   FALLA  ⟺  w₀/k  >  0,9529 − 2,19/k .
```
Verificado contra la medición: a `k = 13` predice falla desde `ℓ > 10,2` (medido: falla en `11`);
a `k = 14`, desde `ℓ > 11,1` (medido: falla en `12`). **La zona de falla se encoge con `k`** y
tiende a `w₀/k > 0,9529`.

| franja media usada | la zona de falla queda AFUERA de la franja para | equivale a |
|---|---|---|
| `w/k ≤ 0,8` (`COLAe_A3`, `r/k ∈ [0,2 , 0,8]`) | **`k ≥ 15`** | `m ≥ 2^{29}` |
| `w/k ≤ 0,9` (`ε = 0,1`, la que usó el gate A) | **`k ≥ 42`** | `m ≥ 2^{81}` |

⟹ **Sólo el primer paso queda fuera de esa zona de falla al crecer k.** El
`w₀ = 11` a `k = 13` que el gate exhibió tiene `w₀/k = 0,846`, que está **fuera** de la franja
`[0,2 , 0,8]` de `COLAe_A3` y dentro de la `ε = 0,1`. **La conclusión depende de cuál es la
franja**, y `vara_teorema_ensemble` §3 dice textualmente que «el rango exacto de `w` y el empalme
con la suma binomial hay que escribirlos al ensamblar (rutina)». ⟹ **fijar ese rango deja de ser
rutina: es ahora una decisión con consecuencia demostrativa.**

**El resto que igual falla.** Para `w₀/k > 0,9529` la cota es vacía a todo `k`, y ahí la lectura
es de **patrón forzado**, no de un único core etiquetado. El mismo patrón
puede tener muchas realizaciones en un host, y no se deduce `den_c=O(1)`.
La contabilidad `ν_w` de `COLAe_A3` pesa con `den_c²`; la masa de las
celdas problemáticas bajo esa medida sigue requiriendo una cota propia.

**Etiqueta.** `x_max/k = (ℓ+2)/k` y su causa: **Probado** (fórmula exacta, 9/9 en enteros, con
mecanismo). El umbral `w₀/k > 0,9529 − 2,19/k`: **Cuenta** (deriva de la fórmula y del requisito
fino). Que la franja media sea `[0,2 , 0,8]`: **pendiente de fijar** — es lo que decide si el
bloqueante 1 desaparece en `k ≥ 15` o en `k ≥ 42`.
