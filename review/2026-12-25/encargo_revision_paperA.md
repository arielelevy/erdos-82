# Encargo · revisión de un enunciado del paper A y de dos argumentos sobre él

25/12/2026. Lo pide la coordinadora de Teorema, por orden de Ariel. Es una revisión independiente: no te digo qué
opino ni qué concluyó nadie. Trabajás sólo vos, sin subagentes.

## Qué NO abrir

Para que la revisión sea independiente, no abras estos archivos: `review/enjambre/72_*.md`, `review/enjambre/86_*.md`,
`review/enjambre/LECTURA_coordinadora.md`, `APLICADO.md`, `TANDAS_3_A_8.md`, ni el `README.md` de la raíz. `AGENTS.md`
se carga solo y menciona el tema: no tomes de ahí ninguna conclusión, y declaralo en tu informe como límite.

## El enunciado

Está en `paper/retencion/main.tex`, líneas 172 a 291. Leelo ahí, entero. Lo que importa:

- `spr(G) = Δ(G) − δ(G)`.
- **Definición (`def:step`).** `G` admite un paso `(ρ,θ)` si hay un inducido `H` con `|V(H)| ≥ ρ|V(G)|` y
  `spr(H) ≤ θ·spr(G)`. Pendiente: `p = log(1/θ)/log(1/ρ)`.
- **Hipótesis (i) de `thm:reduction`.** Existen constantes `ρ, θ ∈ (0,1)` con `p > 1` tales que todo grafo con spread
  mayor que 1 admite un paso `(ρ,θ)`.
- **Problema (P) (`prob:P`).** ¿Existe una constante `ρ > ½` tal que todo grafo de spread `> 1` admite un paso `(ρ, ½)`?

## Los dos argumentos a revisar

Los escribieron dos sesiones distintas. Están transcriptos sin sus etiquetas.

### Argumento A

**Afirmación A.** Para todo `ρ ∈ (0,1)` y todos los enteros `0 ≤ w < s` existe `m₀ = m₀(ρ,s,w)` tal que para todo
`m ≥ m₀` hay un grafo `G` de orden `m` con `spr(G) = s` en el que todo `S ⊆ V(G)` con `|S| ≥ ρm` cumple
`spr(G[S]) > w`.

**Uso.** Dado `(ρ,θ) ∈ (0,1)²`, tomar `s = 2`, `w = 1`: `spr(H) ≤ 2θ < 2` obliga a `spr(H) ≤ 1`.

**Insumo que cita.** McKay–Wormald 1990, con el enunciado que transcribe `documentos/vara_8b_cita_2026-08-26.md` §1.
Sea `X` uniforme en los grafos de `k` vértices y `κ = √(2/π)`. Para cada constante `B` hay `C_B ≥ 1` tal que, si
`|e_v − k/2| ≤ B` para todo `v`, entonces `P(deg_X = e) ≤ C_B(κ/√k)^k`, y si además `Σe_v` es par,
`P(deg_X = e) ≥ C_B^{-1}(κ/√k)^k`.

**Prueba que da.** Sea `c = ⌊(m−1)/2⌋`. Se eligen grados `d_v ∈ {c, c+1, …, c+s}`, con cada valor tomado por
`m/(s+1) + O(1)` vértices y suma par. Sea `X ~ G(m,½)` y `D` el evento `deg_X = d`. Hay que ver que
`P(∃S malo | D) → 0`, donde `S` es malo si `|S| ≥ ρm` y `spr(X[S]) ≤ w`. Se escribe `T = V∖S`, `t = |T|`,
`k = m − t ≥ ρm`. Por el insumo, `P(D) ≥ C^{-1}(κ/√m)^m`.

*Caso A, `t ≤ T₀` (constante a fijar en B).* Se fijan `T` y el mínimo `a` de los grados de `X[S]`. Para `v ∈ S` sea
`b_v = |N(v) ∩ T|`; las `b_v` son `Bin(t,½)` independientes entre sí y de `X[S]`. En `D` y `S` malo,
`deg_S(v) = d_v − b_v ∈ {a,…,a+w}`. Condicionando en las `b_v`, la probabilidad de que `X[S]` tenga exactamente los
grados `d_v − b_v`, que distan `O(T₀+s)` de `k/2`, es `≤ C(κ/√k)^k`. Luego

    P(D, S malo con mínimo a) ≤ C(κ/√k)^k · Π_{v∈S} P(b_v ∈ d_v − {a,…,a+w}).

