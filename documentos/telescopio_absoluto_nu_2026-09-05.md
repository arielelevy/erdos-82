# RAM: telescopio absoluto antes de tomar la norma de celdas

## 0. Protocolo previo — mismo frente, sin supremum puntual

La familia de `raices_J0_forzado_2026-09-05.md` descarta exigir errores
relativos uniformes en todas las celdas. La medida necesaria ya está en
`COLAe_A3_markov_layercake_2026-09-02.md`: `nu(c) proporcional a den_c^2`.
Se testea una identidad telescópica **sin divisiones intermedias**.

Para cada celda c de tamaño w, normalizar las sumas del nivel ell por
el número de todos los prefijos `binom(n-w,ell-w)`, no por los admisibles.
`M_ell=K M_{ell+1}`, `chi_ell=K chi_{ell+1}`, con terminales indicador
compatible y el mismo indicador por la paridad de c. Definir

```
Z_{ell,c}=avg_{T superset c, |T|=ell} M_ell(T),
Y_{ell,c}=avg_{T superset c, |T|=ell} chi_ell(T),
s_c^P=chi_w(c)/M_w(c),
B_{ell,c}=avg_T sqrt(e_T) sqrt(K M_{ell+1}^2(T)).
```

Si `M_w(c)=0`, no hay completación gráfica compatible; se toma `s_c^P=0`.
El candidato a testear es

```
|Z_{ell+1,c}-Z_{ell,c}| <= B_{ell,c},
|Y_{ell+1,c}-Y_{ell,c}| <= B_{ell,c},
|Y_{k,c}-s_c^P Z_{k,c}| <= 2 sum_ell B_{ell,c}.             (TA)
```

**Criterio prefijado:** cualquier violación mayor que `1e-11` en los
controles locales o en (TA) corta el candidato. Los conteos terminales
se verifican contra enumeración directa del host. Luego se verifica
Minkowski en L2 sobre **todas** las celdas, sin descartar las de den cero.

Instrumento Julia nuevo, independiente del DP de histogramas: producto
etiquetado a `k=5`, `(q,pa,pb)=(2,1,1)`, `w=2,4`; todos sus `2^20`
patrones. Hosts de `m=10,12`, tres semillas, con un core compatible
plantado para no tener denominador total cero. Las otras aristas son
monedas independientes. No se afirma que estos hosts estén en clase.

### 0.1 Refinamiento prefijado antes del segundo control

El primer control pasó. Antes de la nueva corrida se define
`h_{ell,c}=chi_ell-s_c^P M_ell`, armónico para K, y
`V_{ell,c}=K h_{ell+1,c}^2-h_{ell,c}^2`.
Como los conteos de todos los patrones suman la cantidad exacta de
vértices disponibles, `sum mu D=0`; se puede restar `h_{ell,c}(T)`
**dentro** del paso CS. Se testeará

```
A_{ell,c}=avg_T sqrt(e_T V_{ell,c}(T)),
|Delta(Y-s_c^P Z)|<=A_{ell,c},
|Y_{k,c}-s_c^P Z_{k,c}|<=sum_ell A_{ell,c}.
```

Misma tolerancia `1e-11`, mismas celdas y mismos hosts. Control adicional:
en celdas con `|s_c^P|=1`, todas las varianzas y el residual deben ser
cero (tolerancia `1e-12`). Se conserva la comparación con el control
anterior de `2B` y no se elimina ningún caso con conteo cero.

### 0.2 Control adicional prefijado: presupuesto de varianza producto

Se verificará, sobre **todos** los prefijos etiquetados iniciales de
los mismos modelos `k=5, w=2,4`, la identidad
`sum_ell E_P[V_{ell,c}|c]=M_w(c)(1-(s_c^P)^2)`.
Tolerancia `1e-12`; no se confundirá esta identidad producto con una
cota del promedio sobre prefijos de un host fijo.

## 1. Telescopio centrado — Probado, verificación local; sin gate independiente

