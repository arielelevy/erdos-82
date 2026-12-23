# Borrador para François Charroin (sin enviar)

23/12/2026. Para que Ariel lo revise. No salió nada. No leí el tercer mensaje del hilo: ajustar si pide otra cosa.
No menciona las pruebas propias de 4.1, 4.3 ni `c√n`: tienen gate de un agente y no salen del repo sin gate multiagente.
Los borradores del 14/12 en `documentos/` quedaron viejos (presentan #82 sin prueba reclamada).

---

Hi François,

I compared commit db5beb6 with the first version.
The four changes (cap in Prop. 3.5, additive derivative on p. 22, the eigenvalue floor on p. 13, and y0(p0)) look right to me, each in its local scope.
I did not re-review the whole draft, and I did not check the PDF against the .tex.

Small things that remain:
- "Remark 4.10" of my v2 is cited twice; the passage you mean is Remark 4.4.
- y0(p0) is where the final absorption holds, not a range of validity of the local limit theorem. I would separate the two sentences.

Also, on #82 itself: there is a public Lean formalization claiming F(n)/log n → ∞, by Howe, Huffman, Kohlmeyer and Kruer.
I recompiled a public port of it. I know of no paper or peer review yet, and it gives no rate.
That changes what I find worth doing next: for the type-based model, I would focus on getting Sections 2–3 fully checked before optimizing c*.

Regards,
Ariel
