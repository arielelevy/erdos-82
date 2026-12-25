# Encargo 42 · Hacia `F(n) ≥ n^c` por afuera: ruta por simetría y filtro de entropía

24/12/2026 · frente 42 del enjambre (tanda 3, objetivo `17442acd`). Autor: una sesión de Claude Opus, sola, sin
subagentes. **Sin gate.** Papel más un control exhaustivo de segundos (§6). `~/howe82` existe; no se usó (la ruta no
pasa por la prueba formal).

## 0. Resumen

| # | Enunciado | Etiqueta |
|---|---|---|
| S | **Ruta S (simetría global):** llevar el principio **O** de 07 (órbitas propias de `Aut`) de los transitivos a todo grafo: buscar `S` y `K ≤ Aut(G[S])` con una órbita de orden `n^c` | propuesta |
| L-S | Primer lema de S: existe `c > 0` tal que todo grafo de `n` vértices tiene un inducido vértice-transitivo de orden `≥ n^c` | **REFUTADO** (§3): en `G(n,½)`, a.a.s. todo inducido con un automorfismo sin puntos fijos tiene `< 4 log₂ n + 6` vértices |
| E | **Filtro de entropía.** Si una familia `𝒫` de grafos etiquetados cumple `log₂|𝒫_m| ≤ (1−η)·C(m,2)`, entonces en `G(n,½)` a.a.s. no hay inducido en `𝒫` de orden `≥ (2/η)(log₂ n + 1) + 1` | **PROBADO** (§4), elemental |
| E′ | Consecuencia: toda ruta que certifique la regularidad por pertenencia de `G[S]` a una familia `𝒫 ⊆ {regulares}` y que deba valer en todo grafo necesita `log₂|𝒫_m| ≥ C(m,2) − O(m log m)` en `m = n^c` | **PROBADO** (§4) |
| — | Qué ruta sobrevive al filtro | **ABIERTO**; queda dicho cuál es el sublema (§5) |

La ruta S es nueva en el repo como enunciado global: 07 la usa sólo dentro de los transitivos (B5–B7, D₀, Sylow) y
prueba su techo `|M|` sólo en circulantes primos (07 §3.1). Acá se refuta en general y por una razón que entierra de
un golpe a toda una familia de rutas (E). Lo que queda vivo después del filtro es, otra vez, la barrera `k`-local.

## 1. Qué queda prohibido (lectura de MAPA, PARA_EL_QUE_SIGA, 06, 07 y 13)

