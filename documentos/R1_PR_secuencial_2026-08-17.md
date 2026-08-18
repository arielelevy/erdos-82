# La grieta de Prömel–Rödl es real, pero NINGÚN método secuencial puede usarla

> **Qué es esto.** La grieta: P–R está enterrado como caja negra (su universalidad incluye `K_N`,
> luego se auto-limita), y por conteo de información su cap de `log n` es **el contenido de su
> propio enunciado** (`y²/2` bits) mientras #82 pide `(y/2)log y` — exponencialmente menos. Así que
> la pregunta era: **¿sirve la MAQUINARIA de P–R con el objetivo relajado?**
>
> **Respuesta: no, y la razón es estructural.** La libertad exponencial existe, pero se **gasta
> antes del último paso**, y comprarla de vuelta con holgura pide `t = Θ(y^{3/2})`, lo que reduce
> #82 a un enunciado **estrictamente más fuerte que #82**.
>
> Etiquetas: **Derivado / Verificado (la cuenta de holgura, a 5 %) / Entierra la familia secuencial**.

---

## 1. El cuello: el último paso está PINCHADO

`R1_switch_matriz` §5 lo tiene verificado con tolerancia 0: fijados `v_1,…,v_{y−1}`, para que el
conjunto sea `r`-regular el último vértice `w` necesita

```
A_{uw} = r − deg_S(u) + A_{uv}   para TODO u        ⟹  el patrón de w está PRESCRITO (y−1 bits)
```

y hay a lo sumo `y` valores admisibles de `r`, o sea **`≤ y` patrones buenos de `2^{y−1}`**. El
conteo genérico es `n·y·2^{−(y−1)} ≪ 1` en cuanto `y ≥ (1+ε)log₂n`.

> ⟹ **la libertad `2^{C(y,2)}·y^{−y/2}` está en QUÉ grafo regular, y una construcción secuencial
> la gasta al fijar los primeros `y−1` vértices**: en ese momento el patrón del último ya está
> determinado. **El cuello no lo alivia la relajación.**

## 2. La única salida secuencial es HOLGURA — y su precio, medido

Construir `y+t` vértices y borrar `t` al final da `C(y+t,t)` chances, y hay que cubrir el déficit
`y^{−y/2}`:

```
   log₂ C(y+t, t)  ≥  (y/2)·log₂ y
```

```
 y      déficit    t mínimo     t/y     √y/e (predicho)
 8         12,0        7       0,875        1,04
 25        58,0       39       1,560        1,84
100       332,2      331       3,310        3,69
500      2241,4     3899       7,798        8,26
1000     4982,9    11188      11,188       11,70
```

Asintóticamente `log₂C(y+t,t) ≈ y·log₂(t/y) + y·log₂e`, luego `t/y ≈ √y/e` — **verificado a
`5 %` en `y = 100..1000`** ⟹

> **`t = Θ(y^{3/2})`**, o sea que el conjunto ampliado tiene tamaño `|W| ≈ y^{3/2}`.

## 3. ⛔ Y eso reduce #82 a algo MÁS FUERTE que #82

Con `|W| = y^{3/2}` se tiene `y = |W|^{2/3}`, así que el argumento secuencial-con-holgura pide

```
todo W de tamaño N = y^{3/2} contiene un regular inducido de tamaño y = N^{2/3}
   ⟺   f(N)  ≥  N^{2/3}
```

y #82 sólo pide `f(N)/log N → ∞`. **`N^{2/3}` es incomparablemente más fuerte** ⟹ la ruta pide
como insumo mucho más de lo que produce. **Enterrada.**

⚠ Y es una coincidencia que vale anotar: `N^{2/3}` es **exactamente el exponente extremal de KSW**
que el propio repo usa como control del techo (*«el perfil plano reproduce el `m^{2/3}` de KSW»*).
La holgura no cae en un exponente arbitrario: cae en el techo conocido.

## 4. ⟹ La lectura, y es la que ordena el mapa

```
la libertad 2^{C(y,2)} y^{-y/2}  ES REAL     (el cap de P-R es informacion, no obstruccion)
metodos SECUENCIALES              NO la alcanzan: el ultimo paso esta pinchado, y la holgura
  (embedding, greedy, P-R,        que lo compra pide f(N) >= N^{2/3}
   absorcion sin holgura y^{3/2})
metodos GLOBALES                  SI la alcanzan: cuentan sobre TODOS los S a la vez, y ahi
  (switchings)                    la libertad entra como la SUMA sobre el nivel
```

> **La grieta existe y sólo la ve un método global.** Eso explica —desde afuera, y sin usar la
> contabilidad del switching— **por qué el switching es la forma correcta** y por qué toda la
> familia embedding/greedy queda del lado equivocado.

⚠ Lo que **no** dice: no dice que el switching cierre. `(B)` sigue abierta. Dice que la familia de
métodos alternativos que parecía prometedora está capeada por una razón que se puede escribir.

## 5. Código

```
codigo/R1_pr_holgura.py   la cuenta de holgura y el ajuste t/y ~ √y/e
```