Fijar `(a,b)`, la rebanada, k, w y un universo común de n vértices
elegibles que no contiene las anclas. Todas las celdas son w-subconjuntos
de ese universo. El kernel es el producto homogéneo consistente sobre
los bits de aristas; en los controles, `p=1/2`. Se extienden por cero
M y chi fuera de admisibilidad.

Para cada prefijo T de tamaño ell, contar **todos** los patrones de los
`n-ell` vértices disponibles:

```
N_T(pi)=(n-ell) mu_T(pi)(1+D_T(pi)),
e_T=sum_pi mu_T(pi) D_T(pi)^2,
sum_pi mu_T(pi) D_T(pi)=0.                                (normalización)
```

El último cero usa los conteos reales sin eliminar vértices ni patrones.
Los reemplazos de perfiles no homogéneos por el kernel consistente no
se absorben gratuitamente: necesitarían sus propios términos de error.

Definir el peso centrado `h_{ell,c}=chi_ell-s_c^P M_ell`. Cumple
`K h_{ell+1,c}=h_{ell,c}`, `h_{w,c}(c)=0`. Escribimos

```
V_{ell,c}(T)=K(h_{ell+1,c}^2)(T)-h_{ell,c}(T)^2 >= 0,
A_{ell,c}=avg_{T superset c, |T|=ell} sqrt(e_T V_{ell,c}(T)).
```

**Identidad exacta.** Para `R_{ell,c}=Y_{ell,c}-s_c^P Z_{ell,c}`,

```
R_{ell+1,c}-R_{ell,c}
 = avg_T sum_pi mu_T(pi) D_T(pi)
             [h_{ell+1,c}(T+pi)-h_{ell,c}(T)].             (TC-id)
```

Prueba: el doble conteo de extensiones convierte el promedio uniforme
del nivel ell+1 en el promedio, sobre T, del promedio sobre los `n-ell`
vértices disponibles. La identidad combinatoria que normaliza es
`(n-ell) binom(n-w,ell-w)=(ell+1-w) binom(n-w,ell+1-w)`.
Se resta el promedio producto, que es h por armonicidad. Finalmente
se resta h dentro del corchete usando la normalización. Fin.

Cauchy–Schwarz **sólo en patrones** entrega

```
|R_{ell+1,c}-R_{ell,c}| <= A_{ell,c},
|R_{k,c}| <= sum_{ell=w}^{k-1} A_{ell,c}.                 (TC)
```

No se divide por ningún Z intermedio ni se exige `u_ell<=1/2`.
También `A_{ell,c}<=2B_{ell,c}`, porque `|chi|<=M`, `|s_c^P|<=1`
y restar la media sólo reduce el segundo momento.

## 2. La medida den² aparece exactamente — Reducción probada

Sea `B=binom(n-w,k-w)`. En el nivel terminal,
`Z_{k,c}=den_c/B`, `Y_{k,c}=T_c/B`. Si `sum_c den_c²>0`, definir

```
zeta := sum_{ell=w}^{k-1} ||A_ell||_2 / ||Z_k||_2,
nu(c)=den_c²/sum_d den_d²,
s_c^H=T_c/den_c  (sólo importa donde den_c>0).
```

Minkowski aplicado a (TC) da las dos desigualdades

```
E_nu[ |s^H-s^P|² ] <= zeta²,
sqrt(Lambda_w^H) <= sqrt(E_nu[ |s^P|² ]) + zeta.          (NU-TC)
```

Las celdas con den cero se conservan en los vectores A; en el extremo
R_k son cero, de modo que no crean cocientes 0/0. B es común a las
celdas y cancela. Si un aparato usa universos de distinto tamaño,
debe restituir B_c **antes** de formar la norma.

**Versión de cola, la que pide el layer-cake.** Para `0<=v<u<=1`,

```
nu(|s^H|>=u^r)
 <= nu(|s^P|>v^r) + zeta²/(u^r-v^r)²,    r=k-w.         (NU-cola)
```

