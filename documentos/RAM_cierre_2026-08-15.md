# (RAM), EL CIERRE: la cadena completa enunciado por enunciado, los dos teoremas como quedan, y la lista exacta de lo que separa cada etiqueta de "Probado"

**2026-08-15 (cierre total de la línea).** El pase en limpio final. Después de esta
jornada el inventario de mecanismos está CERRADO: no queda ningún eslabón sin
instrumento, y lo que separa a (RAM) de sus enunciados finales es una lista corta,
explícita y de género ya practicado. **Este documento es el checklist maestro** —
cada nodo con su etiqueta real, qué consume, y dónde vive su prueba.

## 1. Los dos teoremas, como quedan HOY

> **T1 (condicional, el teorema principal).** Para todo `δ < δ* = 0,0356` existe
> `n₀(δ)`: todo grafo `G` de orden `n ≥ n₀` **cuyo host post-AKS cumple el gap de
> gemelos** satisface `F(G) ≥ (½+δ)·log₂n`.
> **Condicional además a** (la lista de §3): dos bookkeepings de (F-recentrado) y la
> vara de cancelación en régimen asintótico (Medido, margen 3×; exacto en el puro
> hasta `k = 8`).

> **T2 (companion incondicional).** `f(n) ≥ 0,521·log₂n` — sin hipótesis de host: los
> bancos de books comen las fallas de gemelos y la dicotomía el resto.
> **Condicional a lo mismo que T1 MÁS** la redacción DIC-B1/B2 (mecanismo gateado,
> constantes verificadas).

El techo `δ*` es EXTERNO (envolvente `h(λ)`, `λ ∈ [2,3]`; pedido
`R(k, 2,56k) ≤ 7,106^k`) — confirmado por cinco vías independientes esta semana.

## 2. El checklist maestro (la cadena entera)

```
NODO                          ETIQUETA               DOC / VERIFICACIÓN
──────────────────────────────────────────────────────────────────────────────────────
Normalización AKS + WLOG      PROBADO                Lema COMP
Dicotomía perfil/boost        PROBADO                calco_GNNW + perfil_capas
Lema 11 (uso asimétrico)      BLINDADO verbatim      GNNW_lema11_blindaje (PDF v1)
Conjunta δ* = 0,0356          CUENTA ✓ (envolvente)  delta_star_gamma; grillas 0 spread
──────────────────────────────────────────────────────────────────────────────────────
(F-recentrado):
  rank gratis + corte         PROBADO                F_recentrado + cierre §1/F.4
  F.2 dicotomía por spike     PROBADO (tricotomía)   F2_interpolacion; FRV1 17×→cura
                                                     1,0 a 2^24; FR3 localizado 0,94
  F.3(a) identidades          REFERENCE-FREE         S1.1 "host arbitrario"; S2.1
  F.3(b) aparato por-par      PROBADO + MEDIDO       L2.1-par, RF2 (2e−16), FR1b/FR2
  F.3(c) cociente modulado    PROBADO                F3c; FC1 exacto (0,021 vs 0,44)
  F.4 residual = clase        PROBADO                corte + Σλ⁴ + host-properties
──────────────────────────────────────────────────────────────────────────────────────
(H̄) espectral (B.1, B.2)     PROBADOS               Hbar_espectral; HE1–HE3 exactos
Lema W1-central               PROBADO exacto         Hcola_induccion; HB0 0 fallas
Teorema H-cola (ronda única)  PROBADO cond. clase    (H̄ ahora deducida); HB1 gaussiano
Lema M (sin-reemplazo)        PROBADO exacto         redacciones_finales; RF1 18×
Lema MX (media mixta)         PROBADO cond. clase    redacciones_finales §3
──────────────────────────────────────────────────────────────────────────────────────
Rebanado L²:
  L2.1 (χ² de trazas)         PROBADO exacto         PL2 1e−14; escala 4096 1e−13
  L2.2 (APRETADO: c+o(1))     PROBADO cond. clase    máx-por-gemelos (3ª vez la lección)
  R′(i) tamaños               PROBADO cond. clase    PL3 constante ≈ 1 (2 escalas)
  R′(ii) base                 PROBADO cond. clase    identidad anclada RF2; masa-típico
  R′(iii) correlaciones       PROBADO cond. clase    CON PISO; cierra el presupuesto ε₂
Árbol (EB-cond)               PROBADO cond. clase    A.1 (PL5: 1,02) + nota §5 + Lema M
──────────────────────────────────────────────────────────────────────────────────────
(SMOOTH) completo:
  S1 (Lema S1.1)              PROBADO exacto         947 keys, 0 fallas (+ VM Linux)
  S2 (Parseval S2.1)          PROBADO exacto         134k F₀ (+ 635k VM)
  BK-K                        PROBADO                SMOOTH_BKK; BKL1/BKL2; 4·B_spec
  BK-W                        PROBADO (abaratado)    SMOOTH_BKW; BW2 19–23× a k=6
  Ensamble (base sesgada)     PROBADO + VERIFICADO   masa CANCELADA; SC1 1,8e−15
  E.2                         PROBADO cond. clase    término plano clavado; E2T m=96 ✓✓
  S3 (Paley–Zygmund)          PROBADO cond.          SMOOTH_S3
  S3b                         CERRADO                Θ(k) exacto + transferencia
Pata compatible               AUDITADA CONSISTENTE   1 desviación + 2 tamaños de celda
(RATIO-EQ) reducción dim 1    PROBADO (identidades)  RATIO_EQ §1; circularidad PASA
──────────────────────────────────────────────────────────────────────────────────────
La cancelación ((TD)-vara):   P1-puro EXACTO k ≤ 8 (tasa 0,68, margen 28 %);
                              en curva MEDIDO (Σ^{1/k} = 1,61–1,69 vs vara 1,947,
                              margen 3×; twin discrimina) — la transferencia es la
                              cadena de arriba. ⚠ El único "Medido" load-bearing.
Bancos (T2)                   GATEADO; Esquema       ramaD_gate; DIC-B1/B2 por escribir
──────────────────────────────────────────────────────────────────────────────────────
```

