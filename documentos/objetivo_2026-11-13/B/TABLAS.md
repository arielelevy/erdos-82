# Censo Q₀ — resultados exactos y cobertura

Procedencia: instrumentos B, erdos3, 13/11/2026. Etiqueta: cómputo del autor, sin gate independiente.

La pregunta original F(R−v)/p<1/2 tiene respuesta sí: C₅ da 2/5.
La pregunta NUEVA F(R−v)<(p−1)/2 se fijó a las 20:05:07 ART, antes de ver resultados de p>5; ver CRITERIO.md.

## Circulantes primos

Una fila por p; q=min_R min_v F(R−v). Se reconstruyen complementos con multiplicidad exacta. S lista sólo los saltos positivos: las aristas usan ±S. Vértice borrado 0.

| p | clases isomorfas | q | minimizadores | S testigo | q/p | q/((p−1)/2) | q/√p | sin decidir |
|---:|---:|---:|---:|---|---:|---:|---:|---:|
| 2 | 2 | 1 | 2 | [] | 0.5000 | 2.0000 | 0.7071 | 0 |
| 3 | 2 | 2 | 2 | [] | 0.6667 | 2.0000 | 1.1547 | 0 |
| 5 | 3 | 2 | 1 | [1] | 0.4000 | 1.0000 | 0.8944 | 0 |
| 7 | 4 | 4 | 2 | [1] | 0.5714 | 1.3333 | 1.5119 | 0 |
| 11 | 8 | 6 | 2 | [1] | 0.5455 | 1.2000 | 1.8091 | 0 |
| 13 | 14 | 6 | 3 | [2, 3] | 0.4615 | 1.0000 | 1.6641 | 0 |
| 17 | 36 | 8 | 5 | [2, 4, 5] | 0.4706 | 1.0000 | 1.9403 | 0 |
| 19 | 60 | 8 | 6 | [2, 4, 5] | 0.4211 | 0.8889 | 1.8353 | 0 |
| 23 | 188 | 10 | 12 | [1, 3, 5, 6] | 0.4348 | 0.9091 | 2.0851 | 0 |
| 29 | 1182 | 11 | 5 | [2, 4, 5, 8, 10] | 0.3793 | 0.7857 | 2.0426 | 0 |
| 31 | 2192 | 12 | 18 | [1, 3, 4, 7, 8, 9] | 0.3871 | 0.8000 | 2.1553 | 0 |

Si hay filas sin decidir, el mínimo y el número de minimizadores de esa fila son parciales; no se declara censo exacto para ese p.

## Regulares

Cada fila cubre d y su grado complementario n−1−d. La cantidad de grafos y de minimizadores es la de cada grado, sin duplicar la celda central. No se exigió conexión. Testigo: graph6, v borrado y máscara binaria S (hexadecimal, bit i=1 significa vértice i). En el grado complementario se usa el complemento del mismo graph6 y el mismo S.

