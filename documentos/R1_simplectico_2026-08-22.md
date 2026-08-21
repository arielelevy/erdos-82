# ★★★ El grafo SIMPLÉCTICO decide la rama B — y explica por qué TODOS los datos de `j=3` del repo son ilegibles

> **Qué es esto.** El test decisivo que `R1_ramaB_rango_LITERATURA_2026-08-22.md` §6 dejaba
> planteado como ataque **(i) directo**: los extremales de rango `F₂` mínimo son explícitos
> (el paper de `F₂`-rank los conecta con Hadamard simétricas y grafos fuertemente regulares),
> así que se toman y se les certifica `hom`. Corrido. **Y el resultado tiene dos mitades, y la
> segunda corrige a la primera.**
>
> Etiquetas: **el objeto y su rango: Probado (construcción explícita, rango verificado) /
> `hom`: Probado (CP-SAT ÓPTIMO en las dos direcciones, `m = 64` y `256`) / la ley del conteo:
> verificada a razón EXACTA 1,000 / el cruce fuera de clase: Probado (`α = √m` es teorema) /
> ⚠ el veredicto puntual «(LOW-W) refutada»: FALSO, y era mi propio script.**

---

## 1. El objeto

El teorema de `arXiv:2206.11625` dice que a `m = 2^n` con `n` **par** el rango `F₂` mínimo de
un grafo twin-free es exactamente `n`. La construcción canónica es la forma **simpléctica**:

```
vertices = F₂^n ,   u ~ v  ⟺  B(u,v) = 1 ,   B(u,v) = Σ_i (u_{2i-1}v_{2i} + u_{2i}v_{2i-1})
```

`B` es alternante sobre `F₂` (`B(v,v) = 2u₁u₂ = 0`) ⟹ diagonal nula, grafo simple; y
`v ↦ B(·,v)` es lineal e inyectiva (`B` no degenerada) ⟹ **`rank_{F₂}(A) = n` exacto**.

## 2. Medido, con criterios prefijados

```
--- n = 6,  m = 64,   cap = 2,5·log₂m = 15,0 ---
[S-1] rank_F2 = 6  = el MINIMO twin-free            ✓
[S-2] filas distintas = 64/64  (twin-free)          ✓
[S-3] conteo j=3 peso 0 = 651   ley C(m,3)/2^r = 651   razón 1,000   (= 10,2m = 0,159m²)
[S-4] ω = 7 (ÓPTIMO)   α = 8 (ÓPTIMO)   hom = 8   ≤ 15,0   → EN CLASE

--- n = 8,  m = 256,  cap = 20,0 ---
[S-1] rank_F2 = 8  = el MINIMO twin-free            ✓
[S-2] filas distintas = 256/256                     ✓
[S-3] conteo j=3 peso 0 = 10795  ley = 10795  razón 1,000  (= 42,2m = 0,165m²)
[S-4] ω = 9 (ÓPTIMO)   α = 16 (ÓPTIMO)  hom = 16  ≤ 20,0   → EN CLASE
```

★ **La ley `C(m,j)/2^r` da razón EXACTAMENTE 1,000** en los dos tamaños — mejor confirmación
que los `0,6–3,5 %` de los hosts recocidos, y era de esperar: acá el núcleo *es* un subespacio
con estructura, no uno «tipo aleatorio».

## 3. ⚠⚠ Y acá el veredicto puntual es FALSO — lo dio mi propio script

La primera versión de `R1_simplectico.py` concluía: *«EN CLASE, y con rango `F₂` MÍNIMO ⟹
`(LOW-W)` a `j=3` REFUTADA con un objeto explícito y clásico»*. **Es falso**, y por la trampa
más repetida del repo.

`α` del simpléctico **no es un número medido: es un teorema.** El máximo independiente es un
subespacio totalmente isotrópico maximal, de dimensión `n/2`, o sea

```
α = 2^{n/2} = √m   EXACTO      (medido: 8 = √64 ✓ ,  16 = √256 ✓)
```

y eso es **polinomial** contra un cap **logarítmico**:

```
  n      m     α = √m    cap 2,5n   ¿en clase?
  4     16        4        10,0        SÍ
  6     64        8        15,0        SÍ
  8    256       16        20,0        SÍ
 10   1024       32        25,0        NO   ← cruza acá
 12   4096       64        30,0        NO
 16  65536      256        40,0        NO
```

