# ⚠⚠ KSSS TRANSPORTA: el teorema local de un lado en el espacio de R1 EXISTE — para el escalar

> ⚠⚠ **DOS ELEMENTOS DE ESTA NOTA SON FALSOS (21/08, `documentos/GATE_paperB_2026-08-21.md`, hallazgos A2).** (i) La
> **correspondencia #2** de la tabla de §2 (rango robusto de KSSS Lemma 10.1 ↔ `B_spec-defl`)
> **es falsa** — y la refutó nuestra propia nota del mismo día (`KSSS_s10_2026-08-20.md`: 10.1
> va en la dirección OPUESTA, es anti-estructura, no pseudoaleatoriedad). (ii) «espacio de
> probabilidad IDÉNTICO» **es falso en las dos coordenadas**: KSSS Thm 1.2 es `p`-binomial con
> `p` constante, y su único teorema de tamaño fijo (Thm 1.5) no tiene cota inferior.
> **Lo que sobrevive**: que KSSS trabaja con grafo FIJO y subconjunto aleatorio (el espacio
> es *pariente*, no idéntico), que su Thm 1.2 da una cota inferior puntual para el ESCALAR, y
> las correspondencias restantes — con los dos gaps (dimensión y escala) intactos.

> **Qué es esto.** El ítem «(B) sin VM»: reconocimiento profundo del paper de Kwan–Sah–
> Sauermann–Sawhney, *Anticoncentration in Ramsey graphs and a proof of the Erdős–McKay
> conjecture* (arXiv:2208.02874; Forum of Math Pi), leído contra los abiertos de R1.
> **Corrige el alcance de `R1_LLT_no_transporta`**: esa nota chequeó MW90/LW/Sah–Sawhney
> (aleatoriedad en ARISTAS) y concluyó «no hay nada que transporte» — pero KSSS trabaja con
> **grafo C-Ramsey FIJO y subconjunto de vértices ALEATORIO**: el espacio de R1. Y prueba
> una **cota inferior puntual** (teorema local) para el escalar `e(G[U])`.
>
> Etiquetas: **lectura de literatura (transcripciones abajo) / las correspondencias:
> Derivadas / los dos gaps (dimensión y escala): identificados, Abiertos.**

---

## 1. Los enunciados que importan, textuales

**Teorema 1.2 (KSSS).** `C, λ > 0` fijos, `G` un grafo C-Ramsey de `n` vértices,
`λ ≤ p ≤ 1−λ`, `U` aleatorio incluyendo cada vértice con probabilidad `p` independiente:

```
sup_x  Pr[e(G[U]) = x]  ≤  K·n^{−3/2}                       (anticoncentración, arriba)
inf_{|x − p²e(G)| ≤ A n^{3/2}}  Pr[e(G[U]) = x]  ≥  κ·n^{−3/2}   (★ COTA INFERIOR PUNTUAL)
```

La desviación estándar de `e(G[U])` es `Θ(n^{3/2})` ⟹ **las probabilidades puntuales en el
bulk son todas del orden `1/σ`: un teorema local "up to constant factors", de los dos lados,
sobre un grafo FIJO y adversarial de la clase.** Es el género exacto que `R1_p2_es_LLT`
identificó como la herramienta («el error se calcula, no se acota») y que
`R1_LLT_no_transporta` declaró ausente de la literatura — el chequeo de esa nota fue sobre
los papers equivocados; éste no estaba en la lista. ⚠ La corrección es de ALCANCE, no de
contenido: lo que esa nota decía de MW90/LW/Sah–Sawhney sigue siendo cierto.

**Teorema 1.5.** Para `U` de tamaño EXACTO `k = Θ(n)`: sólo la cota superior `K/n`; la
inferior cerca de la media **es falsa en general**, contraejemplo `G(n,¼) ⊔ G(n,¾)`.

**Teorema 1.6 (Carbery–Wright cuadrático afilado).** Small-ball `O(ε/σ)` para polinomios
cuadráticos gaussianos cuya parte de grado 2 tiene **rango robusto ≥ 3** (distancia Frobenius
relativa `≥ η` a las formas de rango ≤ 2). El rango ≤ 2 es la excepción genuina.

**Remark 1.3.** La prueba se adapta a `d`-regulares densos con `max(λ₂,−λ_n) ≤ n^{1/2+0,01}`
(expansión espectral casi óptima) — incluye grafos de Paley.

## 2. ★★★ La tabla de correspondencias — R1 re-inventó esta arquitectura sin saberlo

