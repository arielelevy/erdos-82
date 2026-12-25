# 122 · Estado público del problema 82 de Erdős

24/12/2026. Autor: frente 122 (`claude-opus-5-6`), en tres sesiones (la primera se cortó por límite de uso). Es una
lectura de fuentes públicas: no opina sobre la corrección de ninguna prueba.

**Respuesta corta.** Los dos catálogos que se pudieron leer siguen marcando #82 como abierto y no registran la prueba
formal de `F(n)/log n → ∞`. No encontré ninguna tasa explícita superlogarítmica propuesta para el caso regular exacto.
La página de erdosproblems.com dio 403: su marca actual y sus comentarios de diciembre **no se leyeron**.

## Cómo se leyó

- **[F]**: la fuente respondió 200 y el lector web transcribió el texto o los campos. Ese lector es técnicamente un
  agente auxiliar, porque no hay lectura web directa: es un desvío de «sin subagentes», usado sólo para abrir páginas.
- **[B]**: resumen del buscador, sin abrir la página. Fuente secundaria; no sirve como cita.
- **[R]**: informe anterior de este repo, sin releer la fuente acá.
- **[X]**: no se pudo abrir.

Salvo indicación, todo se consultó el 24/12/2026.

## 1. erdosproblems.com

- `https://www.erdosproblems.com/82`: **[X]**, HTTP 403, un intento. No se buscó rodearlo con espejos.
- `https://www.erdosproblems.com/forum/thread/82`: no se intentó abrir, por ser el mismo sitio. Sólo **[B]**, dos búsquedas:
  - El enunciado pide probar `F(n)/log n → ∞` y recuerda que Ramsey da `F(n) ≫ log n`.
  - El mensaje más nuevo que el buscador fechó es del 14/08/2026: Dyson y McKay tienen `G(k) ≥ (1/(2e) − o(1))k²`, o sea
    `F(n) ≤ (√(2e)+o(1))√n`. Es un **techo**.
  - Otros comentarios, sin fecha en el resumen: valores chicos (`G(7) ≥ 30`); una reducción a grafos con `ω(G) → ∞`; y
    el resultado condicional de arXiv:2608.08169 para grafos aleatorios por tipos.
  - No apareció ningún comentario sobre la prueba formal, ni una tasa. **No prueba que no los haya:** la copia del
    buscador puede ser anterior a diciembre.

## 2. Base de datos pública del sitio (`teorth/erdosproblems`)

**[F]** `data/problems.yaml`, rama `main`, entrada `number: "82"`. Campos leídos:

| Campo | Valor | `last_update` |
|---|---|---|
| `informal_status.state` | `"open"` | 2025-08-31 |
| `status.state` | `"open"` | 2025-08-31 |
| `formal_status.state` | `"unformalized"` | no tiene |
| `formalized.state` | `"yes"` | 2026-01-17 |
| `forum.posts` | 24 | no tiene |

- No hay campo `comments` ni `proof_claims` en esa entrada.
- `formalized: yes` lleva la fecha en que `formal-conjectures` incorporó el **enunciado** (17/01/2026). Interpreto que
  habla del enunciado y no de una prueba; no leí la documentación del campo.
- El archivo está activo: último commit visto, 24/12/2026 04:20 UTC. De los 11 commits visibles (23 y 24/12), ninguno
  menciona el 82 en su título.
- **[F]** Búsqueda de issues con «82 regular»: tres resultados, ninguno sobre la prueba. El único del tema es el #94
  (18/09/2025, cerrado el 12/11/2025), sobre cálculos de `F(n)` y `t(n)`. Una búsqueda por palabras no es exhaustiva.
- **[F]** Wiki de contribuciones de IA: sin fila para [82]. La página avisa que ya no se actualiza (datos al
  30/06/2026), así que esa ausencia no informa nada sobre diciembre.

## 3. `formal-conjectures` (Google DeepMind)

**[F]** `FormalConjectures/ErdosProblems/82.lean`, rama `main`, texto completo:

```lean
/--
$F(n)$ is the maximal integer such that every graph on $n$ vertices
contains a regular induced subgraph on at least $F(n)$ vertices.
-/
noncomputable def F (n : ℕ) : ℕ :=
  sSup {k | ∀ (G : SimpleGraph (Fin n)), ∃ S : Subgraph G,
    IsRegularInduced S ∧ k ≤ S.verts.ncard}

@[category research open, AMS 5]
theorem erdos_82 : Tendsto (fun n => F n / Real.log n) atTop atTop := by
  sorry
```

- `erdos_82` está como **`research open`**, con `sorry` y sin atributo `formal_proof`.
- La variante `erdos_82.variants.F_upper_bound`, `F(n) = O(√n (log n)^{3/4})` (Alon–Krivelevich–Sudakov, Teor. 1.4),
  está como **`research solved`** con `formal_proof using lean4`, y enlaza a
  `palomar-registry.org`, entrada `PALOMAR-2026-12-19-000137`. **Es el techo, no el problema.** La entrada
  de Palomar no se pudo leer: la página carga su contenido aparte.
- Último cambio del archivo: 19/12/2026, `ab4b7a9`, PR #10830, «link a Lean proof of F_upper_bound». Es posterior a la
  fecha atribuida a la prueba de Howe y otros (12/12), y ni el archivo ni ese PR la mencionan.
