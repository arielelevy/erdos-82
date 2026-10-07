# O2 — Extremales computacionales: minimizadores de F, estructura, y adversario de los blancos del equipo

> **Procedencia**: O2 (Claude Opus 5.5), equipo 2026-10-07, dos tramos (headless + Lienzo). **SIN GATE.**
> Código en `codigo/equipo_2026-10-07/O2_*`; grafos y logs en `codigo/equipo_2026-10-07/O2_extremales/`.
> Etiquetas: **Probado** (cuenta escrita acá), **Medido** (cómputo exacto, n chico), **Abierto**.

## 0. Instrumentos

| instrumento | qué hace | validación |
|---|---|---|
| `O2_F.jl` | F(G) exacto por B&B con bitsets (n ≤ 64), propagación por grado d; conteo exacto de regulares por tamaño | 0/400 vs fuerza bruta n ≤ 13 (`O2_extremales/validar.log`) |
| `O2_certificar.py` | **independiente** (CP-SAT, no importa los .jl): testigo SAT de tamaño F y **UNSAT en F+1 para todo d**, por decisión; timeout = «SIN DECIDIR»; recuenta T0, T1 y perfil | 9/9 minimizadores certificados, 0 timeouts (`certificados.jsonl`) |
| `O2_tabu.jl`, `O2_escalera.jl` | tabú (estilo Exoo) con energía `E = Σ_{s>t} 2^{s−t−1} N_s` (todos los tamaños), delta exacto por par; escalera n→n+1 | delta vs E_tot y E_par vs fuerza bruta: 0 fallas |
| `O2_estructura.py` | α, ω, B_G(s) = máx \|U\| con spread(G[U]) ≤ s, todos EXACTOS (CP-SAT OPT); espectro | — |
| `O2_xor.jl` | ternas XOR T0/T1 y perfil C3(h); recocido de R | ternas vs fuerza bruta 300/300 |
| `O2_fibra.jl`, `O2_fibra_cons.jl` | ρ = fᵀAf/Σf² (f = d − d̄) en la fibra {deg = d} por switches dobles; extremos libre y restringido a F ≤ F₀+δ, apareados por semilla | grados preservados (assert) |

⚠ Retirados: dos edgelists `G_tabu_n20_t5_*_F9` (hechos con una versión vieja de `O2_tabu.jl`, editada después de la corrida; el código actual no reproduce la deriva) → `O2_extremales/obsoletos/`.

## 1. f(n) por construcción — **Medido** (cotas SUPERIORES, no valores de f)

| n | 16 | 17–19 | 20–26 |
|---|---|---|---|
| F del mejor grafo (certificado) | 4 | 5 | 6 |
| log₂ n | 4,0 | 4,1–4,2 | 4,3–4,7 |
| √n | 4,0 | 4,1–4,4 | 4,5–5,1 |

Fallas declaradas: el tabú no logra F=4 en n=17–19 ni F=5 en n=20–26 (60 s por intento, `bestE` > 0): una falla no certifica imposibilidad. Los minimizadores de n=17–26 salen de una sola escalera (semilla 1); falta replicarla con otras semillas.
Los cocientes F/log₂n y F/√n están entre 1,0 y 1,3: **no se distinguen a este n**.
Referencia a igual n: F(G(n,½)) ≈ 0,4n (n=20: 9–10; n=24: 10–12; n=40: 15–16).

## 2. Estructura de los minimizadores — **Medido**, n = 16–24, todo exacto

- **F = α = ω** en los 9: el regular inducido máximo es una clique o un independiente (testigo CP-SAT con d = 0). La cota de Ramsey está saturada.
- Densidad ≈ ½. **Spread de grados ≈ 0,6n** (dmin 2–6, dmax ≈ 0,75n). λ₂ ≈ 3, λ_min ≈ −4.
- **Perfil de grados lineal**: con los grados ordenados, q_i ≈ 0,22 + 0,56·(i/n), residuo rms 0,03. Es el perfil aditivo de Dyson–McKay (p_ij = (a_i+a_j)/2, a_i = i/n), que da 1/4 + i/(2n). El tabú lo encontró partiendo de G(n,½). corr(A_ij, d_i+d_j) ≈ 0,49.
- **Control apareado** (200 semillas, `modelos.log`): F medio a n=24 vale 10,7 en gnp, **8,9 en DM aditivo** y 10,8 en AKS producto. El tabú llega a 6, por debajo del mínimo DM de las 200 muestras (8). Lectura: perfil DM + estructura extra que satura F = hom.
- **B_G(1)** (pedido de C3), OPT: 8, 8, 9, 9, 9, 10, 10, 11, 12 para n = 16..24, o sea **≈ n/2**. Controles a n=24: gnp 14–15, DM 11–12. B_G(⌊spr/2⌋) ≈ 0,8n.
- **XOR**: T0 = T1 = 0 en todos. La banda baja está casi vacía: C3(4) ≤ 26 y el primer peso no nulo es h = 3.

## 3. Poder de los tests sobre ternas XOR — **Probado** (3 líneas)

