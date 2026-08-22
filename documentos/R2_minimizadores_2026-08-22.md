# R2, el test que nunca se había corrido: la ruta es una REFORMULACIÓN de #82, no una reducción — y su ganancia por ronda no es iterable

> **Qué es esto.** R2 del brainstorm (`rutas_nuevas_2026-08-16.md`), que el plan del 22/08
> marcaba como «el test decisivo nunca se corrió» y que había que medir en los
> **minimizadores certificados**, no en hosts sanos —lo medido antes era circular—.
>
> Resultado, y son dos, ninguno el que el plan esperaba: **(a)** la ruta es una
> reformulación *equivalente* de #82, con demostración de dos líneas; **(b)** la ganancia
> por ronda medida (`α = 1,82` medio) **excede lo que la cota superior permite** (`√2`) en
> 18/18 hosts, o sea la hipótesis vale a un nivel y **no es iterable**.
>
> Etiquetas: **la ventana y la circularidad: Probadas / los `α`: Medidos, `F` exacto por
> CP-SAT, 18 hosts, seis órdenes / el alcance: `m ≤ 48`, minimizadores DE LA FAMILIA de la
> grilla, no globales — ver §5.**

---

## 1. El esquema, y la ventana que la cota superior le impone

R2 pide: para todo `G` en `n` vértices existe un inducido `G'` en `≥ cn` vértices con
`F(G) ≥ α F(G')`. Entonces `f(n) ≥ α f(cn)` e iterando con `c = ½`:

```
f(n) >= alpha^{log2 n} = n^{log2 alpha}     POLINOMIAL  <=>  alpha > 1
```

★ **Y `f(n) = O(√n)` (AKS/Dyson–McKay, teorema) cierra el otro lado**:

```
n^{log2 alpha} = O(n^{1/2})  ==>  log2 alpha <= 1/2  ==>  alpha <= sqrt2 = 1,41421
                  ventana:   1 < alpha <= sqrt 2
```

⚠ **El control que la escalera modular no cruzó y por eso murió**: ¿parar antes mejora el
exponente y vacía la ventana? **Acá no.** Con el piso de Ramsey en el resto,
`f(n) ≥ α^k·(½)log₂(n/2^k)`, y maximizar en `k` da `k = log₂n − 1/ln α`: **el exponente
sigue siendo `log₂α`**, cambia sólo la constante. ⟹ la ventana no se colapsa.

## 2. ★★ Pero la ruta es CIRCULAR: `α` está pinchado por `f` misma

**Proposición.** *Si el esquema vale con parámetro `α` para todo `n`, entonces
`α ≤ f(n)/f(n/2)` para todo `n`.*

**Prueba.** `f` es no decreciente: todo `G` en `n` vértices contiene un inducido en `n−1`,
y `F(G) ≥ F(G−v) ≥ f(n−1)`, luego `f(n) ≥ f(n−1)`. Sea ahora `G` el minimizador en `n`
vértices, `F(G) = f(n)`. El esquema pide un `G'` en `≥ n/2` vértices con
`F(G') ≤ F(G)/α = f(n)/α`. Pero `F(G') ≥ f(|G'|) ≥ f(n/2)`. Luego `f(n/2) ≤ f(n)/α`. ∎

⟹ **la conclusión del esquema, `f(n) ≥ n^{log₂α}`, nunca supera lo que `f` ya es.** R2 no
reduce #82 a un enunciado más débil: es #82 **reescrito** como «hay ganancia constante por
mitad». Sigue siendo una reformulación legítima —y como tal podría atacarse por estructura
sin conocer `f`— pero **no es una reducción**, y el plan la tenía anotada como si lo fuera.

★ Esto confirma por otra vía la sospecha del plan («R2 es el Teorema 2.2 del paper A en la
coordenada `F`, que el repo ya descartó porque `F` es entera y no compone») y la precisa: el
problema no es que `α > 1` sea falso —es **cierto y equivalente a la conjetura**—.

## 3. Medido: `α` exacto en 18 minimizadores certificados, seis órdenes

`α(G) = F(G) / min_{|U|=m/2} F(G[U])`, `F` exacto por CP-SAT, mitades por 14 muestras
aleatorias más descenso por intercambio.

```
   m   n   a min  a medio   a max  F medio    F/m   log2(a medio)
  28   3   1,833    1,889   2,000     10,7  0,381    0,918
  32   3   1,667    1,778   2,000     10,7  0,333    0,830
  36   3   1,857    1,952   2,000     12,3  0,343    0,965
  40   3   1,500    1,661   1,857     12,7  0,317    0,732
  44   3   1,750    1,833   2,000     14,0  0,318    0,874
  48   3   1,750    1,792   1,833     14,3  0,299    0,842
```

**(R-4) PODER ✓** el descenso bajó el mínimo en 5/18 hosts (5 unidades). No es mucho, y se
declara: el `min` sobre mitades es una **cota superior** del mínimo real.
**(R-1) VERDAD ✓** los 18 `F(G)` recalculados coinciden con el certificado de la grilla.

## 4. ★ Y el hallazgo: la ganancia por ronda NO ES ITERABLE

**`α > √2` en 18 de 18.** Si el esquema valiera con el `α = 1,817` medio para todo `G`,
daría `f(n) ≥ n^{0,86}`, que **contradice `f = O(√n)`**. Como la cota superior es teorema,
la conclusión es forzosa:

> **la caída de `F` al pasar a la mejor mitad, medida a un nivel, no se sostiene al
> iterarla.** La mitad que uno elige tiene `F` chico, pero *sus* mitades ya no siguen
> cayendo al mismo ritmo: el objeto que se elige no es un elemento de la familia sobre la
> que se recursa.

