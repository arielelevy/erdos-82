# Pivotes iterados + density-increment: el techo ES la envolvente (el mecanismo ya vive dentro de GNNW) — y el único uso vivo es cerrar el residuo spread de la ruta C en t ≥ ½

**2026-08-15.** Prueba del mecanismo que `DIC_techo` §4 listaba como candidato
("iterar pivotes / density-increment"). Resultado: como palanca para superar `K(p)` o
subir `δ*`, **enterrado con argumento de inclusión** (no de contraejemplo: el mecanismo
está CONTENIDO en la maquinaria que define la envolvente); como herramienta para el
**residuo spread de la dicotomía corregida** (Rama C, `t ∈ [0,4, 0,8]`, corto ≤ 0,03),
**cierra la mitad de arriba** (`t ≥ ½`) vía una identidad exacta de auto-clustering.
Etiquetas: **Cuenta (techo, inclusión) / Probado (auto-cluster, álgebra) / Reducción
(residuo t ≥ ½ ⟸ Lema 11-3I) / Observación (espina auto-cliqueada)**. Estado global:
`estado_2026-08-09.md`.

## 1. El mecanismo, formalizado

Greedy de UN color con potencial: en el par `(B', W')`, elegir pivote `u` con
`deg_red(u; W') ≥ (p−ε)|W'|` (existe por promedio si `d(B',W') ≥ p`), recursar en
`W'∩N(u)`; si la densidad de algún sub-par grande se desvía `±ε`, INCREMENTAR (recursar
en el testigo de desviación — el potencial de energía acota los incrementos a `O(1/ε²)`
por escala).

**Observación (la espina se auto-cliquea).** Si los pivotes se eligen DENTRO del
conjunto corriente y siempre se guarda el lado del color que se construye, cada pivote
nuevo es rojo-adyacente a todos los anteriores ⟹ la espina es una clique roja sin
Ramsey interno. A escalas estables de densidad `p`, la tasa es `log₂(1/p)` bits por
vértice de clique — para `p = ½+t/2`, exactamente la tasa de los bancos, sin Lema 8.
*(No reemplaza al Lema 8 en los bancos: ahí los pivotes vienen de `B`, disjunto del
conjunto corriente — el auto-cliqueo necesita pivotes internos.)*

## 2. El techo: inclusión en GNNW — **Cuenta, y entierro para subir δ***

- **Inclusión**: los books de GNNW (Lema 8) SON pivotes iterados con amortización, y la
  prueba del Lema 11 (pp. 9–12, verificada en el blindaje) ya optimiza exactamente estos
  movimientos contra la región `ℛ`. Un greedy + incremento no usa ningún recurso que esa
  prueba no use ⟹ su techo es la misma envolvente `K(p)`; superarla ⟺ mejorar las tasas
  `R(k,ℓ)` — **el cuello externo, quinta confirmación** (tras las tres rutas de (TD),
  la expansión libre de TRANS_compatible, y el min-max de los bancos).
- **Dónde muere el argumento de estabilidad**: la estabilidad de densidad es local por
  escala (testigos de fracción polinomial); el greedy desciende geométricamente y cada
  escala nueva puede exigir sus propios incrementos — `O(log m)` escalas × costo
  constante = fracción constante del presupuesto: la contabilidad converge a la de
  books/K(p), no la supera. Y "estable en densidad" no implica "manso para cliques":
  la quasirandomness de cortes convive con comportamiento Ramsey-peor a escala
  logarítmica (si no conviviera, `R(k,k)` estaría resuelto).

## 3. El uso vivo: el residuo spread de la ruta C, mitad cerrada — **Reducción**

El residuo (dicotomía corregida, régimen `δ*`): spread `t ∈ [0,4, 0,8]` corto por
≤ 0,03 en `C`. Iterando la EXTRACCIÓN de pivotes (no los pivotes de ES):

> **Auto-cluster (Probado, álgebra exacta).** Para `t > ½`, los compañeros de un pivote
> `z` están **pairwise alineados**: `agree(v,w) ≥ agree(v,z) + agree(w,z) − m ≥ tm` ⟹
> `⟨x_v,x_w⟩/m ≥ 2t−1 > 0`. El bolsillo `B` es su propio segundo bolsillo.

⟹ el candidato de dos bolsillos `(B, B, W)` con presupuesto 3I: `a = 2(1−C)+1 = 3−2C`,
y la condición `K(½+t/2)·(3−2C)/2 > ½+δ` da `C ≤ (3 − (1+2δ)/K·2)/2`: en `t = 0,5`
(`K = 0,621`): `C ≤ 0,61 > C_need = 0,576` ✓; mejora con `t`. **El residuo `t ∈ [½, 0,8]`
queda cubierto — condicional al Lema 11-3I** (la versión tres-índices del Lema 11,
Esquema de la Rama A, con su objeción principal ya muerta por pigeonhole). Queda
descubierto sólo `t ∈ [0,4, ½)` (corto por ≤ 0,03; candidato restante: afeitar el slack
de `C_q`). ⚠ Todo esto es la ruta de RESPALDO — la principal (espectral B.1/B.2) no lo
necesita.

## 4. Veredicto

```
Subir δ* / superar K(p)          ENTERRADO   inclusión en GNNW; mejora ⟺ mejorar R(k,ℓ)
Espina auto-cliqueada            OBSERVACIÓN tasa de bancos sin Lema 8 (pivotes internos)
Auto-cluster t > ½               PROBADO     álgebra exacta (desigualdad de agreements)
Residuo spread de la ruta C      REDUCIDO    t ∈ [½, 0,8] ⟸ Lema 11-3I; queda [0,4, ½)
```

El estado global vive en `estado_2026-08-09.md`.
