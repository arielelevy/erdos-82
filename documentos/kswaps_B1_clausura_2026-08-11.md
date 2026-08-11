# Bloque 1 de la línea `k`-swaps: `c*_k < c_k` derivado, `k/log₂3` refutado, y el Lema P no transfiere

**2026-08-11.** Primer bloque del plan `kswaps_plan_2026-08-11.md`. Decide entre los dos
candidatos para el techo de la escalera. Etiquetas: **Probado / Cuenta / Medido (criterio
prefijado) / Refutado / Abierto**. Estado global: `estado_2026-08-09.md`.

## 1. El umbral de cercanía, derivado — **Cuenta, y C1 cumple**

Con `m^k` testigos (elección de `T_in`) de peso `(1−x)^y` e `y = c·log₂m`, el break-even
`m^k(1−x)^y > 1` pide `k + c·log₂(1−x) > 0`, o sea

> **`x*_k = 1 − 2^{−k/c*_k}`** — el `k` va en el **exponente**.

**C1 CUMPLE**: con `k = 1` reproduce exacto el `x* = 1 − 2^{−1/c*}` probado
(`consolidacion_RAM` §0).

## 2. ⚠ El Lema P **no transfiere** — **Probado (estructural) + Medido**

La restricción que *fija* `c*` en `k=1` es `2(1−x*) < x*` (⟹ `c* < 1/log₂3`), y viene del
**Lema P**, cuya prueba entera es una línea:

```
D(c, z_a) = m − D(a,c) ,   z_a = 𝟙 − A_a      (la INVOLUCIÓN COMPLEMENTO de {0,1}^m)
```

Para `k ≥ 2` el estadístico de acuerdo es `|T ∩ N(w)| ∈ {0,…,k}`, de `k+1` valores:
**no hay antípoda**, y el conjunto lejano no tiene por qué vivir en una bola. Lo que **sí**
sobrevive es la desigualdad triangular — el acuerdo es transitivo por `w`, luego

> **`d_k(T,T') := #{w : |T∩N(w)| ≠ |T'∩N(w)|}/m` es una pseudométrica.**
> *(Verificado: 0 fallas / 67.200 tripletas, `k = 1,2,3` — criterio D0.)*

pero sin antípoda no hay bola donde aplicarla. **Medido** (`verificar_kswaps_clausura.py`,
`m = 96`, 700 `k`-sets por celda):

```
                    lejanos    diam(W)   diam/(1−x*)     [Lema P daría ≤ 2]
gnp   k=1              0          —           —          la pobreza NO ocurre
gnp   k=2            233       0.8125       2.44         VIOLA
gnp   k=3            537       0.8750       2.62         VIOLA
twin  k=1            336       0.3646       1.09         D1 ✓ (reproduce el Lema P)
twin  k=2            249       1.0000       3.00         máximo posible
twin  k=3            559       1.0000       3.00         máximo posible
```

- **D1 CUMPLE** donde es evaluable: en `twin` (único host donde el conjunto lejano a `k=1`
  no es vacío) el script reproduce la cota del Lema P (`1.09 ≤ 2`). ⚠ En `gnp` **no se puede
  evaluar** porque no hay lejanos — que es exactamente lo que `RAM_clausura_dicotomia` §5
  midió («la pobreza no ocurre en minimizadores reales»).
- **D2**: `2.44 / 2.62` cae en la zona que declaré NO RESUELTA `(2,3)`. Pero la lectura
  directa —¿vale `diam ≤ 2(1−x*)`?— es `ratio ≤ 2`, y **está violada en las dos celdas**.
  En el control es `3.00`, el máximo posible. ⟹ **la conclusión del Lema P es falsa para
  `k ≥ 2`**, consistente con el argumento estructural.
- **D3 mal diseñado**: pedí `frac(d_k = 0) > 0.05` en gemelos y da `0.014/0.000/0.000`. A
  `k ≥ 2` dos `k`-sets distintos casi nunca tienen perfil idéntico sobre las `m`
  coordenadas, así que ese estadístico no es el control correcto. El control **sí** aparece
  por otra vía: `twin` es el único host con lejanos a `k=1`, y satura `diam = 1` a `k ≥ 2`.

