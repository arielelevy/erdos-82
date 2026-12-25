# Encargo 117 · Proposición 4.1 de Alon–Linial–Meshulam 1991 · 24/12/2026

**Autor:** frente 117 (Claude Fable 5.2), solo, sin subagentes de trabajo. **Sin gate.**
Versión parcial guardada al retomar tras un corte; se actualiza abajo si la lectura de la fuente sale.

## Qué queda probado

**Nada leído en la fuente.** Lo único establecido es dónde está la copia y por qué no se pudo leer (tres sesiones,
dos cortadas por límite de uso):

| Copia | Resultado |
|---|---|
| `web.math.princeton.edu/~nalon/PDFS/Publications2/Additive bases of vector spaces over prime fields.pdf` | **Existe**, HTTP 200, 373 KB. Es un escaneo: cada página son tiras de imagen CCITT de 1 bit, **sin capa de texto**. Coincide con lo que dijo `CITAS_PROPUESTAS.md` |
| `www.cs.huji.ac.il/~nati/PAPERS/additive_base.pdf` (página de Linial; sale en el buscador con el encabezado del JCTA) | No respondió: dos timeouts de 30 s, sin código HTTP (tercera sesión). No se sabe si tiene texto. La variante `additive_bases.pdf` tampoco respondió |
| `tau.ac.il/~nogaa/PDFS/alm.pdf` | 404 |
| ScienceDirect `pii/009731659190045I` | 403 |
| `doi.org/10.1016/0097-3165(91)90045-I` | Redirige a una página «Redirecting» sin artículo |
| CORE (búsqueda) | 403 |
| Unpaywall | 422 |
| Semantic Scholar (API) | Sólo metadatos; acceso «BRONZE» en el sitio del editor |
| `scholar.archive.org` | Límite de consultas |

**Por qué no se leyó el escaneo:** en esta máquina no hay `pdftoppm` (el lector de PDF lo pide), `pdfimages`, `gs`,
`mutool` ni `tesseract`, y la consola del frente está denegada salvo consultas triviales. El encargo ya decía «sin
consola». No reconstruí el enunciado de memoria.

**De resúmenes del buscador, no de la fuente (PARCIAL):**
- Resumen del editor: «for any t > c p log n linear bases B1, ..., Bt of Z_p^n their union (with repetitions) forms an
  additive basis». Trabajos posteriores lo citan como `Ω(p log n)` bases, y uno como `p⌈log n⌉` (arXiv:1701.03366,
  según el buscador; no abrí el PDF). Eso es el teorema principal, **no** la Prop. 4.1: no dice nada de elegir
  `A_i ⊂ B_i` con `Σ|A_i| ≤ (p−1)n`.
- El buscador devolvió además un preprint, arXiv:2612.28575, «A proof of the Additive Basis Conjecture», que según el
  resumen del buscador afirma que de `2(p−1)` bases cualesquiera se pueden elegir `(p−1)n` vectores cuyas sumas de
  subconjuntos cubren `F_p^n`, y menciona una conjetura de permanentes de Alon–Linial–Meshulam detrás de la cuenta
  `(p−1)n`. **Sin leer, sin verificar, preprint.** Si fuera cierto, daría el paso 2 con `2(p−1)` bases; no cambia nada
  acá, porque el paso 2 sólo necesita un número polilogarítmico de bases.

**Lo que ese preprint dice del artículo de 1991** (arXiv:2612.28575v1, P. Keevash, 17/12/2026; lo leyó un agente
lector en la versión HTML, §1.1–1.2, con citas textuales; es fuente secundaria y preprint):
- §1.1: «Alon, Linial and Meshulam [2] obtained an O_p(log n) bound on the number of bases.»
- §1.2: «Alon, Linial and Meshulam [2, Corollary 3.4] showed that for any n-row matrix M over F_p with labelled column
  set E, (1) implies that some S⊆E of size (p-1)n satisfies Σ(S)=F_p^n», con (1) la condición de rango de permanente
  `perk(M^[p−1]) = (p−1)n` (su [2, Conjecture 4.3] la conjetura para `M = [A_1 ⋯ A_p]`).
- Teorema 1.1 del preprint: con `E` la unión de `2(p−1)` bases etiquetadas de `F_p^n`, «There is a subset S⊆E of
  (p-1)n labelled vectors such that Σ(S)=V.»
- **No cita ninguna Proposición 4.1** en lo leído. Sí confirma, de segunda mano, que el artículo de 1991 tiene el
  mecanismo «condición de permanente ⟹ subconjunto de tamaño `(p−1)n` cuyas sumas de subconjuntos cubren todo»
  (Cor. 3.4), que es la forma (a)+(b) que necesita la deducción de abajo. Es compatible con la paráfrasis de
  `ANTECEDENTES.md`; no la sustituye.

## Qué no