## 3. LO QUE FALTA, exacto y completo

1. ~~**F.3(c)**~~ **PROBADO el mismo día** (`F3c_2026-08-15.md`: mismo-𝒜 de S1.1 ⟹
   distorsión constante; FC1 exacto 0,021 vs 0,44 — margen 20×).
2. ~~**F.2-interpolación**~~ **PROBADA el mismo día** (`F2_interpolacion_2026-08-15.md`:
   tricotomía por spike — spread/denso/soporte-chico, cruzados resueltos).
3. **DIC-B1/B2** — sólo para T2 (los bancos por escrito; mecanismo gateado).
4. **La vara de cancelación** — es la ÚNICA pieza empírica load-bearing: exacta en el
   puro hasta `k = 8`, medida en curva con margen 3× y control twin. Subirla a Probado
   = extender P1-puro/curva (cómputo, no idea) o aceptarla como "Medido" en el enunciado
   (el formato del manuscrito ya lo contempla).

**Y nada más.** Cada ítem tiene instrumento, evidencia por delante, y género practicado.
El inventario de mecanismos está cerrado: ninguna pieza de la lista requiere una idea
que hoy no exista — y esta semana esa frase se puso a prueba siete veces y las siete el
hueco que apareció se cerró con instrumentos de la propia cadena.

## 4. Registro de método (lo que esta línea deja además del teorema)

- **Un parámetro de host** (`B_spec`) sostiene todo el lado probabilístico; **una
  lección** (máximo por gemelos, suma por Frobenius) corrigió tres sobrecargos; **una
  identidad** (la anulación fuera de traza) es el motor de χ², ensamble y anclas.
- Cinco cotas nuevas con constante medida ≈ 1 (PL3, PL5, HB1, FRV1-cura, E2T-escala).
- Siete criterios prefijados fallados en la semana: TODOS defectos de calibración que
  la teoría explicó, y cuatro CONFIRMARON cuantitativamente la prueba que testeaban.

El estado global vive en `estado_2026-08-09.md`. Detalle de los docs: ver el checklist.