Es inclusión de eventos y Markov aplicado al error cuadrático.
Por ejemplo, si `v<rho0`, `v^r<=rho0^r/2`,

```
nu(|s^P|>v^r) <= m^{-2delta}/2,
zeta² <= rho0^{2r} m^{-2delta}/8,
```

entonces `nu(|s^H|>=u^r)<=m^{-2delta}` para todo `u>rho0`.
Ésta es una condición suficiente para la cola de A3, pues allí
`C_TD(u)<=2delta`. **Los dos antecedentes siguen abiertos** en el host.

## 3. Qué compra el centrado — Probado

Si `|s_c^P|=1` y `M_w(c)>0`, la variable terminal con valores `+1/-1`
tiene signo constante en toda completación compatible de c. Todos los
patrones finitos tienen probabilidad positiva en el producto, por lo
que también son ésas las únicas completaciones posibles en un host.
Así, `chi_ell=s_c^P M_ell` en todos los prefijos que contienen c:

```
h_{ell,c}=0, V_{ell,c}=0, A_{ell,c}=0, R_{k,c}=0.
```

Esto incluye la familia forzada de la nota hermana. La cota relativa
de **conteos** es vacía allí, pero la transferencia de **paridad** es
exacta. La obstrucción no desaparece de la vara: esa celda contribuye
`(s_c^P)^2=1` al término `E_nu[(s^P)^2]`. Su masa nu sigue siendo
el dato necesario. El centrado separa las dos cuestiones.

## 4. Presupuesto producto de varianza — Probado, no transferido al host

Para la evolución producto iniciada en c, la identidad de varianza
condicional implica

```
E_P[V_{ell,c}|c]
 = E_P[h_{ell+1,c}²|c]-E_P[h_{ell,c}²|c].
```

Sumando, con `h_w=0` y `h_k=(sigma-s_c^P) 1_compat`,

```
sum_ell E_P[V_{ell,c}|c] = M_w(c)(1-(s_c^P)^2).           (VP)
```

El término derecho se anula exactamente en las celdas deterministas.
Pero (VP) no controla zeta: sus promedios son producto, mientras A
usa prefijos de un **host fijo**, y la normalización final es cuadrática
en los conteos. Volver a CS en los prefijos puede perder la ganancia
de la raíz; no se reemplaza el abierto por esa aplicación sin cota.

## 5. Validación reproducible — Medido

`codigo/telescopio_absoluto_nu.jl`, log
`codigo/resultados_funsearch/telescopio_absoluto_nu_2026-09-05.log`:

- Instrumento independiente del DP de histogramas: `2^20` patrones
  etiquetados en cada uno de los modelos `w=2,4`, 605 compatibles por modelo.
- 12 pruebas host/semilla/w, **1059 celdas** (incluidas las de den cero).
- **2994 comprobaciones locales** para Y y Z, más 1497 comprobaciones
  del incremento centrado; telescopios y normas globales sin fallas.
- **716** pasos tienen la cota relativa anterior por encima de 1/2;
  las identidades y cotas absolutas siguen pasando.
- En `w=2`, la cota centrada vale entre `0.4214` y `0.4583` de `2B`.
  En `w=4`, el residual y la cota centrada son cero en todos los hosts.
- Las cotas de `w=2` siguen siendo **vacías para la vara** a estos tamaños:
  zeta está entre `2.66` y `13.58`. No se reclama contracción medida.
- (VP) verificada sobre **16416 prefijos iniciales** etiquetados,
  incluyendo los incompatibles; sin fallas a tolerancia `1e-12`.

## 6. Disposición del frente

**Probado localmente, sin gate independiente:** (TC-id), (TC), (NU-TC),
(NU-cola), anulación en celdas deterministas y (VP).

**Abierto:** controlar bajo las hipótesis del host (i) la masa nu de las
celdas donde la paridad producto no cancela; (ii) zeta, el error acumulado
de varianzas centradas promediadas en el host. No se pide ya un supremum
relativo falso para todos los J0. No se demuestra todavía la vara ni RAM.