- Es el único issue o PR creado desde el 1/12 que devuelve la búsqueda «Erdos82». Los PR #2649, #3012 y #3171 (3/3/2026,
  cerrados sin integrar) también eran sobre el techo. La cola de una de las búsquedas se leyó sólo resumida.
- El informe 10 ya había leído la marca `research open`; lo nuevo es el historial, los PR y la fecha del enlace al techo.

## 4. Dónde sí se menciona la prueba formal

- **Página original en `conjectures.io`: [X]**, HTTP 522 en dos intentos sobre la portada y en otros
  dos sobre la página del envío (`/results/d1dfe82e-…`), en una tercera sesión.
- **[F, fuente secundaria]** README de `FrancoisCharroin/spectral-aks-constant-exponent` y de
  `improved-aks-nearly-regular`. Citan a Howe, Huffman, Kohlmeyer y Kruer, *Induced regular subgraphs of
  superlogarithmic order*, 12/12/2026, `Erdos82.erdos_82`, verificada por el kernel de Lean 4, y la describen como
  «strictly qualitative, no explicit quantitative rate». El primero deja abierta «every explicit quantitative lower
  bound on F(n)». Son del mismo autor: no cuentan como dos confirmaciones.
- **[F, fuente secundaria]** README de `rolottr/erdos-82-regular-induced-subgraphs` (repo creado el 20/12, con nota del
  21/12). Dice que el `erdos_82` general «is tracked as open in upstream catalogues» y que no lo prueba. Registra una
  página de resultados de `conjectures.io` (`d1dfe82e-…`) con «a claimed Lean 4 submission», que a su autor le dio 521.
- **[R]** `review/2026-12-23/A_procedencia.md`: el port recompilado acá declara venir de ese mismo envío `d1dfe82e…`, y
  `plasma-ai` lo lista como «Claimed». No lo releí.

## 5. Formas cuantitativas

| Enunciado | Dónde | Qué es |
|---|---|---|
| `F(n) ≥ ½ log n` para `n ≥ 2`; `F(n) ≥ log n / log 4` | README de `rolottr` **[F]**; Lean no verificado acá | Orden de Ramsey: no es superlogarítmica |
| `f(n,1+ε) ≥ n^{ε²/100}` | README de Charroin **[F]** | **Casi** regular, `ε > 0`; no cubre el caso exacto |
| `n^{1/2−ε}` | arXiv:2608.08169 **[B]**, y README de Charroin **[F]** | Condicional, y en un modelo aleatorio; no es cota de `F(n)` |
| `F(n) ≤ (√(2e)+o(1))√n` | Dyson–McKay, arXiv:2604.08215, vía los README **[F]** y el foro **[B]** | Techo |

**Ninguna fuente alcanzada propone una cota inferior explícita que supere todo múltiplo de `log n`** para el caso
regular exacto. Eso no prueba que no exista: faltan justamente el foro y `conjectures.io`.

## Qué queda probado

- Leído en la fuente el 24/12/2026: `formal-conjectures` marca `erdos_82` como `research open`, y la base
  `teorth/erdosproblems` marca el 82 como `open`.
- El `formal_proof` que hoy aparece en `82.lean` corresponde al techo, no a `F(n)/log n → ∞`.

## Qué no

- La marca que muestra hoy la página de erdosproblems.com. La base pública sugiere «open», pero no reemplaza a la página.
- Si los 24 mensajes del foro discuten la prueba formal o una tasa.
- El texto original de Howe y otros.
- Que los catálogos digan «open» no contradice la recompilación del repo: sólo muestra que no la registran.

## Primer paso que falta

Leer `erdosproblems.com/82` y `/forum/thread/82`, que rechazan la lectura automática.

## Siguiente paso concreto

1. Una persona abre esas dos páginas en un navegador y anota la marca, la fecha de última edición y todo mensaje
   posterior al 12/12/2026.
2. Reintentar `conjectures.io/results/d1dfe82e-e8ad-4fa3-bee6-52bcfd23b73e` cuando el sitio vuelva.
3. Si se cita el estado público, escribir «figura abierto en los catálogos al 24/12/2026» y no «está abierto». Y no
   confundir el enlace de Palomar en `82.lean` con una prueba del problema.

## Fuentes

- https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/82.lean
- https://github.com/google-deepmind/formal-conjectures/commits/main/FormalConjectures/ErdosProblems/82.lean
- https://github.com/google-deepmind/formal-conjectures/pull/10830 (leído por la API de búsqueda)
- https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml
- https://github.com/teorth/erdosproblems/wiki/AI-contributions-to-Erd%C5%91s-problems
- https://github.com/FrancoisCharroin/spectral-aks-constant-exponent
- https://github.com/FrancoisCharroin/improved-aks-nearly-regular
- https://github.com/rolottr/erdos-82-regular-induced-subgraphs
- Sin abrir: https://www.erdosproblems.com/82 (403), https://www.erdosproblems.com/forum/thread/82 (sólo buscador),
  https://conjectures.io (522)

ESTADO: PARCIAL: `formal-conjectures` y la base `teorth/erdosproblems`, leídas en la fuente el 24/12/2026, marcan #82 abierto sin registrar la prueba formal; la página y el foro de erdosproblems.com no se pudieron leer, y no se halló ninguna tasa.
