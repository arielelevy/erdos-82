# La masa admisible: el exponente `0,62` es un coeficiente central y en el ensemble vale `log₂(3/(4√pq))`

> **Qué es esto (03/09).** Ataque al Paso 4 que dejó abierto el gate del Lema Agregado
> (`GATE_lema_agregado_G2` §2). Resultado: la cota de masa queda **PROBADA en el modelo
> producto homogéneo / ensemble**, con exponente explícito
> `κ(p) := log₂(3/(4√(p(1−p))))`; en `p = ½`, `κ = log₂(3/2) = 0,584962…`, y en todo el
> rango operativo `p ∈ [½,0,544]`, `κ ≤ 0,590571`. La medición `≈ 0,62` a `k = 6,7,8`
> es el término finito `poly(k)`, no otro exponente.
>
> **Alcance preciso.** Esto cierra la masa del **ensemble** que necesita la iteración MW.
> No prueba todavía la misma cota sobre los `(k−1)`-subcores de un host fijo: transferir
> esta ley al host es exactamente la iteración pendiente de `lema_agregado_Hinf` §8.2.
> No se sube la etiqueta de la vara.
>
> Verificación independiente: `codigo/masa_admisible_43.py` (identidades de rama, 59/59;
> multiplicidades, 128/128 patrones; coeficientes hasta `k = 160`).

---

## 1. Una rama fija y las dos leyes de conservación — **Probado**

Sea `T = F∖{x}`, `n := |T| = k−1`. Fijamos una rama del predicado de compatibilidad:
`(q,p_a,p_b,π_a,π_b,e)`, donde `π_a=A_{xa}`, `π_b=A_{xb}` y
`D_x=q+e`, `e∈{0,1}`. Para `u∈T`, ponemos

```
base_u := deg_T(u)+A_au+A_bu,
s_u    := base_u−q ∈ {−1,0,+1},
n_−, n₀, n_+ := #{u:s_u=−1,0,+1}.
```

Los estados `−` y `+` fuerzan respectivamente `π_u=1` y `π_u=0`; en el estado `0`
el bit es libre. Sea `j := #{u:s_u=0, π_u=1}`. Las dos ecuaciones del predicado son

```
n_− + j + π_a + π_b = q + e                                      (grado de x),
n_− + (n₀−j) + (1−e) + p_a + p_b = q + 1                        (número de bajos).
```

Sumando y restando:

```
2j − n₀       = p_a+p_b−π_a−π_b                  =: d = O(1),       (M1)
n_+ − n_−     = n−2q−2e+π_a+π_b+p_a+p_b          =: Δ = O(1).       (M2)
```

Por (M1), cada asignación de estados con `n₀` centrales admite exactamente

```
C(n₀,(n₀+d)/2)
```

patrones de completación (cero si la paridad no corresponde). Por (M2), además,

```
Σ_u base_u = nq + n_+−n_− = nq+Δ,
Σ_u deg_T(u) = nq+Δ−deg_T(a)−deg_T(b),
```

o sea: **la suma de la secuencia de grados interna de `T` es fija en toda la rama**.
Ésta es la cancelación que permite usar MW/LW sin pagar un factor exponencial.

El script cruza estas cuatro afirmaciones directamente contra `Pi_de_T`, que copia el
predicado literal del gate: `59/59` ramas y `128/128` patrones, cero fallas.

## 2. El cociente `cuatro pasos / tres pasos` — **Probado**

Primero tomamos el producto homogéneo de densidad `p`, `̅p := 1−p`. Ignorando los dos
bits de borde `(a,b)`, que cuestan sólo una constante, el número de asignaciones de
estados en el denominador es

```
B_n(Δ) := [x^Δ](x^{−1}+1+x)^n ≤ 3^n.                              (D)
```

En el numerador sumamos, además, la masa producto de todos los patrones admisibles.
Las cuatro posibilidades por vértice son

```
estado −, π=1 : peso p,  paso (−1,0)
estado +, π=0 : peso ̅p, paso (+1,0)
estado 0, π=0 : peso ̅p, paso (0,−1)
estado 0, π=1 : peso p,  paso (0,+1).
```

Por (M1)–(M2), la suma es exactamente

```
C_n(Δ,d) := [x^Δz^d](p x^{−1}+̅p x+̅p z^{−1}+p z)^n.       (N)
```

En todo monomio de (N), la diferencia entre el número de factores `p` y el de factores
`̅p` es `−Δ+d = O(1)`. Elegimos una solución con las cuatro multiplicidades
`n/4+O(1)` (existe para toda paridad admisible). Un solo término multinomial da, por
Stirling,

```
C_n(Δ,d) ≥ k^{−C} · 4^n · (p̅p)^{n/2}
           = k^{−C} · (4√(p̅p))^n,                              (C)
```

con `C` absoluto; los corrimientos fijos sólo cambian la constante. No hay estimación
probabilística escondida: es un coeficiente positivo y basta un término central.

Dividiendo (C) por (D):

