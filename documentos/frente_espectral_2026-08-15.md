# El frente espectral: el espectro dañino es de rank polylog (Lema F.1), la partición en bloques está muerta, y la ruta es el re-centrado por pares

**2026-08-15.** El único frente externo del programa tras el gate de la Rama D
(`ramaD_gate_2026-08-15.md`): qué hacer con hosts de `B_spec` grande que pasan
normalización, gemelos y (H̄) sin dar bancos ni boost. Tres resultados: **(1)** el
espectro dañino es SIEMPRE de rank `O(log³m)` (Frobenius, una línea); **(2)** la ruta
"particionar en bloques por el perfil" está **muerta con aritmética** (`2^r` celdas);
**(3)** la ruta viva es el **re-centrado por pares**, y su punto crítico ya está
chequeado: las identidades del stack son locales y sobreviven referencias `q_{uv}`.
Etiquetas: **Probado (F.1) / Probado (los enunciados fallan de verdad en el host
difuso — no es artefacto de prueba) / MUERTA con cuenta (bloques) / Plan con primer
chequeo (re-centrado)**. Estado global: `estado_2026-08-09.md`.

## 0. Primero: el host difuso rompe los ENUNCIADOS, no sólo las pruebas

En `p_{uv} = ½ + ηv_uv_v` (η constante chica), las celdas de traza de un `L` con
`ℓ` bits se desvían del producto por la expansión cosh:
`N_τ/(mp_τ) = ½[Π(1+2ηs_v) + Π(1−2ηs_v)] = 1 + Θ(η²·(Σs_v)²)` — a `ℓ = Θ(log m)` la
desviación es **constante** (`4η²ℓ`-escala) y el χ² del sublático da `Q ~ η⁴ℓ²`, que
DOMINA al sano `2^ℓ/m = m^{c−1}` asintóticamente. ⟹ la conclusión de R′(i) (tamaños de
celda = producto) es **falsa** ahí: el régimen debe excluirse o pre-procesarse — el
frente es real.

## 1. Lema F.1 (el espectro dañino es de rank polylog) — **Probado**

> **Lema F.1.** Un spike `λ` con autovector spread desvía las celdas de un `L` de
> tamaño `ℓ` en `R² = Θ(λ²·‖w_L‖²/m²) = Θ(λ²ℓ/m²)` (típico). Para tolerancia `tol`
> por celda, los dañinos son `λ² ≥ m²·tol²/ℓ`, y como `Σᵢλᵢ² = ‖Ā‖_F² ≤ m²/4`:
> ```
> #{ spikes dañinos }  ≤  ℓ / (4·tol²)  =  O(log³ m)      (tol = 1/log m, ℓ ≤ y).
> ```
> — incondicional, para todo host. El bulk (`λ² = Θ(m)`, todo gnp vive ahí) nunca daña:
> `R² ~ ℓ/m`. ∎ (Frobenius + la cuenta de `R` por modulación de pares.)

⟹ el frente NO es "hosts con espectro grande" en general: es **una modulación de
densidad de rank `O(log³m)`**, identificable (top del espectro de `Ā`).

## 2. La ruta de bloques — **MUERTA con cuenta**

Particionar `V` por el redondeo del perfil `u ↦ (√λᵢ·wᵢ(u))_{i≤r}` y correr (RAM) en el
bloque grande: con `r = O(log³m)` dimensiones y ≥ 2 niveles por dimensión, el número de
bloques es `≥ 2^r = e^{Θ(log³m)} ≫ m` — no queda ningún bloque de tamaño `m^{1−o(1)}`.
Sólo funcionaría para `r = O(1)` spikes, que no es lo que F.1 garantiza. **Enterrada.**

## 3. La ruta viva: re-centrado POR PARES — **Plan, con el primer chequeo hecho**

Referencia corregida: `q_{uv} := q̄ + (Π_r Ā)_{uv}` con `Π_r` la proyección al top-rank
de F.1; residual `Ā′ = Ā − Π_rĀ` con todos los spikes bajo el umbral dañino ⟹
`B_spec`-efectivo del residual dentro de la tolerancia de la cadena (`≤ m^{ε₀}`).

- **El punto crítico, chequeado**: la identidad χ² del sublático (L2.1) usa
  `1 + z_v(1)z_v(0) = 0`, que vale para **cualquier** centrado por par
  `z_v(u) = (x − q_{uv})/σ_{uv}` — la anulación en trazas distintas es local. Ídem el
  binomio del rebanado (`Σ_u ε_v(u) = 0` se re-define con `q_{uv}`) y los kernels de
  BK-K (Gram de columnas centradas — el centrado por pares es un Gram igual). **Las
  identidades del stack son locales: sobreviven.**
- **La carga real (lo que hay que re-derivar)**: las referencias de producto
  (`μ_π`, `p_τ`, las ventanas de (SMOOTH)) pasan de por-vértice a por-par — los conteos
  de ventana con `q_{uv}` en banda. La evidencia previa juega a favor: (RQ1) verificó el
  ratio EXACTO en toda la banda homogénea y (RQ2) el inhomogéneo extremo — la
  maquinaria de P1 ya es paramétrica en `q`.
- **La banda**: si la modulación `(Π_rĀ)_{uv}` saca a `q_{uv}` de la ventana
  `[0,456, 0,544]`, ESO es estructura de densidad constante ⟹ la dicotomía perfil/boost
  clásica la come (candidatos con desviación constante). El re-centrado sólo necesita
  cubrir modulaciones DENTRO de la banda — exactamente el régimen difuso.

## 4. El enunciado que el frente debe entregar

> **(F-recentrado)**: para todo host post-AKS existe una referencia de rank
> `O(log³m)`-corregido `q_{uv}` en banda tal que el stack entero (χ²/R′, BK-K, B.1/B.2,
> H-cola, ensamble) corre con esa referencia y `B_spec`-residual `≤ m^{ε₀}` — o bien la
> modulación sale de banda y la dicotomía clásica dispara.

Con (F-recentrado): **(RAM) queda incondicional** (la clase de nivel ≤ 2 se descarga:
gemelos y (H̄) ya estaban, `B_spec` por acá), y el companion `δ′` de los bancos también.
Es una re-derivación mecánica larga (las identidades sobreviven; las referencias se
re-parametrizan), no una idea nueva — pero es EL trabajo grande que queda, y esta nota
deja el objeto exacto: rank polylog, dentro de banda, con F.1 como techo del daño.

## 5. Estado propio

```
Los enunciados fallan en el difuso        PROBADO (cosh: desviación 4η²ℓ, constante)
Lema F.1 (rank dañino ≤ ℓ/(4tol²))        PROBADO (Frobenius, una línea)
Ruta de bloques                           MUERTA (2^r con r = polylog)
Ruta re-centrado por pares                PLAN — identidades locales chequeadas ✓;
                                          carga = referencias por-par (género RQ1/RQ2)
(F-recentrado)                            EL enunciado del frente — última pieza para
                                          (RAM) incondicional
```

El estado global vive en `estado_2026-08-09.md`.