Para la clase `d_v = c+j` ese factor es `q_j = P(b ∈ {c+j−a−w, …, c+j−a})`. Al variar `j` en `0..s` cada valor de `b`
cae en a lo sumo `w+1` ventanas, así que `Σ_j q_j ≤ w+1`, y por la desigualdad de las medias
`Π_j q_j ≤ ((w+1)/(s+1))^{s+1}`. Cada clase conserva `≥ m/(s+1) − O(T₀+1)` vértices en `S`; el producto es
`≤ C'·((w+1)/(s+1))^m`. Además `(κ/√k)^k/(κ/√m)^m = κ^{−t}m^{t/2}(m/k)^{k/2} ≤ C''m^{T₀/2}`. Sumando sobre los
`≤ m` valores de `a` y los `≤ (T₀+1)m^{T₀}` conjuntos `T`, la probabilidad condicionada es
`≤ C'''·m^{3T₀/2+1}·((w+1)/(s+1))^m → 0`, porque `w < s`.

*Caso B, `T₀ < t ≤ (1−ρ)m`.* Se usa `C(j,⌊j/2⌋)2^{−j} ≤ 1/√(j+1)`. Se fija `T`. Los tres grupos de aristas son
independientes y se exponen en este orden:

- Dentro de `S`, vértice por vértice: dado lo anterior, el grado de `v_i` depende de `k−i` aristas nuevas y tiene que
  caer en `w+1` valores. Da `≤ k·(w+1)^k/√(k!) ≤ k(w+1)^k(e/k)^{k/2}` (el factor `k` es por `a`).
- Entre `T` y `S`: `b_v` queda determinado para cada `v ∈ S`. Da `≤ t^{−k/2}`.
- Dentro de `T`: los grados quedan determinados; de igual modo, `≤ (e/t)^{t/2}`.

Dividiendo por `P(D)`, con `≤ 2^m` conjuntos `T` y `m^{m/2}k^{−k/2}t^{−t/2} ≤ 2^{m/2}`:

    P(∃T de este tipo | D) ≤ C·m·K^m·max_t t^{−k/2} ≤ C·m·K^m·T₀^{−ρm/2},   K = 2(w+1)√(2e)/κ.

Con `T₀ = (2K)^{2/ρ}`, que depende sólo de `ρ` y `w`, queda `≤ C·m·2^{−m} → 0`.

### Argumento B

Parte en dos casos según `θ`.

*Caso `θ ≥ ½`.* Usa la construcción `H_r(G) = P4[rG, K_r[G], K_r[G], rG]` de
`documentos/factory_2026-11-11/C2/INFORME.md` (fórmulas (3) y (4)) y `documentos/factory_2026-11-11/CIERRE.md` §1.
Afirma que en `H_r(G)` todo inducido con spread `≤ θ·spr` tiene orden `≤ (θ + (1−θ)/(2r))·N`, con un término extra
`θκ_G/(2r)` (`κ_G = spr(G)/|G|`) para `G` arbitrario, y que es exacto para `G` vacío o completo. Dados `ρ > θ ≥ ½`,
toma `G = I_n` y `r > 1/(2(ρ−θ))`.

*Caso `θ < ½`.* Un grafo de spread 2 necesitaría un inducido de spread `≤ 2θ < 1`, o sea regular, de orden `≥ ρm`.
Cita el Teorema A de `documentos/objetivo_2026-11-13/A/INFORME.md`: el grafo uniforme con grados de spread `≤ 2`, no
constante y de densidad constante tiene `F < m^{2/3+δ}` con alta probabilidad.

## Qué tenés que contestar

1. **¿La hipótesis (i) es falsa tal como está escrita?** Con cuantificadores: para qué pares `(ρ,θ)`, con qué testigo y
   a partir de qué orden. Lo mismo para el Problema (P). Si alguno de los dos argumentos tiene un paso que falla o que
   falta, decí cuál es el primero y si tiene arreglo.
2. **¿A y B son dos pruebas independientes o la misma idea?** Qué insumo usa cada una, qué rango de `(ρ,θ)` cubre
   cada una por separado, y si alguna alcanza sola.
3. **¿Qué resultados del paper A dependen de (i) y cuáles siguen en pie?** Recorré `paper/retencion/main.tex` entero:
   teoremas, corolarios, problemas, la sección de experimentos y la discusión. Para cada uno: no depende, depende y
   queda vacío, o hay que reenunciarlo. Mirá también si `paper/unificado/` repite el enunciado.

## Cómo

- Sólo lectura y verificación a mano. No tomes ninguna cota como cierta porque esté citada: rehacé la cuenta desde la
  definición, o decí que no la rehiciste. Si una cita externa no la podés leer, decilo.
- Podés correr un control chico de segundos con Python de la biblioteca estándar. **Nada de cómputo pesado, ni Lean,
  ni instalar nada en esta PC.**
- No toques ningún manuscrito ni ningún otro archivo del repo. No hagas commit ni push.
- Escribí el informe en `review/2026-12-25/REVISION_paperA_hipotesis_i.md`, con Write. Que diga quién lo escribió y con
  qué modelo, qué leíste, qué rehiciste a mano y qué no, y que cierre con una línea `ESTADO: …`.
- Al terminar, entregá el informe a la coordinadora por Lienzo.