```
C_n(Δ,d)/B_n(Δ) ≥ k^{−C} · (4√(p̅p)/3)^n.                       (43)
```

Para `p=½`, la base es `2/3`. Equivalentemente, antes de multiplicar por la masa
`2^{-n}`, el número medio de patrones es `(4/3)^{n-o(n)}`. Ése es el origen exacto del
`n₀≈0,4n` observado por el gate: el denominador trinomial tiene `n₀≈n/3`, pero ponderar
por el binomial central desplaza el saddle y produce el factor `4/3`.

## 3. Meter los grafos internos de `T` — **Probado dado MW/LW ya leído**

Fijadas las incidencias de `a,b` sobre `T`, una asignación `(s_u)` prescribe la secuencia

```
d_u(T) = q+s_u−A_au−A_bu.
```

Todas estas secuencias:

- tienen la misma suma, por (M2);
- tienen spread acotado por una constante;
- están en el rango denso MW/LW en las rebanadas que consume la vara.

El argumento de `vara_8b_cita_2026-08-26.md` §2 aplica literalmente: en el cociente de
los números `N(d)` de realizaciones, el término lineal de los binomios cancela porque
`Σd` es fijo, el cuadrático cuesta `e^{O(1)}`, y el error MW/LW es uniforme. Por tanto

```
max_s N(d(s)) / min_s N(d(s)) ≤ e^{O(1)}.                           (MW-rama)
```

Las secuencias densas de spread acotado son gráficas para `k` grande; los finitos se
absorben en la constante. Multiplicar cada término de (D) y (N) por `N(d(s))` cambia
el cociente (43) sólo por `e^{O(1)}`. Las ramas posibles son `O(1)` y los solapes de
patrones entre ramas tienen multiplicidad `O(1)`, de modo que sumar ramas tampoco cambia
el exponente. Fijar el bit de una ancla (`Π_T^{bit}`) elimina o fija una coordenada y
cambia `n` por `n−O(1)`: la misma cota vale.

> **Lema de masa del ensemble.** Uniformemente en las rebanadas densas y en el bulk,
> para el modelo producto homogéneo de densidad `p∈[½,0,544]`,
> ```
>   ⟨ μ_p(Π_T^{bit}) ⟩_{T adm}
>       ≥ k^{−C} (4√(p(1−p))/3)^k
>       = m^{−κ(p)c−o(1)},
>   κ(p) := log₂(3/(4√(p(1−p)))) ≤ 0,590571.
> ```
> La misma afirmación sin fijar `bit` vale a fortiori.

## 4. Bookkeeping corregido — **Cuenta**

Con (H∞), `e(S) ≤ 2^k m^{−1+2η} = m^{c−1+2η}`. El error de la forma (DIR), usando el
lema anterior en el ensemble, queda

```
sqrt(e/⟨μ⟩) ≤ m^{((1+κ(p))c−1)/2 + η + o(1)}.
```

En el peor `p=0,544` del rango operativo (`κ=0,590571`):

```
T1  c=0,5356 : exponente = −0,07405 + η + o(1),
T2  c=0,5224 : exponente = −0,08455 + η + o(1).
```

En `p=½` son `−0,07555+η` y `−0,08601+η`. La medición finita del gate (`−0,62c`)
converge desde arriba porque (43) lleva un factor `k^{−C}`; el script da
`−log₂(ratio)/k = 0,675, 0,642, 0,620, 0,605` en `k=20,40,80,160` para `p=½`, hacia
`0,584962`.

⚠ Para comparar el error absoluto con la señal `0,94143^r`, no basta decir `η<0,08`.
En la peor celda `r≤k`, hace falta

```
((1−(1+κ)c)/(2c)) − η/c  >  −log₂(0,94143) = 0,087075… .
```

Con `p≤0,544`, esto permite `η<0,0275` en T1 y `η<0,0390` en T2 (menos un margen fijo).
La forma natural de (H∞) es `η=o(1)`, que `G(m,½)` satisface. La cláusula post-gate
`η<0,08` alcanzaba para que el error tendiera a cero, **no** para que quedara por debajo
de la vara; debe corregirse al ensamblar.

## 5. Qué cierra y qué no

```
álgebra de la rama (M1)–(M2)                 PROBADO
coeficiente cuatro-pasos / trinomial          PROBADO
masa del ensemble, κ(p) explícito             PROBADO dado MW/LW ya leído
explicación del 0,62 medido                    PROBADO: finito → κ(½)=0,584962
masa sobre subcores de un host fijo           ABIERTO: es la iteración MW
vara host                                     NO cambia de etiqueta
```

La ganancia real es que la iteración ya no tiene un «Paso 4 medido»: su input producto
queda demostrado, con mejor exponente y con la constante que hay que propagar. Lo que
resta es demostrar que el likelihood de elegir los vértices en el host no repondera esta
familia de subcores por un factor exponencial; ése es el lema de `k` niveles, no otra
cuenta de masa.
