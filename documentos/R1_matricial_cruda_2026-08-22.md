# §6 reescrita: la cadena matricial en CRUDO — el «matiz a favor» del gate es FALSO, y §6 y §7 son la MISMA obstrucción

> **Qué es esto.** El ítem 1 del orden de trabajo del plan unificado: reescribir la parte
> matricial de §6, que el gate B tumbó (hallazgo B7). El gate había dejado flotando un matiz
> **a favor** que nadie evaluó — *«como el contraejemplo a `B_spec` global quedó retirado el
> mismo día, la cadena podría cerrarse con `B_spec` CRUDA sin refutación conocida»*.
> **Testeado: es falso.** Y al testearlo salió la forma cerrada del objeto, que explica el
> baseline que la nota original reportaba como número empírico y que **une §6 con §7**.
>
> Etiquetas: **Probado (la cadena en crudo es válida) / Refutado con medición (`B_spec` cruda
> falla EN CLASE, por densidad sola) / Derivada + verificada a 3,3 % (la ley cerrada) /
> Derivada (la unión con §7).**

---

## 1. La cadena en crudo ES válida — el gate tenía razón en los dos lados

La cadena de `R1_dualidad_tensor` §1 es
```
|Σ'ρ³|  ≤  Σ'|ρ|³  ≤  Σ'ρ²  ≤  tr(M⁴)/m²  ≤  σ_max(M)²·‖M‖_F²/m²  =  σ_max(M)²
```
y usa dos propiedades de la matriz `±1` **cruda**: `|ρ| ≤ 1` (las filas tienen norma
**exactamente** `√m`) y `‖M‖_F² = m²` (todas las entradas son `±1`). **Verificado exacto** en
las 12 celdas: `max|ρ| = 1,0000` y `‖M‖_F²/m² = 1,000000`.

⟹ el gate acierta en las dos direcciones: **(a)** sustituir `σ_max` por el del objeto
centrado/deflactado **no es válido**, porque ninguna de las dos propiedades sobrevive al
centrado; **(b)** en crudo la cadena **se sostiene**, así que la pregunta correcta es si
`B_spec` **cruda** vale en clase.

## 2. ★ El matiz a favor es FALSO: `B_spec` cruda falla en clase, por DENSIDAD sola

La dirección de todo-unos ya lo obliga: `σ_max(M) ≥ |𝟙ᵀM𝟙|/m ≈ m·|1−2q|`, así que
`σ_max = O(√m)` **exige** `|1−2q| = O(m^{−1/2})` — densidad a `o(1)` de `½` exacto. La clase
`C`-Ramsey sólo entrega una ventana de ancho **constante**. Medido (`gnp(m,q)`, `m` hasta 1024):

```
   q    σ_max al doblar m        razón      σ_max/m   |1−2q|   C est.  ¿en clase?
0,50    32 → 45 → 64            1,40/1,42    0,063    0,000    2,00      sí
0,55    33 → 61 → 110           1,86/1,81    0,108    0,100    2,32      sí
0,60    53 → 107 → 209          2,02/1,96    0,204    0,200    2,71      sí
0,70   101 → 206 → 412          2,04/2,00    0,402    0,400    3,89      sí
```

`√m` daría razón `1,41`; `m` daría `2,00`. ⟹ **`σ_max = Θ(m)` para todo `q` separado de `½`**,
y `σ_max/m → |1−2q|` a tres cifras. Los cuatro hosts están **en clase** (`C` por primer
momento —no greedy, que subestima 40–60 %— y `q` dentro de la ventana `2^{−2/C}` de su propio
`C`).

⟹ **no hace falta el `2com` ni comunidades**: la densidad sola refuta `B_spec` cruda en clase.
El matiz del gate queda cerrado en negativo.

## 3. ★★ Y no es la cota: es el OBJETO. Con ley cerrada

La pregunta que decide si el §2 importa: ¿se infla la **cota** o se infla el **objeto**?
Escribiendo `ρ_off = μ + ξ` con `μ = (1−2q)²` (el offset que el spike de densidad mete en la
correlación) y `Var(ξ) ≈ 1/m`:

```
E[ρ³] = μ³ + 3μ·Var(ξ)      ⟹      Σ'ρ³ / m²  =  μ³ + 3μ/m
```

**Verificado** (las 9 celdas con `μ > 0`): razón medido/ley `= 0,993 / 0,967` (`q=0,55`),
`0,980 / 0,984` (`q=0,60`), `0,970 / 0,994` (`q=0,70`) a `m = 512 / 1024` — **ajuste a 3,3 % a
`m = 1024`**. Las filas de `m = 256` quedan `14–18 %` abajo (tamaño finito) y convergen.
A `q = ½` el medido es `≈ 10⁻⁷` (el momento impar cancela), consistente con `μ = 0`.

