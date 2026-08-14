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

1. **Después de que la v2 esté publicada**: pedido suave, una línea, de que una futura
   revisión de su paper anote que la constante fue *independently announced* en
   arXiv:2608.08169v1 (8/08, anterior a su v3 del 13/08). Evidencia si hiciera falta:
   este mail de Brendan (admite conocimiento previo de nuestra constante), las fechas de
   arXiv, y el pedido de endorsement (tenían el PDF desde ~8/08). **No reclamar antes de
   la v2**: sin la v2 limpia no hay posición.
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
D–M por los comments, y disclosure de IA. Texto final: en el thread mismo (timestamp del
edit es el registro).
