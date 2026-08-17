# Correspondencia con Dyson–McKay — agosto 2026

> Estado global: `estado_2026-08-09.md`. Esta nota registra sólo la correspondencia.
> Contexto: crítica a la v1 del paper type-based (`plan_v2_typebased_2026-08-13.md`).

## 2026-08-12 — Brendan McKay a Ariel (recibido con la crítica adjunta)

Puntos del mail (texto completo en el correo; PDF de la crítica:
`comments-on-levy-regular-induced-1.pdf`, 11 págs., copia en el Desktop de Ariel):
- Su v3 (arXiv:2604.08215v3, anunciada 13/08) **no cita** la v1 nuestra; razón declarada:
  consideran que no prueba sus claims, y prefirieron no citar-con-errores antes que
  exponer los errores públicamente ("you might prefer to not have claims of errors in
  your work on public display before you had a chance to fix it").
- Cuentan la génesis de su `√(2e)`: tenían 2,424√n vía normal (ANTERIOR a nuestro envío,
  dicho en mail previo); ChatGPT sugirió la logística; "that constant turned out to be
  sqrt(2e)... just what came out and not an input from us".
- **Dejaron deliberadamente la dirección inversa**: "that nice idea was entirely yours".
- Orientación: a la comunidad le importa la tasa `√n`, no la constante; "nobody expects
  a bound from random graphs to be close to the actual value"; sugieren moderar el claim.

## 2026-08-14 09:48 — Respuesta enviada por Ariel (verbatim)

> Dear Brendan and Paul,
>
> Thank you for writing, and for taking the time to put the critique together — I
> appreciate both the care and your choice to keep the objections off the public record
> until I have had a chance to work through them. And congratulations on √(2e)!.
>
> I will go through the attached document carefully and correct what needs correcting.
> That will go into v2, which will of course cite your v3.
>
> I also take your point about where the community's interest lies — in the √n growth
> rate rather than in the constant — and I will state the optimality claim more
> carefully in light of it. Working outside a department, that kind of orientation is
> hard to come by, and I am grateful for it.
>
> Best wishes,
> Ariel
>
> P.S. Separately, I am working on an approach to the lower bound for f(n). It is still
> at an early stage; once it is firmer I would like to share it with you, if you would
> be interested.

⚠ La versión enviada **no incluye** el ofrecimiento de que miren el borrador v2 antes de
publicar (estaba en un draft previo) ⟹ **no hay razón para demorar el replace en arXiv
esperándolos**; si mandan comentarios después, salen en una v3 menor.

## Pendientes derivados (con timing)

1. ~~Pedido de "independently announced" sobre la constante~~ — **DESCARTADO por
   decisión de Ariel (2026-08-15): no se persigue.** La evidencia de fechas queda
   registrada acá por si alguna vez hiciera falta (mail de Brendan del 12/08, fechas de
   arXiv, pedido de endorsement con PDF desde ~8/08), pero no hay reclamo que hacer.
2. **El P.S. deja sembrado (RAM)**: compartir sólo cuando el repo lo etiquete completo
   (o condicional con hipótesis exactas) + pasada adversarial interna. Coautoría sólo si
   contribuyen una pieza clave (p.ej. la envolvente off-diagonal `R(k,2.56k) ≤ 7.106^k`,
   donde McKay es la autoridad natural). Nunca "que lo saquen ellos".
3. Mantener el tono de esta correspondencia: corto, cálido, cero reclamo.

## 2026-08-14 — Comment del foro (#82) EDITADO

El comment del 11/08 en `erdosproblems.com/forum/thread/82` (que anunciaba los dos
teoremas de v1) fue reemplazado el 14/08 por la versión corregida: cota superior
acreditada a D–M v3, la dirección inversa como conjetura ("If true..."), lo probado
etiquetado como condicional a las dos hipótesis, link al gist 108/108, agradecimiento a
D–M por los comments, y disclosure de IA. El comment conserva el timestamp original
(`14:04 on 11 Aug 2026`), y por eso el texto abre con "Update (14 Aug 2026)".

## 2026-08-17 — Auditoría del comment y segundo edit

Se auditó el texto publicado contra los dos papers, el enunciado del sitio y el thread.
**Resultado: sustantivamente correcto y con las etiquetas bien.** Lo verificado:

- **`F(n)`, `G(k)` y `[DyMc26]` son la notación DEL SITIO, no la del paper** — y por eso se
  conservan. La página #82 define `F(n)`; **`G(k)` la introdujo McKay en ese mismo thread**
  ("Define `G(k)=min{n : F(n)≥k}` … the same way Ramsey numbers are defined"); y la página
  cita "Dyson and McKay [DyMc26]". ⚠ **No "corregir" esto a la notación del paper
  (`f(n)`, `N_{≥k}`): en el foro la notación correcta es la del foro.**
- **"logistic" es público y citable**: D–M v3 §3, "the components are independent and have
  a logistic distribution truncated to `[-T,T]`", con `p_ij = σ(X_i+X_j)`. No depende del
  mail.
- Su **Teorema 1.1** es literalmente `N_{≥k} ≥ ((2e)^{-1} − o(1))k²`. La página #82 todavía
  registra el `9/163 = 0,0552`; el update lo lleva a `1/(2e) = 0,1839`.
- `108` certificados y órdenes hasta `48` ✓ (§7 del paper: grilla completa, ninguno por
  timeout). El `106` sobre grilla hasta 56 era el conteo viejo de v1.
- Gist vivo (HTTP 200).

**Lo que se corrigió** (una cosa sustantiva y tres de precisión):

1. ⚠ **El alcance de la familia — era lo único más fuerte que el paper.** Faltaban `L > 0`
   y la cláusula de estrechez que el paper pone explícita (`:116-119`: excluye kernels
   escalonados o discontinuos, kernels que tocan `0` o `1`, y espacios de tipos dependientes
   de `n`, "and the barrier statement claims nothing about those"). Sin eso,
   "would have to leave the family" se lee en el sentido informal de "type-based", que es
   justo la lectura contra la que el paper se blinda. También: un modelo no es "of order n"
   ⟹ "every graph drawn from such a model".
2. "addresses point by point" → **"follows closely"**, que es la frase del paper: "point by
   point" es una afirmación de completitud sobre una crítica de 11 páginas.
3. La frase de la exact-curvature lleva ahora el descargo del paper (§3): faltan dos pasos
   analíticos para que sea una segunda prueba, y no se reclaman.
4. La disclosure de IA recupera el "by hand" del paper.

⚠ **"which they deliberately left open" SE MANTIENE, y es deliberado.** Se propuso cambiarlo
a "which their paper does not address" (base verificable en su v3, que no tiene conjetura ni
discute la dirección inversa) y **Ariel lo rechazó, con razón**: "no es omisión de ellos, me
lo dejaron". "does not address" se leería como un hueco en su paper; lo que hubo fue una
decisión suya, registrada arriba (§2026-08-12: "that nice idea was entirely yours").
**No volver a proponer el cambio.**

⚠ **El post NO lleva el mecanismo** (decisión de Ariel): fuera la logística truncada, las
condiciones del kernel, qué dicen las dos hipótesis, cuáles son los dos pasos que faltan, el
rango complementario. **Sólo resultados finales; el que quiera el cómo abre el paper.** La
única concesión es la cláusula de estrechez, convertida en puntero ("the paper says how
narrow") en vez de enumeración — 15 palabras que separan reclamar la barrera para cualquier
graphon de reclamarla para lo que el paper define. Resultado: **216 palabras, 13 % más corto
que el post anterior** (249).

**Texto PUBLICADO (edit del 2026-08-17), verbatim — verificado carácter por carácter contra
el sitio, `identico: True`, sin mojibake; los ocho símbolos unicode (`√ ≥ − ≍ ε ² ≤ —`)
sobrevivieron el textarea:**

```
Update (14 Aug 2026): Dyson and McKay have now proved G(k) ≥ (1/(2e)−o(1))k²,
equivalently F(n) ≤ (√(2e)+o(1))√n ([DyMc26] v3, arXiv:2604.08215), replacing the
9/163 recorded above.

My paper (arXiv:2608.08169 v2) concerns the opposite direction, which they
deliberately left open. Write F(G) for the largest order of a regular induced
subgraph of G, so F(n) = min of F(G) over graphs of order n. The conjecture: every
graph drawn from a model in the type-based family defined in the paper satisfies
F(G) ≥ (√(2e)−o(1))√n a.a.s. If true, √(2e) is optimal for that family, and any
further improvement on the upper bound — in particular any counterexample to this
problem's conjecture — must leave it. The family is narrower than "type-based"
suggests; the paper says how narrow, and claims nothing beyond it.

What v2 proves: F(G) ≥ n^(1/2−ε) a.a.s., conditional on two hypotheses stated
explicitly there. It also records a first-moment computation that independently
identifies √(2e) (not a second proof), and 108 certified exact values of F
consistent with the predicted crossover F ≍ min(n^(2/3), √(n/L)), L the least
Lipschitz constant of the kernel. Data and an independent verifier:
https://gist.github.com/arielelevy/c9cf5b142951db0c7d179a3656098835

Thanks to Dyson and McKay for their detailed comments on v1.

AI disclosure: developed with substantial assistance from Claude (Anthropic); all
derivations checked by hand and against exact computations.
```

**Encaje con la página #82 (leída el 17/08)**: la página define `G(n)` igual ("the minimal
`m` such that every graph on `m` vertices contains a regular induced subgraph on at least `n`
vertices") y registra `G(k) ≥ (9/163)k²`, que es lo que el comment reemplaza — o sea que
**cuando Bloom actualice la página, este comment es el diff**. El comment conserva el
timestamp `14:04 on 11 Aug 2026`; el prefijo "Update" es lo que fecha el contenido.

⚠ Estilo: los otros comments de Ariel en el thread usan LaTeX (renderizan en fuente
matemática); éste usa unicode plano. Es cosmético y en un párrafo denso el unicode se lee
mejor — **no cambiarlo por cambiarlo**, pero si algún día se reescribe, ésa es la
inconsistencia.