⟹ **`Σ'ρ³ = Θ(m²)` para todo `q` separado de `½`**: el objeto se infla, y ninguna cota mejor
lo salva.

## 4. ★ La parte matricial, en forma cerrada — y el baseline `3` queda DERIVADO

```
matricial  =  (6m−8)·m³·Σ'ρ³  +  (3m−2)·m⁴
           =  6m⁶μ³  +  18m⁵μ  +  3m⁵  +  O(m⁴)
⟹  matricial/m⁵  =  3 + 18μ + 6m·μ³
```

★ **A `q = ½` (`μ = 0`) la fórmula da exactamente `3`**, y `R1_dualidad_tensor` §2 **medía**
`2,974` (`gnp`, `m=128`) y `2,998` (`gnp`, `m=256`). El número que esa nota reportaba como
baseline empírico —y contra el que calibraba los dientes de `j=3`— **ahora está derivado**.

Y la condición para que la cadena entregue `O(m⁵)` queda explícita:

> **`matricial = O(m⁵)  ⟺  6m·μ³ = O(1)  ⟺  |1−2q| = O(m^{−1/6})`.**

## 5. ★★★ Y ahí §6 y §7 resultan la MISMA obstrucción

La ventana de densidad que la clase `C`-Ramsey entrega es (§7,
`R1_cap_en_C_2026-08-21.md`) `|1−2q| ≤ 2^{1−2/C} − 1`, que es una **constante** para cada `C`
y **crece** con `C`. Pero §4 pide `|1−2q| = O(m^{−1/6})`, que **tiende a 0**. Igualando:

```
2^{1−2/C} − 1 = O(m^{−1/6})      ⟹      C → 2   cuando m → ∞
```

⟹ **la cadena matricial de §6 entrega `O(m⁵)` sólo en el extremo degenerado `C ↓ 2`** — el
mismo punto donde la ventana de densidad de §7 colapsa al punto `½`. Y #82 pide `C → ∞`.

> **Las dos obstrucciones no son independientes: son una, vista dos veces.** La maquinaria de
> 2º momento / matricial funciona exactamente donde el pinning de densidad de Ramsey es
> apretado, y ese pinning se afloja monótonamente con `C` hasta desaparecer. §7 no es «la otra
> palanca»: es **la razón cuantitativa de por qué §6 se degrada**.

Eso es mejor para el paper que dos secciones paralelas: es **un** teorema de obstrucción con
un parámetro (`C`) y dos consecuencias.

## 6. Qué queda de §6, con etiquetas

```
la cadena en crudo                       PROBADA válida (|rho|<=1 y ||M||_F^2=m^2 exactos)
sustituir sigma_max por el centrado      INVÁLIDO (el gate, confirmado)
B_spec CRUDA en clase                    REFUTADA con medición: falla por densidad sola,
                                         sin comunidades. El matiz del gate, cerrado.
Sum'rho^3 = m^2(mu^3 + 3mu/m)            DERIVADA + verificada a 3,3 % (m=1024)
matricial/m^5 = 3 + 18mu + 6m mu^3       DERIVADA; explica el baseline 3 que la nota medía
matricial = O(m^5)                       ⟺ |1-2q| = O(m^{-1/6}) ⟹ sólo en C ↓ 2
la descomposición ΣT₃⁴ = matricial + D   INTACTA (Lema C, error 0 en int64)
el 100 % de la inflación de j=3 en D     INTACTO (los dientes de la nota original)
```

⚠ **Lo que esto NO toca**: los Lemas D (dualidad), C (descomposición) y S (Schur nivel 2)
siguen Probados con error `0`; y el hecho medido de que el 2º momento es ciego a los
adversariales de `j=3` sigue en pie — de hecho **se refuerza**, porque ahora la parte
matricial tiene fórmula y se puede restar exactamente en vez de calibrarla.

⚠ Y una salvedad de alcance: la medición es sobre `gnp(m,q)`, o sea el spike de densidad
**puro**. Hosts con comunidades o con perfil heterogéneo meten offset en `ρ` por otra vía
(`aks` mide `3,410` contra el `3` de la fórmula a `μ=0`, y `2com` mide `4,017`), así que la
fórmula del §4 es el término de **densidad**, no la descomposición completa del baseline.

## 7. Código

```
codigo/R1_matricial_cruda.py   criterios (M-1)..(M-5) prefijados: validez de la cadena en
                               crudo, escalado de sigma_max por densidad, el objeto contra la
                               ley cerrada, y la forma cerrada de la parte matricial.
```