| n | d ↔ n−1−d | grafos por grado | q | minimizadores | q/n | q/((n−1)/2) | q/√n | testigo (graph6;v;S) |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 1 | 0 ↔ 0 | 1 | 0 | 1 | 0.0000 | — | 0.0000 | <code>@</code>; 0; 0 |
| 2 | 0 ↔ 1 | 1 | 1 | 1 | 0.5000 | 2.0000 | 0.7071 | <code>A?</code>; 0; 2 |
| 3 | 0 ↔ 2 | 1 | 2 | 1 | 0.6667 | 2.0000 | 1.1547 | <code>B?</code>; 0; 6 |
| 4 | 0 ↔ 3 | 1 | 3 | 1 | 0.7500 | 2.0000 | 1.5000 | <code>C?</code>; 0; e |
| 4 | 1 ↔ 2 | 1 | 2 | 1 | 0.5000 | 1.3333 | 1.0000 | <code>CQ</code>; 0; 6 |
| 5 | 0 ↔ 4 | 1 | 4 | 1 | 0.8000 | 2.0000 | 1.7889 | <code>D??</code>; 0; 1e |
| 5 | 2 ↔ 2 | 1 | 2 | 1 | 0.4000 | 1.0000 | 0.8944 | <code>DUW</code>; 0; 6 |
| 6 | 0 ↔ 5 | 1 | 5 | 1 | 0.8333 | 2.0000 | 2.0412 | <code>E???</code>; 0; 3e |
| 6 | 1 ↔ 4 | 1 | 4 | 1 | 0.6667 | 1.6000 | 1.6330 | <code>ECO_</code>; 0; 36 |
| 6 | 2 ↔ 3 | 2 | 4 | 2 | 0.6667 | 1.6000 | 1.6330 | <code>EEh_</code>; 0; 1e |
| 7 | 0 ↔ 6 | 1 | 6 | 1 | 0.8571 | 2.0000 | 2.2678 | <code>F????</code>; 0; 7e |
| 7 | 2 ↔ 4 | 2 | 4 | 2 | 0.5714 | 1.3333 | 1.5119 | <code>FCp&#96;_</code>; 0; 56 |
| 8 | 0 ↔ 7 | 1 | 7 | 1 | 0.8750 | 2.0000 | 2.4749 | <code>G?????</code>; 0; fe |
| 8 | 1 ↔ 6 | 1 | 6 | 1 | 0.7500 | 1.7143 | 2.1213 | <code>G?&#96;@?_</code>; 0; ee |
| 8 | 2 ↔ 5 | 3 | 4 | 3 | 0.5000 | 1.1429 | 1.4142 | <code>G?r@&#96;_</code>; 0; 3c |
| 8 | 3 ↔ 4 | 6 | 4 | 1 | 0.5000 | 1.1429 | 1.4142 | <code>GCZJd_</code>; 0; 56 |
| 9 | 0 ↔ 8 | 1 | 8 | 1 | 0.8889 | 2.0000 | 2.6667 | <code>H??????</code>; 0; 1fe |
| 9 | 2 ↔ 6 | 4 | 4 | 1 | 0.4444 | 1.0000 | 1.3333 | <code>H?bAP_o</code>; 0; 1e |
| 9 | 4 ↔ 4 | 16 | 4 | 2 | 0.4444 | 1.0000 | 1.3333 | <code>HCpvRqs</code>; 0; 66 |
| 10 | 0 ↔ 9 | 1 | 9 | 1 | 0.9000 | 2.0000 | 2.8460 | <code>I????????</code>; 0; 3fe |
| 10 | 1 ↔ 8 | 1 | 8 | 1 | 0.8000 | 1.7778 | 2.5298 | <code>I?AA@?OA?</code>; 0; 3de |
| 10 | 2 ↔ 7 | 5 | 5 | 1 | 0.5000 | 1.1111 | 1.5811 | <code>I?&#96;D@POD?</code>; 0; 32a |
| 10 | 3 ↔ 6 | 21 | 5 | 3 | 0.5000 | 1.1111 | 1.5811 | <code>I?&#96;bfAWF?</code>; 0; 26a |
| 10 | 4 ↔ 5 | 60 | 5 | 21 | 0.5000 | 1.1111 | 1.5811 | <code>I?bc~&#96;w]?</code>; 1; ec |
| 11 | 0 ↔ 10 | 1 | 10 | 1 | 0.9091 | 2.0000 | 3.0151 | <code>J??????????</code>; 0; 7fe |
| 11 | 2 ↔ 8 | 6 | 6 | 5 | 0.5455 | 1.2000 | 1.8091 | <code>J?AEB?oE?W?</code>; 0; 356 |
| 11 | 4 ↔ 6 | 266 | 5 | 19 | 0.4545 | 1.0000 | 1.5076 | <code>J?bBfDwNCw?</code>; 0; 266 |
| 12 | 0 ↔ 11 | 1 | 11 | 1 | 0.9167 | 2.0000 | 3.1754 | <code>K???????????</code>; 0; ffe |
| 12 | 1 ↔ 10 | 1 | 10 | 1 | 0.8333 | 1.8182 | 2.8868 | <code>K??CA?_C?O?_</code>; 0; fbe |
| 12 | 2 ↔ 9 | 9 | 6 | 2 | 0.5000 | 1.0909 | 1.7321 | <code>K??EE?oI?g@_</code>; 2; 359 |
| 12 | 3 ↔ 8 | 94 | 6 | 6 | 0.5000 | 1.0909 | 1.7321 | <code>K??FEaKR@oE_</code>; 0; 1dc |
| 12 | 4 ↔ 7 | 1547 | 6 | 651 | 0.5000 | 1.0909 | 1.7321 | <code>K??FeZgt@wF_</code>; 2; 4d9 |
| 12 | 5 ↔ 6 | 7849 | 5 | 243 | 0.4167 | 0.9091 | 1.4434 | <code>K?BfEo}NfoZG</code>; 10; 1f |
| 13 | 0 ↔ 12 | 1 | 12 | 1 | 0.9231 | 2.0000 | 3.3282 | <code>L?????????????</code>; 0; 1ffe |
| 13 | 2 ↔ 10 | 10 | 6 | 1 | 0.4615 | 1.0000 | 1.6641 | <code>L??CE@AK@OA_B?</code>; 2; 659 |
| 13 | 4 ↔ 8 | 10786 | 6 | 544 | 0.4615 | 1.0000 | 1.6641 | <code>L?AADqw\BKXOF_</code>; 6; a87 |
| 13 | 6 ↔ 6 | 367860 | 5 | 400 | 0.3846 | 0.8333 | 1.3868 | <code>L?&#96;bBnwfu{Vo}G</code>; 10; 323 |
| 14 | 0 ↔ 13 | 1 | 13 | 1 | 0.9286 | 2.0000 | 3.4744 | <code>M????????????????</code>; 0; 3ffe |
| 14 | 1 ↔ 12 | 1 | 12 | 1 | 0.8571 | 1.8462 | 3.2071 | <code>M???C@?G?_@?@??_?</code>; 0; 3f7e |
| 14 | 2 ↔ 11 | 13 | 8 | 10 | 0.5714 | 1.2308 | 2.1381 | <code>M???EB?K@_@_A_@_?</code>; 4; 78f |
| 14 | 3 ↔ 10 | 540 | 7 | 6 | 0.5000 | 1.0769 | 1.8708 | <code>M??CEA&#96;UAgEOJ?B_?</code>; 7; 3155 |
| 14 | 4 ↔ 9 | 88193 | 6 | 54 | 0.4286 | 0.9231 | 1.6036 | <code>M??ED&#96;gbSsF_TGX_?</code>; 6; 3f |
| 14 | 5 ↔ 8 | 3459386 | 6 | 76531 | 0.4286 | 0.9231 | 1.6036 | <code>M??EF?}mTwMoV_rO?</code>; 7; 3f |
| 14 | 6 ↔ 7 | 21609301 | 5 | 30 | 0.3571 | 0.7692 | 1.3363 | <code>M?&#96;FFDwFo}~_&#124;GnG?</code>; 11; 153 |

Convención de borde: F del grafo vacío es 0 (fila n=1).

Grafos regulares procesados directamente: 25546000. Clases de todos los grados cubiertas por complemento: 50724122.
Cada testigo extremo de celda se volvió a verificar por enumeración independiente de combinaciones, para todos sus vértices borrados.