Y el déficit está cuantificado, que es justo el número que el plan decía que faltaba:

```
  ganancia de UN paso, medida            alpha = 1,817   (medio sobre 18 hosts)
  ganancia SOSTENIBLE, forzada por AKS   alpha <= 1,414
  ⟹ se pierde al menos un factor         1,817 / 1,414 = 1,29 por ronda
```

**Control independiente, y cierra**: la pendiente log-log **global** de `F` sobre los seis
órdenes es `0,614`, o sea un cociente por mitad de `2^{0,614} = 1,531` — contra el `1,817`
del paso único. **Un exceso del 19 %, medido de dos maneras que no comparten el
instrumento.** El paso único sobreestima; la composición es donde se paga.

## 5. ⚠ Alcance, y dónde estaría el cruce

- Estos son minimizadores **dentro de la familia de la grilla** (`grafo_tipos(m,h)`), no
  minimizadores globales de `F`. `F(G) ≥ f(m)`, con desigualdad posiblemente estricta ⟹ los
  `α` acotan por abajo el cociente **de la familia**, no el de `f`.
- `F/m` va de `0,38` a `0,29`: la familia sigue en régimen casi lineal. `α ≈ 2` es `2^1`.
- **(R-3) el discriminante prefijado dispara «R2 EN DUDA»**: `α_min` **cae** con `m`,
  pendiente `−0,158` por unidad de `log m`.
- ⚠ **Y aplicando la regla del `m` chico (novena aparición): ¿dónde estaría el cruce?**
  Sobre la recta de regresión (`α_min = 2,300 − 0,158·log m`), `α_min` toca `√2` en
  **`m ≈ 268`** y toca `1` en `m ≈ 3662`. A `m = 48` una celda ya cuesta 500 s con `F`
  exacto ⟹ **ni siquiera el primero de los dos está a tiro**, que es la misma pared del
  resto de la jornada.
  ★ Pero es la buena noticia del cálculo: `m ≈ 268` es mucho menos lejos que los `m ≈ 570`
  del cruce simpléctico o los `m ≥ 1024` de (RANK-R). **Es el objetivo computacional más
  cercano que quedó hoy en el mapa.**

## 6. Lo que R2 le deja al mapa

```
la ventana 1 < alpha <= sqrt2        PROBADA, y no se colapsa (control de parada cruzado)
la ruta es reduccion?                NO: es reformulacion EQUIVALENTE (Prop. §2)
alpha > 1 es falso?                  NO -- es cierto y equivalente a la conjetura
lo que si falla                      la ITERACION: 1,81 de un paso contra 1,41 sostenible
capeada por Ramsey?                  NO (el certificado es una composicion, no un hom final)
donde se decidiria                   m ~ 268 con F exacto: el objetivo mas CERCANO del mapa
```

⟹ **R2 sale de la lista de rutas por probar y entra al mapa negativo del §9 del paper**, con
la Proposición de §2 como enunciado (es corta y es el contenido) y el `1,81 vs 1,41` como la
medición que muestra dónde se pierde. No se reabre.

---

# Apéndice: la grilla de 108 está bien, y los tres errores de instrumento que lo hicieron parecer lo contrario

Corriendo R2, la fila `m=44 h=0,3 muestra=1` pareció fallar el control (R-1). **Era mío.**
Verificación independiente de las 108 filas, en modo decisión («¿existe un inducido regular
de tamaño `F+1`?», `codigo/verificar_grilla_108.py`):

```
  OK  (F+1 infactible, certificado):   68
  MAL (existe testigo mas grande):      0
  sin decidir (timeout, no se lee):    40      <- todas m >= 40, con limite de 90 s
```

⟹ **de las 68 filas donde la pregunta se pudo decidir, ninguna contradice el `F`
almacenado.** La grilla se sostiene y **R5 no se toca**.

**Los tres errores, que son la misma familia:**

1. **Leí el `k` de un timeout como valor.** Mi `F_exacto` bajaba desde `k = m` y devolvía
   `(k, False)` al primer `UNKNOWN`; el mensaje de (R-1) lo imprimía como «recalculado 16».
   ⚠ Es la trampa del descenso que yo mismo había sacado de la corrida de la VM **esa misma
   mañana**, reintroducida horas después.
2. **Pedí tamaño exactamente `k`, y así la existencia NO es monótona** (puede haber un
   inducido regular de `k+1` y ninguno de `k`), con lo cual el ascenso era inválido. El
   `certified_F` del repo ya lo hacía bien, con **tamaño `≥ k`**.
3. **Acusé al dato por un desacuerdo hacia abajo.** El assert era `ok and f_g == F`, así que
   abortaba incluso cuando `f_g == F` si mi cálculo no había cerrado.

> **Regla que cubre las tres: un cálculo que no cerró es una COTA, no un valor — y una cota
> inferior por debajo de un certificado no acusa al certificado, acusa al presupuesto.**
> Es la misma familia que la regla del 22/08 sobre la VM (una cota inferior no monótona es
> presupuesto, no objeto) y que la de aparear por semilla.

## Código

```
codigo/R2_minimizadores.py        (R-1)..(R-5) prefijados; F exacto ascendente con >= k
codigo/verificar_grilla_108.py    (G-1)..(G-3); modo decision, timeouts aparte
datos: codigo/resultados_funsearch/R2_minimizadores.json
       codigo/resultados_funsearch/verificar_grilla_108.json
```