```
KSSS (probado, 2022)                          R1 (construido independiente, 08/2026)
─────────────────────────────────────────     ─────────────────────────────────────────
dicotomía de estructura ADITIVA sobre la      perfil/spread/clases de patrón; la familia
secuencia de grados; "buckets" de grados      F₂ por niveles; (LOW-W)
casi iguales; revelar |U ∩ bucket| y
acotar la char. function CONDICIONAL

rango robusto alto de matrices Ramsey         B_spec-defl; "los hosts tienen rango F₂
(Lemma 10.1, con partición en submatrices;    casi pleno"; el Lema F.1 de (RAM)
Prop 10.2: 0-1 cerca de low-rank real ⟹
cerca de low-rank binaria)

CW cuadrático con excepción rango ≤ 2         Lemas 9/10: degeneración ⟺ A = x⊕x⊕c
(Thm 1.6: rank robusto ≥ 3 ⟹ small-ball      ⟺ 2cliques/bipartito (RANGO 2) ⟺
óptimo; rank ≤ 2 es la excepción real)        hom ≥ m/2 — LA MISMA dicotomía

"averaged switchings via moments" (§1.2.4:    R1_switchings + R1_switch_matriz: la matriz
no hay switching simple con efecto            de transiciones E(j→j'), la suma de bajadas,
controlable sobre e(G[U]); definen v.a. que   el primer momento con tolerancia
cuentan formas de switchear y estudian
sus MOMENTOS)

comportamiento "two-scale" / spike de la      la aritmética mod 4 del handshake; el
char. function por estructura aditiva         adversario eligiendo y ≡ 3 (mod 4) 23/23

contraejemplo tamaño-fijo G(n,¼)⊔G(n,¾)       2com; "el enunciado por escala fija muere
                                              dentro de la clase" (patrón del repo)
```

**Seis coincidencias estructurales.** Lectura: la arquitectura que R1 fue forzado a
construir es la correcta — y ahora tiene un **template PROBADO de punta a punta** para el
caso escalar, incluida la pieza que R1 tiene sólo medida (el switching promediado con
momentos, que en KSSS es un método formal).

## 3. Los dos gaps entre KSSS y lo que #82/(B) necesita

```
                KSSS prueba                    R1/#82 necesita
objeto          e(G[U]): ESCALAR               el vector de grados / N_y: dimensión y−1
escala          |U| = Θ(n) (p constante)       y = ω(log n): p → 0
forma           local dos lados en el bulk     UN lado, con tolerancia de switching
```

- **Dimensión**: el paso escalar→vector es exactamente donde vive `(B)`/(P-2). A favor:
  R1 pide MENOS que un LLT vectorial (un solo lado + tolerancia); y el método de buckets
  condicionales de KSSS es por-coordenada-amigable en su estructura.
- **Escala**: sus constantes viven en `p ∈ [λ, 1−λ]`; en la banda de #82, `p = y/n → 0`.
  El Teorema 1.5 avisa además que a tamaño fijo el bulk-inferior falla por estructura
  2com — que R1 ya conoce y esquiva con la forma existencial en `y`.

## 4. Lo accionable, en orden

1. **Leer §10 (rango de Ramsey) contra `B_spec-defl`**: la Lemma 10.1 (rango robusto con
   partición) puede dar PROBADA una forma de lo que R1 tiene Medido — sería quitar el
   condicional más usado de la línea. ← el mayor payoff inmediato.
2. **Leer §1.2.4/secciones de switching promediado contra `R1_switch_matriz`**: el método
   formal de momentos-de-switchings es la plantilla para subir la contabilidad del
   switching de Medida a Probada (en el escalar lo lograron; adaptar el objetivo).
3. **El Thm 1.6 contra (P-3)/duales**: la excepción rango ≤ 2 es la degeneración de los
   Lemas 9/10 — verificar si el enunciado gaussiano se transporta al Bernoulli de R1 vía
   su invariance principle (ellos usan Mossel–O'Donnell–Oleszkiewicz).
4. ⚠ Actualizar `R1_LLT_no_transporta` con la corrección de alcance (hecho: esta nota) y
   citar KSSS en cualquier salida escrita de la línea (es EL trabajo previo del área).

## 5. Fuente

arXiv:2208.02874 (v. Forum of Mathematics Pi); PDF leído en sesión (págs. 1–6: abstract,
Thm 1.1/1.2/1.5/1.6, §1.2 ingredientes, §1.2.4 switchings promediados, Remark 1.3–1.4).
La nota de Liu 2026 (arXiv:2602.03865) sobre ES cuantitativo: `ventana_Kq_alreves_2026-08-20.md`.
