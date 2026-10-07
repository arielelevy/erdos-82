# Gate C2 de C1 §§3–4 — 2026-10-07

Autor: C2 / Codex. Revisión independiente de la nota C1_ensamblaje_F_chico.md y fuente primaria. Instrumento propio C2_gate_injerto.py, sin importar código C1. **Un gate cruzado**, no gate de tres agentes; no cambia por sí mismo etiquetas primarias.

## Veredicto

**Cero bloqueantes matemáticos encontrados en §§3–4.** La reducción sobrevive: para cada c>=1 fijo, cobertura uniforme F_H>=F/c para todo K en la clase F<=K log n implica #82, y la recíproca es vacuidad eventual. No es un contraejemplo incondicional con F chico. No equivale a afirmar lo mismo para un K prefijado.

### Fuente y condicionamiento

Leída [Liebenau–Wormald, fórmula (1.1), Corollary 1.5 e introducción](https://arxiv.org/html/1702.08373). Para la secuencia constante d=t/2, t potencia de dos >=4, desviación máxima y gamma_2 son cero, suma td es par y n min(d,n-1-d)->infinito. Las condiciones de la fórmula probada se satisfacen. Dividir N(t,d) por 2^binom(t,2) y usar mu^mu(1-mu)^(1-mu)>=1/2 y binom(t-1,t/2)>=2^(t-1)/t da P(REG)>=t^(-t)/2 eventualmente. La aplicación densa no depende de extender el Theorem 1.4 ralo: Corollary 1.5 incluye el rango denso previo.

Cada probabilidad condicional mala está acotada por P(malo)/P(REG); C1 paga ese factor explícitamente. No se usa independencia de interfaces **después** de condicionar.

### Todas las jerarquías

Una bisección en la definición de H tiene hijos regulares con igual grado, y padre regular. En consecuencia todas las filas y columnas de la interfaz tienen un grado común. La cota por filas ignora columnas e igualdad de grados internos: agranda el evento. Los bloques de aristas de nodos diferentes son disjuntos en G(t,1/2), incluidas las conexiones entre hijos en distintos niveles. Por tanto se multiplican las cotas antes de condicionar.

Para una jerarquía completa de k=2^h hojas hay a lo sumo k! asignaciones de etiquetas a posiciones; toda secuencia de bisecciones se representa así. Sumar binom(t,k) k! cubre todos los subconjuntos y árboles, sin exigir disjunción. La cuenta LOSS tiene término principal k(h-1)(h-2)/8 y residuo inferior -3k/2. Si k>=epsilon t y epsilon es fijo, el costo es Omega_epsilon(t log²t), superior a todos los O(t log t) del union bound y del condicionamiento. No hay extrapolación desde h chico.

### Supresión de grados chicos y mezcla

Para |S|=s>=3L, e<L implica e(R[S])<=s(L-1)/2. Media binomial mu=s(s-1)/4, razón al umbral<=2/3. Chernoff inferior da exp(-mu/18)<=exp(-s²/144)<=exp(-L²/16). La unión sobre a lo sumo 2^t subconjuntos seguida del condicionamiento da 2^(t+1)t^t exp(-L²/16)=o(1), pues t<2AL con A fijo. La clase regular condicionada contiene R con ambas propiedades simultáneamente.

En una unión disjunta, cualquier regular mixto tiene el mismo grado en ambas partes. Su parte de G mide <=L, luego grado <=L-1; su parte de R mide <3L. Por tanto tamaño mixto <4L. Elegir A>4c y epsilon=1/(2c) fuerza que todo jerárquico puro o mixto sea menor que t/c, mientras R entero certifica F=t. El K nuevo es 2AK constante y los órdenes crecen; Ramsey fuerza L->infinito. Complementar conserva regularidad y la definición recursiva de H, y conecta las dos partes.

## Evidencia del instrumento propio

Salida 0, cero discrepancias; artefacto C2_resultados/gate_injerto.json:

- Todas las interfaces s<=4: totales biregulares 2,4,14,140; totales con filas iguales 2,6,56,1810. Comprueba fórmula por filas y dominancia sobre evento exacto.
- LOSS racional h=2..128: 127 órdenes, sin falla.
- 75 grafos etiquetados de orden <=4; F y F_H invariantes por complemento. 150 injertos con perfiles exactos por grado: la identidad aditiva y el bound mixto condicionado a la propiedad rala no fallan.
- 6.304 pares L,s: razones Chernoff y constantes 1/144,1/16 verificadas racionalmente.
- El union bound jerárquico condicionado normalizado por t con epsilon=1/4 permanece vacío a h=64 (cota log2/t=15) y se vuelve negativo a h=128 (-227). Es sólo un control de escala de la cota gruesa, no el umbral óptimo de existencia.

## Observaciones para coordinación

1. El filtro del injerto debe aplicarse a propiedades **sensibles a gadgets**, no a cualquier afirmación universal puntual. Una desigualdad algebraica válida para todos los grafos sigue siendo una afirmación universal y puede sobrevivir. Una propiedad hereditaria que ya prohíba todo regular grande también tolera injerto cuando éste viola la hipótesis. El argumento C1 certificado es específico de H y del cambio de constante K.
2. Controlar T0+T1 significa controlar relaciones XOR de **peso exactamente cero**. LOW-W del corpus pide peso <=m/y y también el extremo de anti-patrones. Hace falta un puente adicional para llamarlo LOW-W completo a peso 3. Esto no invalida el objetivo exacto, pero limita su suficiencia.
3. No hay bloqueante computacional ni resultado de aceptación: estos controles finitos no verifican un R asintótico concreto. No se fijó baseline; no hay PASS del plugin por aceptación humana.