- **PARCIAL (fuente secundaria):** el único enunciado de la Prop. 4.1 en el repo es el de
  `review/nube/ANTECEDENTES.md` §3.1, que dice haberlo leído «en la página 209 escaneada» y lo da
  **parafraseado en castellano**, no copiado: dadas `l ≥ p log(pn)` bases `B₁,…,B_l` de `Z_p^n`, hay `A_i ⊂ B_i` con
  `Σ|A_i| ≤ (p−1)n` cuya unión con repeticiones es base aditiva. No dice la base del logaritmo ni si hay constante.
  `review/nube/CITAS_PROPUESTAS.md` confirma que esa otra sesión no la pudo leer.

## Implicación sobre el paso 2 de RAMA_R, **condicionada a esa paráfrasis**

Paso 2 de `RAMA_R.md`: para `S` genérica, `∀z ∈ F_p^k ∃T ⊆ Y∖S`, `|T| = t`, con residuos `z`.
Revisé la deducción de `ANTECEDENTES.md` §3.1 (columnas `w_y = (v_y,1) ∈ F_p^{k+1}`):

1. Todo funcional no nulo `(λ,μ)` es no nulo en `≥ εl/2 − k` columnas de `Y′`: si `λ ≠ 0` es la genericidad con
   `a = −μ`; si `λ = 0`, `μ ≠ 0` vale en todas. Correcto.
2. Extraer `⌈p log(p(k+1))⌉` bases disjuntas (como conjuntos de vértices) de a una: mientras se hayan sacado menos de
   `εl/2 − k` columnas, las restantes generan. Se sacan `O(kp log(pk)) = polylog(l)`. Correcto.
3. Prop. 4.1 en dimensión `k+1` con blanco `(z, t mod p)`: da `T₀` de vértices distintos (las bases son disjuntas),
   `Σ v_y = z`, `|T₀| ≡ t (mod p)`, `|T₀| ≤ (p−1)(k+1) ≤ t`. Correcto **si** la proposición da subconjunto de la unión
   de los `A_i` y la cota `Σ|A_i| ≤ (p−1)n`.
4. Relleno con grupos de `p` vértices de columna igual (suman 0 en `F_p^k`, y `p ≡ 0` en la última coordenada): hay
   `≤ 2^k ≤ l^{1/8}` columnas distintas y quedan `≥ l − polylog` vértices, así que hay casillero de sobra. Correcto.

**Conclusión condicional:** con la proposición tal como la parafrasea ANTECEDENTES, el paso 2 se deduce (existencia de
`T`, `|T| = t` exacto, vértices distintos), incluso con `t ≥ (p−1)(k+1)`. No da la cuenta de proporción `(2/3)p^{−k}`
del paso 2 de R ni hace falta para el enunciado. La deducción sólo usa el número de bases a través de «polilogarítmico»:
cualquier `l₀(p,n) = poly(p, n)`, o incluso `l^{o(1)}`, sirve igual; la base del logaritmo y la constante no importan.

**Qué hay que mirar al leer la página 209**, porque es lo único de lo que depende la deducción:
(a) que la conclusión sea «todo vector es suma de un **subconjunto** de la unión de los `A_i`» (no combinación con
coeficientes); (b) la cota `Σ|A_i| ≤ (p−1)n`, que es la que da `|T₀| ≤ (p−1)(k+1) ≤ t`; (c) que valga para bases
cualesquiera, sin hipótesis extra. El número de bases y la base del logaritmo no importan. Si (b) faltara y sólo se supiera que la unión
entera de las bases es base aditiva (el teorema principal), la única cota sería `|T₀| ≤ (k+1)·⌈p log(p(k+1))⌉`, que
hay que comparar con `t = ⌈(8/ε)p²k ln p⌉`: alcanza sii, a grandes rasgos, `log(p(k+1)) ≤ (8/ε)·p ln p`. Con `p = 3` y
`k ≈ c ln l / ln 3` el lado izquierdo crece como `ln ln l` y el derecho es constante: **falla para `l` grande**. O sea,
sin (b) la deducción no da el `t` del enunciado de R para `p` chico; coincide con lo que anotó `CITAS_PROPUESTAS.md`
(«el teorema principal, solo, no alcanza»).

## Primer paso que falla o falta

Leer el enunciado literal en la fuente (JCTA 57 (1991) 203–210, §4, p. 209). La copia está localizada y bajada; falta
un medio para ver un PDF escaneado.

## Siguiente paso concreto

En una máquina con `poppler-utils` (o cualquier visor), abrir la copia de Princeton de la tabla, página 7 del PDF
(p. 209 de la revista), y copiar la Prop. 4.1 tal cual. Alternativa: probar `additive_base.pdf` en la página de
Linial, que puede tener texto. Hasta entonces la cita de `CITAS_PROPUESTAS.md` sigue **sin aplicar**.
Si el preprint de Keevash se sostiene, la cita natural para el paso 2 pasaría a ser su Teorema 1.1 (con `2(p−1)`
bases, texto legible en arXiv), pero es un preprint de una semana, sin revisión, y acá no se leyó su prueba.

ESTADO: PARCIAL — la copia de Princeton existe pero es un escaneo sin texto y acá no hay con qué leerlo; el enunciado sólo se tiene por la paráfrasis del repo, y con ella la deducción del paso 2 cierra.