Dado {x,y}, la fila r_z = r_x⊕r_y sólo aparece en la clase de multiplicidad de ese vector (≤ μ ≤ α ≤ F). Entonces 3T ≤ C(n,2)·μ.
**En twin-free, 6(T0+T1) ≤ n(n−1)**, así que R := 6(T0+T1)/(nF²) ≤ (n−1)/F².
⟹ La forma «nF²» sólo dice algo cuando F² < n−1. Ningún grafo construible hoy está en ese régimen: a n ≤ 26 el mínimo es F ≥ 4–6 y F(gnp) ≈ 0,4n.
Para la banda: C3(h) ≤ C(n,3), así que «C3(h) ≤ c·nF²(h+1)²» es trivial salvo que F(h+1) < n/√(6c).
Filtro de grado bajo (la candidata con factor (h+1)² lo **sobrevive**): |r_x⊕r_y⊕r_z| ≤ d_x+d_y+d_z, y L = {d_v ≤ h/3} cumple |L| ≤ (h/3+1)α. Ese mecanismo sólo rompe la cota si hF ≳ 160n. En cambio, una cota sin ningún factor en h es falsa (grafos ralos, h lineal).
Reformulación: twin-free sin aislados ⟹ inducido de Sp(2r,2) (Godsil–Royle). En el embebido mínimo, T0+T1 = #rectas {u, v, u+v} ⊂ U: las isotrópicas son T0 y las hiperbólicas T1. Sp(6,2) completo: T0 = 315, T1 = 336, α = 7, 6T0/(nα²) = 0,612.

**Entierro de instrumento**: el recocido que maximiza R perdió contra su control azar (0,046 contra 0,09 en arranques Sp, n=24), así que sus números no se leen. Y por lo anterior, el test es vacío a n ≤ 24.
**Sp(2r,2) aleatorios** (pedido de O1; `sp_aleatorio.jsonl`): F mayor que G(n,½) a igual n (n=24: 12–15 contra 10; n=32: 13–19 contra 12–14), R ≤ 0,05, banda h = 1..4 vacía (los pesos no nulos son ~|U|/2). Son malos adversarios a este n.

## 4. fᵀAf en la fibra {deg = d} (COORD 21:45, Lema 4.5 de paper A) — **Medido**

- Predicción fijada antes de medir: Chung–Lu, ρ_típico ≈ Var(d)/d̄ > 0. **Falló**: la media de la fibra da ρ ≈ −0,1…−1,3 (sd ≈ 0,5). Lectura **post hoc**: en densidad ½ la fibra es aditiva (modelo β linealizado), p_uv ≈ ½ + (g_u+g_v)/2, lo que da ρ ≈ −½ + O(·), **constante**. Coincide con la nota vieja: para un A particular el costo es O(L²).
- Los minimizadores son **típicos** en su fibra: su ρ queda a ≤ 1 sd de la media.
- **Extremos de la fibra sin restricción**: ρ ∈ [−7, +6] a n = 16–26, con **F = 8–14**, contra F = 4–6 del minimizador de la misma secuencia de grados (en los controles gnp, 12–14).
- **Extremo restringido** (`cons_*.jsonl`, 60.000 pasos, cadena apareada):

| n | F₀ | ρ₀ | libre [máx, mín] (F) | δ=0: F ≤ F₀ | δ=2: F ≤ F₀+2 |
|---|---|---|---|---|---|
| 16 | 4 | −0,44 | [3,92 (8), −3,45 (9)] | [−0,24, −0,44] | [2,30, −2,89] |
| 20 | 6 | −0,67 | [2,99 (10), −5,32 (10)] | [0,40, −2,17] | [2,71, −4,94] |
| 24 | 6 | −1,54 | [2,31 (10), −6,33 (10)] | [−1,54, −1,62] | [1,38, −4,72] |

  ⚠ Con δ=0 la cadena queda casi congelada (≈1.000–1.600 rechazos por F). El rango chico es una **cota inferior de búsqueda**, no una restricción probada. Con δ=2 se alcanza el 70–93 % del extremo libre ya con F = 8.
- Lectura: a n ≤ 24 el peor A de la fibra tiene F ≈ 10 contra 6. Pero F₀ y F₀+2 son toda la escala disponible, así que **el escalado que pide (★), Θ(k) contra O(1) bajo F ≤ L log m, no se decide a este n**. Además, |ρ| extremo libre crece aproximadamente como 0,25n.

## 5. Abierto / próximo paso recomendado

1. (★) con poder: hace falta n ≥ 48 con F chico y F exacto en cada paso. El B&B tarda ~70 s a n=48 en gnp: es trabajo de VM, o bien un evaluador incremental de F (sólo re-verificar los regulares que tocan el switch).
2. Teórico, lo más prometedor que sale de los datos: en la fibra **aditiva** el término no aditivo tiene media −Σf²/2 (constante). El Lema 4.5 pide controlar la **desviación** de fᵀAf sobre la fibra, y los extremos de la fibra tienen F ≈ 2× el típico. Un enunciado de la forma «|fᵀAf + Σf²/2| ≥ t·Σf² ⟹ existe un regular inducido de tamaño ≥ g(t)» sería el (★). Conviene probarlo primero en el modelo aditivo.
3. Escalera de f(n) más allá de n = 26 con tiempo por intento creciente (sólo da cotas superiores).