⟹ **la familia está en clase SÓLO hasta `m = 256` y sale en `m = 1024`.** Leer «en clase a
`m=256`» como refutación de `(LOW-W)` es exactamente la trampa del `m` chico. El script quedó
corregido para reportar el cruce en vez de dar un veredicto puntual.

## 4. ★★★ Pero lo que SÍ muestra es más importante que lo que no

> **El cruce cae en `m ≈ 512`, y TODOS los datos de `j=3` del repo están a `m ≤ 256`.**

O sea: **por debajo del cruce, «rango `F₂` mínimo» y «`C`-Ramsey» son compatibles** — hay un
objeto explícito y clásico que lo demuestra, con `hom` certificado óptimo. Y por lo tanto:

```
todos los hosts adversariales de j=3 del repo   m = 128, 256   -> DEBAJO del cruce
la tabla de R1_familia_unica §4                 m = 128        -> DEBAJO
la ley 64m^{j-2}/j! de R1_j4_refuta             m = 128, 256   -> DEBAJO
mi propia serie "r = 2log2m - 6"                m = 128, 256   -> DEBAJO
```

⟹ **ninguno de esos datos puede distinguir los dos modelos** (`r = log₂m + O(1)`, que refuta
`(LOW-W)` a `j=3`, contra `r = 2log₂m − O(1)`, que la sostiene), porque en todo ese rango los
dos son realizables en clase. Es la misma lección que la limitación que el README ya tiene
escrita (*«a `n ≤ 64` las escalas `2log₂n`, `n^{2/3}` y `0,3n` coinciden»*), aplicada al eje
del rango: **el `m` donde el repo mide es el `m` donde la pregunta no se ve.**

★ Y de paso queda una **predicción falsable** para la VM, que es lo que le faltaba al ítem 2
de la cola:

> A `m = 1024`, un grafo **en clase** no debería poder llegar a `rank_{F₂} = 10 = log₂m`.
> Si el recocido lo consigue, `(LOW-W)` a `j=3` está refutada. Si se estanca en
> `~2log₂m = 20`, `(RANK-R)` gana evidencia real por primera vez.

## 5. Y la evidencia estructural, ahora con nombre

El simpléctico **paga** su rango mínimo con `α = √m`. Esa es la primera evidencia concreta de
un **trade-off rango ↔ homogeneidad** sobre `F₂`:

```
rango minimo (log2 m)  =>  alpha = sqrt(m)        [simplectico: teorema]
alpha <= C log m       =>  ¿rango >= ? }           [(RANK-R): ABIERTO]
```

⚠ Con precisión: **un** punto de la frontera no da la curva. El simpléctico dice que *esa*
construcción paga `√m`; no dice que toda construcción de rango mínimo lo pague. Pero es la
canónica del teorema de rango mínimo, así que es el primer lugar donde mirar, y da la forma
del trade-off que `(RANK-R)` tendría que cuantificar.

## 6. Lo que hay que corregir de mis dos notas anteriores

```
R1_ramaB_rango_2026-08-22 §3   la ley "r = 2log2m - 6": ya degradada por la nota de
                               LITERATURA (un punto informativo); ahora ademas se sabe que
                               ese punto esta DEBAJO del cruce => no informa tampoco.
R1_ramaB_rango_LITERATURA §5   "a favor de que NO obstruye: el host de m=128 alcanza el
                               minimo estando en clase" -> se mantiene, pero con la
                               salvedad decisiva: m=128 esta debajo del cruce, donde eso es
                               posible SIN que diga nada del asintotico.
R1_ramaB_rango_LITERATURA §6   el test (i) predecia "alpha ~ 16 = sqrt(m) >> 20? -- 16 < 20,
                               podria estar JUSTO dentro". ✓ Acerto: esta dentro, y por eso
                               mismo no decide.
la ley conteo = C(m,j)/2^r     REFORZADA: razon 1,000 exacta en el simplectico.
```

## 7. Código

```
codigo/R1_simplectico.py   la construccion, (S-1)..(S-4) prefijados, hom por CP-SAT con
                           verificacion a mano del conjunto, y el reporte del CRUCE en vez
                           de un veredicto puntual.
```