1. **Toda ruta que herede de Ramsey / `hom`**: capada en `2 log₂ n` (PARA_EL_QUE_SIGA §0). Prömel–Rödl idem.
2. **Densidad** (F-DENS ⟺ #82 por `G ⊔ Ḡ`; bajo `F < n^c` la densidad puede ser `n^{−a}`: 06 §1.2, §1.6).
3. **Conteos aditivos globales** (testigo de C3, `n = 6`) y asortatividad / selector global (filtro de 4 operaciones).
4. **Halving por bisecciones iguales** (`C3 ∪ C_{2^h−3}`) y **halving bilateral con retención constante**: barrera
   `H_r`, retención `≤ ½ + 1/(2r)` (P1 del informe P; `P_L` de pareja fija ⟺ #82).
5. **Enunciados puntuales sensibles a gadgets** (filtro del injerto, 07/10); bajo `F < n^c` el injerto admite `n^c`
   vértices arbitrarios (06 §1.8).
6. **Reducción a primos**: bajo `F < n^c` sólo fuerza primos de orden `O_c(1)` (06 §3); L1′ en primos da sólo
   `exp(Ω(√(ln n ln ln n)))` (06 §5.2). Los corolarios de E₁ y (P) son falsos para `c > c*` (06 §2).
7. **Diversidad de Bukh–Sudakov** y **reservorio rico con `ρ` constante**: piden `hom ≤ C log n` (06 §1.3, §5.5).
8. **Productos y sustituciones** no bajan ni suben el exponente (13, Lema P; `F(Q[H]) ≥ F(Q)F(H)`).
9. **Q_lin / Q_mult / P4**: son equivalencias con `f(n) ≥ cn^γ` o con #82, no escalones (informe P, P3–P4).
10. **Órbitas en orden primo** (techo `|M|`, 07 §3.1), **C₀** (homogéneos `p^δ` en circulantes de pocos tramos,
    refutado), **EST sin spread**, **COLAPSO A1**, **cota 3/5 en cografos**, **«toda obstrucción es sustitución»**,
    y las 16 herramientas de `nota_structural_intractability` (contenedores, entropía, graphons, DRC, …).

## 2. La ruta S en cinco líneas

1. Todo lo que el repo prueba con exponente `½` en transitivos (07: Sylow, Hall, Cayley) sale del principio **O**:
   una órbita de un grupo de automorfismos induce un regular.
2. Ruta: en un grafo arbitrario, buscar un inducido `G[S]` con mucha simetría y tomar una órbita.
3. No es densidad, ni conteo aditivo global, ni halving, ni primos, ni Ramsey (una órbita no tiene por qué ser
   homogénea), ni sensible a gadgets puntuales (la órbita vive en un inducido, no en `G`).
4. Primer lema L-S: inducido vértice-transitivo de orden `n^c` en todo grafo. Daría `F(n) ≥ n^c` de inmediato.
5. **Se refuta en §3**, y la refutación se generaliza (§4) a todo certificado de baja entropía.

## 3. Refutación de L-S

**Lema 3.1 (Jordan, prueba incluida) · PROBADO.** Si `K` actúa transitivamente sobre `O` con `|O| = m ≥ 2`, algún
`σ ∈ K` no tiene puntos fijos en `O`.
*Prueba.* Burnside: `(1/|K|) Σ_{g∈K} fix(g) = #órbitas = 1`. Como `fix(id) = m ≥ 2 > 1`, algún `g` tiene
`fix(g) < 1`, o sea `0`. ∎

**Observación 3.2 · PROBADO.** Si `K ≤ Aut(G[S])` tiene una órbita `O`, entonces `G[O]` es inducido en `G`, `K`
restringido a `O` está en `Aut(G[O])` y es transitivo. Así toda instancia de **O** (sobre cualquier inducido) produce
un inducido vértice-transitivo, y por 3.1 un inducido `G[O]` con un automorfismo sin puntos fijos.

**Lema 3.3 · PROBADO.** Sea `σ` una permutación sin puntos fijos de un conjunto `O`, `|O| = m`. El número de órbitas
de `⟨σ⟩` sobre los pares no ordenados de `O` es `≤ C(m,2)/2 + m/4`.
*Prueba.* Un par `{x,y}` es fijo por `σ` sólo si `σx = y` y `σy = x` (no hay puntos fijos); esos pares son disjuntos,
luego hay `≤ m/2`. Las demás órbitas tienen tamaño `≥ 2`. Total `≤ m/2 + (C(m,2) − m/2)/2`. ∎

**Teorema 3.4 · PROBADO.** En `G(n,½)`, con probabilidad `≥ 1 − 2^{−4 log₂ n − 5}`, ningún inducido de orden
`m ≥ 4 log₂ n + 6` admite un automorfismo sin puntos fijos. En particular, a.a.s. el mayor inducido vértice-transitivo
de `G(n,½)` tiene `< 4 log₂ n + 6` vértices, y L-S es falso para todo `c > 0` (para `n` grande).
*Prueba.* Para `O` y `σ` fijos, «`σ ∈ Aut(G[O])`» exige que la indicadora de arista sea constante en cada órbita de
pares: probabilidad `2^{−(C(m,2) − #órb)} ≤ 2^{−C(m,2)/2 + m/4}` (3.3). Unión sobre `O` (`≤ n^m/m!`) y `σ` (`≤ m!`):

    P(∃ O, σ) ≤ n^m · 2^{−m(m−1)/4 + m/4} = 2^{m(log₂ n − (m−2)/4)}.

Si `m ≥ 4 log₂ n + 6`, entonces `(m−2)/4 ≥ log₂ n + 1` y el exponente es `≤ −m`; sumando en `m ≥ m₀ = ⌈4 log₂ n + 6⌉`
queda `≤ 2^{1−m₀} ≤ 2^{−4 log₂ n − 5}`. ∎

**Lectura.** `F(G(n,½)) = Θ(n^{2/3})` (KSW, cita sin leer por mí) pero la simetría inducida es logarítmica: la ruta S
no ve los regulares que existen. El techo `|M|` de 07 §3.1 no es un accidente de los circulantes primos.

## 4. El filtro de entropía (la razón general)

Sea `𝒫` una familia de grafos etiquetados cerrada por isomorfismo y `𝒫_m` los que tienen conjunto de vértices `[m]`.

**Lema E · PROBADO.** Si `log₂|𝒫_m| ≤ C(m,2) − m·β_m` para todo `m ≥ m₀`, entonces
`E #{S : |S| = m, G(n,½)[S] ∈ 𝒫} ≤ 2^{m(log₂ n − β_m)}`.
En particular, si `log₂|𝒫_m| ≤ (1−η)C(m,2)` (o sea `β_m ≥ η(m−1)/2`), a.a.s. no hay inducido en `𝒫` de orden
`≥ (2/η)(log₂ n + 1) + 1`.
*Prueba.* `C(n,m)·|𝒫_m|·2^{−C(m,2)} ≤ n^m·2^{−mβ_m}` (primer momento). Con `β_m ≥ log₂ n + 1` cada término es
`≤ 2^{−m}` y la cola de la suma tiende a 0. ∎

**Corolario E′ · PROBADO.** Si una ruta garantiza en **todo** grafo de `n` vértices un inducido regular de orden
`m = n^c` que además pertenece a `𝒫`, entonces `β_m ≤ log₂ n + 1 = (1/c)log₂ m + 1`, es decir
`log₂|𝒫_m| ≥ C(m,2) − (1/c + o(1))·m log₂ m` en esos `m`. (Aplicar E a `G(n,½)`.)

Comparación: los regulares etiquetados de `m` vértices son `2^{C(m,2) − (½+o(1)) m log₂ m}` (McKay–Wormald, dado por
bueno, no releído); el `½` es el de Lema U de 13. E′ pide que `𝒫` pierda a lo sumo un factor `m^{O(m)}` sobre todos
los grafos: del mismo orden que los regulares mismos.

**Lo que E entierra (con el `η` o `β` de cada uno; cuentas mías, refutables una por una):**

| Certificado `𝒫` | `log₂|𝒫_m|` | Tope en `G(n,½)` |
|---|---|---|
| vértice-transitivo / órbita de un grupo (ruta S, principio **O**) | `≤ C(m,2)/2 + m/4 + log₂ m!` (por 3.1 y 3.3) | `< 4 log₂ n + 6` |
| circulante / Toeplitz / Cayley sobre un grupo dado | `≤ m + log₂ m!` | `O(log n)` |
| cografo, sustitución iterada, ancho modular `≤ s` fijo | `O(m log m)` | `O(log n)` (06 §5.2 ya lo dice para cografos) |
| producto lexicográfico `Q[H]`, `|Q| = a, |H| = b ≥ 2`, `ab = m` | `≤ C(a,2) + C(b,2) + log₂ m! ≤ m²/8 + O(m log m)` | `O(log n)` |
| ⚠ sustitución **general** `Q[M_1,…,M_a]` | hasta `C(m−1,2) + O(m log m)` (un módulo de `m−1` vértices) | **no la filtra**: E no entierra «tener un módulo»; sí la sustitución balanceada |
| unión de cliques iguales + matching (P7), bipartito con lados independientes biregular | `≤ m²/4 + O(m log m)` | `O(log n)` |
| partición en `q` clases con todos los bloques (dentro y entre clases) homogéneos | `≤ m log₂ q + q²` | `O(log n)/η` mientras `q² ≤ (1−η)C(m,2) − m log₂ m` |
| partición equitativa **sin** bloques homogéneos (B4, SRG) | sin cota: incluye a todo regular (`q = 1`) | **no la filtra** |

Nota: E **no** dice nada de `F` de esos grafos; dice que una ruta que sólo produce esos certificados no puede pasar de
`O(log n)` en `G(n,½)`, donde `F` es `n^{2/3}`. Es un filtro sobre métodos, no sobre grafos.

## 5. Qué sobrevive y cuál es el sublema

Por E′, una ruta a `n^c` que valga en `G(n,½)` tiene que producir regulares **genéricos** (entropía `C(m,2) −
O(m log m)`). Los únicos mecanismos conocidos que lo hacen son de segundo momento sobre un modelo de aristas
independientes (KSW; N y su barrera B de 13). Para un grafo determinista eso pide una dicotomía:

**Sublema D (ABIERTO).** Existe `c > 0` tal que todo grafo `G` de `n` vértices (a) contiene un bloque `B`,
`|B| ≥ n^c`, cuyos conteos de patrones de orden `k = |B|^{c'}` coinciden con los de un modelo de aristas
independientes con `p_e ∈ [p₀,1−p₀]` y oscilación (OSC) de 13 §4.1, a factor `e^{O(k)}`; o (b) contiene un inducido
regular de orden `n^c` por estructura.

(a) es exactamente la barrera `k`-local del repo (`OBJETIVO.md` del 13/11; (IND-D)/(HEAVY) de RAM), ahora a escala
`k = n^{c'}`. Por E, la rama (b) no puede ser «estructura de baja entropía» en el sentido de §4 si se espera que (a)
cubra a `G(n,½)`; no veo cómo enunciar (b) sin volver a Ramsey. **Primer paso que falta:** (a) para un solo bloque
en grafos deterministas sin hipótesis de `hom`.

## 6. Testigos, uno por uno

L-S ya cae con `G(n,½)`, que no está en la lista. Igual se recorren los cinco, para ver dónde la ruta S acierta y
dónde no.

- **Paley `P_q`.** Es Cayley sobre `F_q`, así que es vértice-transitivo y la ruta da `F = q`. Acá sobrevive (es
  trivial). PROBADO.
- **Circulantes primos `R`.** Igual: `F(R) = p`. En `R − v` (Q₀) el techo es `|M|` (07 §3.1, módulo Burnside). Para
  `C` genérico, `M = {±1}` y la ruta da 2. Es coherente con 3.4. Se cita, no es mío.
- **`G ⊔ Ḡ` con `G = G(n,½)`.** **PROBADO:** a.a.s. todo inducido vértice-transitivo de `X = G ⊔ Ḡ` tiene
  `< 8 log₂ n + 12` vértices.
  *Prueba.* Sea `X[O]` VT y `O = O₁ ⊔ O₂` según las copias. No hay aristas entre copias, así que cada componente de
  `X[O]` vive en una sola copia. En un grafo VT, `Aut` permuta las componentes transitivamente. Por eso todas son
  isomorfas y VT, y `G[O₁]` (unión disjunta de componentes isomorfas VT) es VT. Lo mismo vale para `Ḡ[O₂]`.
  `Ḡ` también tiene ley `G(n,½)`. Aplicando 3.4 a `G` y a `Ḡ` (unión de dos eventos de probabilidad `o(1)`), queda
  `|O_i| < 4 log₂ n + 6`. ∎
  La ruta no pasa de logaritmos, aunque `F(G ⊔ Ḡ) ≥ F(G(n,½))`, que es `n^{2/3}` según KSW (cita sin leer por mí).
- **`Q_t[G]`.** Observación, sin cota superior. `Aut(Q_t)` actúa en diagonal, permutando módulos que son copias de
  `G`. Si `Q_t` es circulante, las órbitas de esa acción tienen tamaño `t` y dan un regular de orden `t`. Eso es
  `F(Q_t)` como mucho, no `F(Q_t)·F(G)`, que sí da el Lema P de 13. **No probé** que `Aut(Q_t[G])` no tenga órbitas
  mayores; con `G = G(m,½)` y `Aut(G)` trivial, lo espero.
- **Host código-ventana** (`documentos/COLAe_sintesis_2026-09-02.md`). No lo examiné. **No afirmo nada.**

## 7. Control (segundos, local, un núcleo)

Exhaustivo en `m ≤ 6`. Verifica Lema 3.3 (máximo de órbitas sobre pares, sobre todos los desarreglos) y la cota de
unión de 3.4: la fracción de grafos etiquetados sobre `[m]` con algún automorfismo sin puntos fijos tiene que ser
`≤ m!·2^{−C(m,2)/2+m/4}`. No prueba nada asintótico.

```python
import itertools, math
for m in range(2,7):
    pairs=list(itertools.combinations(range(m),2)); idx={p:i for i,p in enumerate(pairs)}
    ders=[s for s in itertools.permutations(range(m)) if all(s[i]!=i for i in range(m))]
    def orbits(s):
        seen=set(); c=0
        for p in pairs:
            if p in seen: continue
            c+=1; q=p
            while q not in seen:
                seen.add(q); q=tuple(sorted((s[q[0]],s[q[1]])))
        return c
    mo=max(orbits(s) for s in ders)
    assert mo <= len(pairs)/2 + m/4, (m,mo)
    masks=[[idx[tuple(sorted((s[a],s[b])))] for (a,b) in pairs] for s in ders]
    cnt=0
    for E in range(1<<len(pairs)):
        for mp in masks:
            if all(((E>>i)&1)==((E>>mp[i])&1) for i in range(len(pairs))): cnt+=1; break
    frac=cnt/2**len(pairs); bound=math.factorial(m)*2**(-len(pairs)/2+m/4)
    print(m,"max_orb",mo,"cota",len(pairs)/2+m/4,"frac_con_desarreglo=%.4g"%frac,"cota=%.4g"%bound, frac<=bound)
```

Salida:

```
2 max_orb 1 cota 1.0 frac_con_desarreglo=1 cota=2 True
3 max_orb 1 cota 2.25 frac_con_desarreglo=0.25 cota=3.568 True
4 max_orb 4 cota 4.0 frac_con_desarreglo=0.5 cota=6 True
5 max_orb 3 cota 6.25 frac_con_desarreglo=0.07227 cota=8.919 True
6 max_orb 9 cota 9.0 frac_con_desarreglo=0.1731 cota=11.25 True
```

El Lema 3.3 es exacto en `m = 4` y `m = 6`: lo alcanza un producto de transposiciones. A estos tamaños la cota de
unión es floja, como corresponde.

## 8. Informe en la forma pedida

**Qué queda probado** (todo sin gate).
1. Lema 3.3, Teorema 3.4 y el testigo `G ⊔ Ḡ` (§6). La ruta S (órbitas de automorfismos de inducidos, que generaliza
   el principio **O** de 07) no pasa de `4 log₂ n + 6` en `G(n,½)`, ni de `8 log₂ n + 12` en `G(n,½) ⊔ co-G(n,½)`.
   **L-S queda REFUTADO.**
2. Lema E y Corolario E′. Ninguna ruta que certifique la regularidad por pertenencia a una familia de entropía
   `≤ (1−η)C(m,2)` pasa de `O(log n/η)` en `G(n,½)`. Una ruta a `n^c` necesita certificados de entropía
   `C(m,2) − O_c(m log m)`. La tabla de §4 lista lo que este filtro entierra y lo que no: la sustitución general y
   las particiones equitativas sin bloques homogéneos no las filtra.

**Qué no.**
- Ninguna ruta viva hacia `n^c`. El sublema D (§5) está abierto y es la barrera `k`-local del repo a otra escala;
  no es un escalón nuevo.
- `Q_t[G]` y código-ventana: sin cota (§6).
- No busqué en la literatura si el Teorema 3.4 está publicado (es probable; es la cuenta estándar de
  Erdős–Rényi sobre asimetría de grafos aleatorios). **No reclamo novedad.** Lo nuevo para el repo es usarla como
  entierro de la ruta por órbitas y del filtro E sobre métodos.

**Leído y dado por bueno.** Leído: cabecera de `AGENTS.md`, cabecera de `MAPA.md`,
`historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md`, informes 06, 07 y 13 del enjambre, `LEEME.md`,
`caminos_nuevos_2026-12-14.md` y el informe P (P1–P7). Dado por bueno, sin releer la fuente: KSW
(`F(G(n,½)) = Θ(n^{2/3})`, que sólo se usa en comentarios) y McKay–Wormald (cuenta de regulares, sólo en un
comentario). Burnside (lema de conteo de órbitas) es estándar y está probado en una línea dentro de 3.1.

**Primer paso que falla o falta.** En la ruta S, el primer paso que falla es L-S mismo (Teorema 3.4). Después del
filtro, lo que falta es el sublema D(a): equidistribución `k`-local, a escala `k = n^{c'}`, de un bloque de un grafo
determinista sin hipótesis de `hom`.

**Siguiente paso concreto.**
1. Que otro agente revise 3.3, 3.4, E y el testigo `G ⊔ Ḡ` (son cuentas de primer momento: media hora).
2. Pasar las rutas abiertas del repo por el filtro E. Primero, la clase de pocos tramos de 07 §3.3 (Toeplitz de
   dígitos): su certificado (producto de regulares de los `Γ_i`) tiene entropía `≈ Σ C(|X_i|,2)`, muy por debajo de
   `C(m,2)`. Pero sólo se pide en circulantes primos, no en `G(n,½)`, así que E no la entierra. Hay que decir si la
   misma cuenta, restringida a circulantes aleatorios, la entierra o no.

ESTADO: REFUTADO — la ruta por simetría (órbitas de automorfismos de inducidos, extensión global del principio O) cae: en `G(n,½)` todo inducido vértice-transitivo tiene menos de `4 log₂ n + 6` vértices. El filtro de entropía E extiende el entierro a todo certificado de entropía `≤ (1−η)C(m,2)`.
