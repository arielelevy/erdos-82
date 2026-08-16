# FR1b: su "identidad EXACTA" es una tautología — el último *verificar* pendiente, cerrado

**2026-08-16.** `MAPA` §2 tenía como ítem 3: *"Verificar `f_recentrado_test.jl`: FR1b afirma
haber verificado una identidad que el motor dice imposible; lo más probable es que haya
medido una tautología de conteo."* **Confirmado, y con el mecanismo exacto.** Estado
global: `estado_2026-08-09.md`.

## 1. Qué chequea realmente el flag

`qchi_par` devuelve `(qb, okid)`, y `okid` —el que se imprime como *"identidad EXACTA"*—
compara **sólo en la diagonal**:

```
prod_v (1 + z_v(u)²)  ==  prod_v 1/p_u(bit observado)
```

Con la normalización de Bernoulli `z = (x − q)/√(q(1−q))` y `x ∈ {0,1}`, eso es una
identidad **coordenada por coordenada**:

```
x = 1 :  z =  √((1−q)/q)    ⟹  1 + z² = 1 + (1−q)/q = 1/q
x = 0 :  z = −√(q/(1−q))    ⟹  1 + z² = 1 + q/(1−q) = 1/(1−q)
```

⟹ `1 + z² = 1/p(bit observado)` **siempre**, para cualquier `q`. El producto sobre `v` da
la identidad, y **no depende del host, ni de la densidad, ni de la convención de centrado**.

Verificado numéricamente con `q` distintos en cada coordenada —el caso "por par", que es
donde el flag pretendía decir algo—: **peor error relativo `4,5e−16`** en seis pruebas.

## 2. Qué NO verifica

**No verifica la identidad de Parseval por pares.** El flag pasa idéntico con centrado por
columna, por par, o con cualquier `Qref` que se le pase: es ciego a exactamente aquello que
tenía que discriminar. Es el modo de falla que el repo ya tiene nombrado — *el criterio
pasa degeneradamente* — y es el mismo que apareció el 16/08 en la columna "residual" del
test de `(H2)` por escala.

## 3. Y no contradice al test del motor

La sospecha original era que FR1b afirmaba algo que `lm1_motor` había mostrado imposible.
**No hay contradicción: son objetos distintos.** El motor mide la anulación **off-diagonal**
—`1 + z_v(u)z_v(u′) = 0` cuando `u, u′` difieren en `v`—, que es la que sólo vale con
centrado por columna. La diagonal de FR1b es otra cosa y es trivialmente cierta. Medido en
el mismo host:

```
diagonal  (lo que FR1b chequea)   error máx = 6,2e−16      <- exacta, y tautológica
off-diag  (lo que mide el motor)  media |prod| = 0,63      <- O(1), no se anula
```

## 4. Consecuencia

- **El valor `Q/esc` que FR1b reporta sigue siendo un dato** (es el χ² medido); lo que hay
  que retirar es la etiqueta *"identidad EXACTA"*, que no respalda nada.
- **`F.3(b) aparato por-par`** figura en `RAM_cierre` §2 como *"PROBADO + MEDIDO (L2.1-par,
  RF2 (2e−16), FR1b/FR2)"*. El `FR1b` de esa lista **no aporta evidencia**; los otros dos sí.
  Corresponde sacarlo de la lista de respaldos, no bajar la etiqueta del ítem.
- Regla que esto vuelve a confirmar: **un flag de identidad tiene que fallar en algún
  input**. Si no existe un caso donde dé falso, no está midiendo nada.