## 3. ★ La restricción que faltaba, y sale derivada

Mirando **por qué** crece el conjunto lejano (0 → 233 → 537 en gnp) aparece la cuenta que
resuelve el bloque. La distancia típica entre `k`-sets es `1 − p_k` con
`p_k = C(2k,k)/4^k`:

```
k              1       2       3       4       6       8
1 − p_k      0.500   0.625   0.6875  0.7266  0.7744  0.8036   → 1
```

mientras que `c*_k = k/log₂3` deja `x*_k = 1 − 2^{−log₂3} = 2/3` **fijo para todo `k`**. A
`k = 3` la distancia típica (`0.6875`) ya supera el umbral: **la cercanía se vuelve
vacía**. Para que el testigo típico sea cercano hace falta `x*_k > 1 − p_k`, o sea

> **`1 − 2^{−k/c*_k} > 1 − p_k  ⟺  k/c*_k > log₂(1/p_k)  ⟺  c*_k < k/log₂(1/p_k) = c_k`.**
>
> **El umbral de clausura está acotado por el de disponibilidad.** Es lo esperable —no se
> puede cerrar más allá de lo que hay— pero no estaba escrito, y decide el bloque.

```
k                       1      2      3      4      6      8
c_k (disponibilidad)  1.000  1.413  1.788  2.138  2.793  3.407
k/log₂3               0.631  1.262  1.893  2.524  3.786  5.048   ← supera c_k desde k=4 ✗
0.63·c_k              0.631  0.891  1.128  1.348  1.761  2.148   ← respeta c_k ✓
```

## 4. Veredicto

```
x*_k = 1 − 2^{−k/c*_k}                          CUENTA      C1 cumple (k=1 exacto)
d_k es pseudométrica                            PROBADO     D0: 0/67.200
Lema P (bola) no transfiere a k ≥ 2             PROBADO     sin involución complemento
                                                + MEDIDO    diam/(1−x*) = 2.44/2.62 > 2;
                                                            control satura en 3.00
★ c*_k < c_k (clausura ≤ disponibilidad)        CUENTA      §3, derivada
★ c*_k = k/log₂3                                REFUTADO    viola c*_k < c_k desde k=4
c*_k = 0.63·c_k                                 FORMA OK    respeta c*_k < c_k; pero la
                                                CONJETURA   constante 0.63 venía del Lema P,
                                                            que ya no está disponible
C2 (falsificador de la línea)                   NO SE       c*_k < c_k → ∞: la escalera
                                                ACTIVA      sigue en pie, k = ω(1) ⟹ #82
```

**La foto**: el bloque hizo lo que tenía que hacer — mató un candidato con certificado y
dejó el otro con la forma correcta pero sin constante. La línea **no muere** (C2 no se
activa: `c_k → ∞` y la clausura está acotada por él, no por una constante). Y el trabajo
que queda quedó identificado y es concreto:

> **Bloque 1b — reemplazar el Lema P por conteo.** El Lema P existe para convertir el caso
> *pobre* en usable vía geometría. Sin antípoda hay que matar el caso pobre **contando**, y
> hay un indicio fuerte a favor: en `gnp` a `k=1` el conjunto lejano es **literalmente
> vacío** (0 de 700), o sea la pobreza no ocurre en hosts cuasialeatorios; y con `m^k`
> testigos en vez de `m` la presión de conteo sólo aumenta. Lo que hay que probar es que
> la pobreza fuerza estructura (módulo/gemelos) ⟹ **A1/A2**, que es además la rama que el
> Bloque 2 necesita a escala `ω(log m)`.

⚠ **Lo que NO se puede leer de acá**: nada sobre la constante de `c*_k`, ni sobre `k ≥ 4`
(medido sólo `k ≤ 3`), ni ningún valor absoluto a `m = 96`.
