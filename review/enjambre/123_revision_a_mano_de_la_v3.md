# Encargo 123 · Revisión línea por línea del material nuevo de la v3

24/12/2026. Un agente (Claude Opus 5.6), por lectura y rehaciendo las cuentas. **No es la revisión a mano de Ariel ni un
gate multiagente**: la frase de la v3 «has not yet been checked by hand» tiene que quedar.

**Dictamen corto.** No encontré ningún paso de las pruebas que falle, con las citas externas supuestas. Falla una frase:
el resumen dice que las dos hipótesis «are proved here», y la Prop. 4.3 enuncia `K₀` donde la v2 pedía `1+o(1)`. Hay dos
arreglos: la salvedad (§3) o reforzar la Prop. 4.3, porque **la misma prueba da `1+o(1)` en todo `2 ≤ κ ≤ c₀y`** (§4).
Quedan sin decidir la compilación y lo que se afirma del borrador de Charroin.

## 1. Qué leí y qué doy por bueno

- **Leído entero:** `v3_propuesta.tex` (l. 1–849), H, I, K, N, `GATE_N.md`, `GATE_v3.md`, y de la v2 publicada el resumen,
  la introducción, la sección 4 y el final de la 6.
- **No es lectura ciega.** Vi los «pasa» de esos gates y partes de los informes 09 y 12 y de `GATE2_4_3.md` y `GATE2_N.md`
  antes de terminar. El pendiente del resumen ya estaba señalado.
- **Dado por bueno, sin abrir la fuente:** Barvinok–Hartigan (BH) 1.4 e Isaev–McKay (IM) 4.4, 4.5 y 4.9. Usé los enunciados
  transcritos en el informe 12, que los cotejó con los preprints.
- McKay–Wormald sólo aparece en una observación; ninguna prueba depende de esa cita.

## 2. Punto por punto

Las líneas son las de `v3_propuesta.tex`.

### 2.1 Enunciados contra las notas

| Enunciado de la v3 | Contra | Veredicto |
|---|---|---|
| Teorema 1.4 (l. 85) | N2 | pasa: mismos cuantificadores y dependencias |
| Prop. 4.1 (l. 136) | H, con la ventana de N | pasa: H está escrita para `w = n^{−1/4}`; la cuenta con `w = ωy^{−1/2}` está en N §2 y en el apéndice |
| Prop. 4.3 (l. 166) | N1 | pasa: es N1 |
| Prop. 4.5 (l. 250) | H + elección de `c` | pasa. No está en N como enunciado; la prueba es autónoma |
| Prop. A.1 (l. 419) | K1 | pasa |
| Lema A.2 (l. 566) | K2 y determinante de K §3 | pasa |
| Lema A.3 (l. 617) | K3 | pasa |
| Lema A.4 (l. 663) | I, pasos 2 y 3 | pasa |
| **Resumen (l. 69–71)** | v2, Hip. 4.3 | **falla como está escrito** (§3) |
| Introducción (l. 78–81), «in the form in which they are needed» | Props. 4.1 y 4.3 | pasa |

### 2.2 Prueba del Teorema 1.4 (l. 229–357)

| Paso | Veredicto | Cuenta rehecha |
|---|---|---|
| Primer momento | pasa | `y² ≤ 1,2c²n`; `M/y ≥ ω√y/(2,4c²)`; los `√y` se cancelan; queda `ω/(2,4√(2π)c²) ≥ e^{32}/6,02 > e` |
| `μ̃` (l. 287) | pasa | `3y²/(wn) = 3y^{5/2}/(ωn)`, y `y²/n ≤ (4/3)c²` para `n` grande |
| «`M` is of order `y^{3/2}`» (l. 285) | redacción | «Buena» sólo dice `M ≥ wn/2`; `M` puede ser mayor. Se usa sólo la cota inferior. Poner «is at least of order» |
| `κ ≤ 1` | pasa | aristas disjuntas, `ρ = 1` |
| `2 ≤ κ ≤ Aμ̃` | pasa | `κ²/y ≤ A²(4c²/ω)² ≤ A²` por `c² ≤ ω/4` |
| `Aμ̃ < κ ≤ c₀y` | pasa | `κ²/y ≤ c₀κ` y `A = e^{2+C₀c₀}` dan `K₀e^{−κ}`; la suma es `≤ K₀/(e−1)` |
| `c₀y < κ ≤ y` | pasa | `log ρ̄ ≤ (κ/2)log y + ½log y + y(log C₁ + ½log(1/c₀) + ½log 2π)`. El `½log y` entra en el `y/10` de `C₂`. Con `log h`, los `(κ/2)log y` se cancelan y queda `≤ −y` |
| `K'` | pasa | `1 + K₀e^{C₀A²} + K₀ + 1`; sólo de `p₀` |
| Ventanas disjuntas | pasa | dado `x`, conjuntos de aristas disjuntos; `m` de orden `n^{1/4}`; fallo de los tipos `e^{−Ω(n^{3/4})}` por cota de la unión |
| Orden `c₀ → C₂ → c` | pasa | sin círculo |

### 2.3 Apéndice

| Paso | Veredicto | Cuenta rehecha |
|---|---|---|
| A.1, desvío de `q` | pasa | `2Lw + 2/(y−1)`; para `y ≥ 1+4/p₀`, `q ∈ [p₀/2, 1−p₀/2]` |
| A.1, caso homogéneo | pasa, con cita a ajustar | `det = (q(1−q))^y(y−2)^{y−1}(2y−2) ≤ 2(y/4)^y`; sale (l. 388) exacto. `γ₁` no está en el enunciado del Teor. 1.4 de BH sino en el texto que le sigue y en su Teor. 7.1(2), según el informe 12 |
| A.1, Jensen | pasa | `Σ(q−p_e)²/v₀ ≤ (4L²w²y²+8)/v₀ ≤ y/2 + 8/v₀`, y `log 2 > ½` |
| Prop. A.1, paso 1 | pasa | piso `(y−2κ)`; `r = 2/(7v_*)`, `γ = 3v_* ≤ ¾`; `½·(15/16) ≥ 3/8` |
| Paso 2, dos picos | pasa | `Σd` par; `Γ₀ → −Γ₀` |
| Paso 3 (i)–(ii) | pasa | `2Φ ≥ a²−2a−Γ₀²`; `1/32 + (192/31)/110 = 0,0876 < 1/8` |
| Paso 3 (iii) | pasa | `(1−cos s)/s²` decrece en `(0, 3π/2]` y vale `0,04503 > 1/25` al final; `1 − 5/16 = 11/16 ≥ ½` |
| Paso 3 (iv) | pasa | Fischer, Hadamard, y `Tr Q_R^{−1} ≤ 2/v_*` |
| Paso 3 (v) | pasa | `yρ_s² = c₁log²y`; pérdida `≈ c₁log²y/6 ≤ c₁log²y/5` contra ganancia `c₁log²y` |
| Paso 4, hipótesis de IM 4.4 | pasa | `φ₁ = C log³y·y^{−1/6}`, `φ₂ = C log^{8/3}y·y^{−1/3}`; (d) con `\|f\| ≤ Cy²(\|θ\|³+\|θ\|⁴)` |
| Paso 4, exponente | pasa | `Var Ψ₃ = O(1)`, `Var Q₄ = O(1/y)`, covarianza cruzada nula por paridad |
| Lema A.2 | pasa | concavidad en el sentido correcto; las filas de `Q−Q'` dan `O(κ)`; las cinco diferencias de Wick son `≤ Cκ/y` |
| Lema A.3 | pasa | `\|Δp̃\| ≤ ½C₃c₃ ≤ δ/2`: no sale de `[δ,1−δ]`; con soporte en `I`, `κ/y` adentro y `κ²/y²` afuera |
| Lema A.4 | pasa | identidad exacta; `1 + (p¹−p)(p²−p)/(p(1−p))` por arista |
| Grados fijos (l. 686) | pasa | `\|g_u\| ≤ κ−1` para todo `H`; `Λ(ζ) ≤ Λ(0) = 0`; `κ/y ≤ κ²/(2y)` porque `κ ≥ 2` |
| Grados centrales | pasa | `ξ²Δ² ≤ (κ²/y)(log²y/y)` |
| Grados intermedios | pasa | `−2Δ̃²+Δ̃²`; `\|Ση⁰\| ≤ C(1+yR²) ≤ C`; `C₄ξ²Δ² ≤ ¼Δ̃²+¼` deja `−¾Δ̃²` |
| Grados extremos | pasa | Hoeffding `2e^{−δ₁²y²}` contra `(2πy)^{−(y−1)}` |
| `c₀` después de `C₄` | pasa | (l. 690) se prueba para todo `κ ≤ min(1/32, c₃)y` |

### 2.4 Etiquetas, atribución y texto

| Punto | Veredicto |
|---|---|
| Frase sobre «checked by hand» (l. 796–800) | pasa: nombra todo lo nuevo |
| «Not claimed as new», «does not give a lower bound for `f(n)`», `c` sin calcular | pasa |
| Observación 4.2: H cubre la Hip. 4.1 de la v2 con `c = (2π)^{−1/2}`, `C ≥ 0` | pasa: `n^{−1/4} ≤ ωy^{−1/2}` para `n` grande, y la ventana angosta cabe en una de ancho `ωy^{−1/2}` |
| Observación 4.4: `1/P(A_S) ≥ e^{by log y}` | pasa: mitades más anticoncentración dan `(y/4)log y − O(y)` |
| Observación 4.4: «with `1+o(1)` in place of `K₀`» | pasa: ya reconoce la diferencia que el resumen omite |
| Lo que se dice del borrador de Charroin | **no se pudo decidir** contra la fuente, que no está en el repo. Es compatible con `review/2026-12-14/charroin/INFORME.md`, que sí la leyó: pesos inversos, IM 4.4, mínimo conjunto de las dos copias, `κ ≤ y/4`, cota de dos pasos en el solapamiento alto y ventanas disjuntas |
| «We read that draft before…» | **no se pudo decidir**: es un hecho histórico |
| Compilación | **no se pudo decidir**: acá no hay LaTeX. Por script: sin referencias ni citas rotas, entornos y llaves cerrados |

## 3. Salvedad para el resumen: texto exacto

**Reemplazar** (l. 69–71)

```latex
The two inputs that
version~2 left as hypotheses, a local limit lower bound for inhomogeneous degree sequences
and a correlation estimate for overlapping sets, are proved here.
```

**por**

```latex
Version~2 left two inputs as hypotheses. We prove the first, a local limit lower bound for
inhomogeneous degree sequences, at the scales where it was assumed. We prove the second, a
correlation estimate for overlapping sets, in a modified form that suffices here: with a
constant factor in place of $1+o(1)$, and for overlaps up to a small multiple of the order
of the sets.
```

Con esta opción conviene ajustar también:
- **Introducción (l. 78–81).** Es correcta. Para que no se lea como el enunciado literal, agregar al final:
  `For the second, this means a constant factor in place of $1+o(1)$; see Remark~\ref{rem:cor}.`
- **Lista final, punto 4 (l. 825–826).** «la v3 las prueba» lleva la misma salvedad.

## 4. Alternativa: la prueba escrita ya da `1+o(1)`

**PROBADO condicional** a BH 1.4 e IM 4.4, 4.5 y 4.9; una sesión, **sin gate**. Los gates anteriores de N que leí no lo señalan. Con los `c₀` y `C₀` de la Prop. 4.3 (agrandando
`C₀` si hace falta) existe `C = C(p₀)` tal que, para todo `y ≥ y₀`, toda `x`, toda ventana de ancho `ωy^{−1/2}` y todos
`S, S'` en ella con `|S| = |S'| = y` y `2 ≤ κ ≤ c₀y`:

    P(A_S ∩ A_{S'} | x) ≤ (1+ε_y) e^{C₀κ²/y} P(A_S | x) P(A_{S'} | x),   ε_y = C(log y)⁹/√y.

*Prueba.* Las constantes 2, 4 y `K₀` de la v3 sólo absorben errores que tienden a 0:
1. En (l. 690), el 2 acota `(1+K)/(1+K')`, con `|K|, |K'| ≤ C(log y)⁹/√y`: es `1+O(ε_y)`. El cociente de las correcciones
   no aporta constante, porque `|Ξ−Ξ'| ≤ Cκ/y ≤ Cκ²/(2y)`. Entonces el 4 de (l. 706) es `1+O(ε_y)`.
2. `κ²R₁R₂` se acota por `Cκ²/y` más los términos `C₄ξ²Δ_j²`, sin constante suelta.
3. Centrales más intermedios: `Σ_t u_j(t) ≤ (e^{C₄κ²/y} + e^{−½log²y}) P(A_{S_j})`, que es `≤ (1+e^{−½log²y})e^{C₄κ²/y}P(A_{S_j})`.
4. Extremos: suman a lo sumo `2y²e^{−δ₁²y²}(2πy)^{y−1}` veces `P(A_S)P(A_{S'})`, que es menor que `ε_y`. ∎

**Consecuencia.** Es la Hipótesis 4.3 de la v2, y en un rango más largo: a sus escalas `S, S'` caben en una ventana de ancho
`ωy^{−1/2}`, y `y/√(log n) ≤ c₀y` para `n` grande. K §4 ya probaba el `1+o(1)` hasta `κ ≤ y/√(log n)`. Lo nuevo es que
no se pierde con `κ = Θ(y)`: la tabla de N §2 lo daba por perdido, pero acota `Ξ` por `e^{2C}` donde alcanza `e^{Cκ²/(2y)}`.

**No cambia el teorema.** El segundo momento sigue acotado sólo por una constante, porque con `κ` de orden `μ̃`, o sea `√y`,
el factor `e^{C₀κ²/y}` no tiende a 1. Las ventanas disjuntas siguen haciendo falta.

**Si se adopta,** el resumen puede quedar como está. Habría que cambiar `K₀` por `1+ε_y` en la Prop. 4.3 y en las tres cuentas
de arriba, y reescribir en la Observación 4.4 el párrafo «A constant is enough…». Mi recomendación: aplicar ya la salvedad
de §3 y pasar a esta versión sólo después de un gate.

## 5. Observaciones menores, ninguna bloquea

1. **Choques de notación al integrar**, que la lista final de la v3 no menciona:
   - `c₀`: en la v2 es la posición de la ventana, `B = {x_i ∈ [c₀, c₀+w]}`; en la v3, la constante de la Prop. 4.3.
   - `C₀`: en la v2 es la constante absoluta del Lema 4.7, que la v3 conserva; en la v3, el exponente de la Prop. 4.3.
   - `m`: la v2 dice que se usa «only in this sense», `m = kd/2`; la v3 lo usa para `⌊1/w⌋` y para `|M|`.
   - `M`: `|B|` en la sección 4 y un conjunto de vértices en el apéndice.
2. **`y₀` no necesita depender de `L`.** En las dos pruebas `L` entra por `Lω ≤ √(v₀/8)`, y también `Lw ≤ √(v₀/(8y))`. Alcanza
   con `y₀(p₀)`. Lo escrito, `y₀(p₀, L)`, es cierto y más débil. El `n` grande del teorema sí depende de `L`, por `ω`.
3. **Observación 4.6.** «The last claim about Proposition 4.5» es ambiguo: la v2 dice ahí «controls none of them», y la nueva
   Prop. 4.5 sí controla los términos de orden `y` por abajo. Conviene citar la frase exacta que se borra.
4. **Cita de BH** (l. 386–387): poner «Theorem 1.4 and the bound following it».
5. `K₀ = 17` sirve en la Prop. 4.3: `4(e^{a}+e^{−½log²y})²` es a lo sumo `16e^{2a}`, más 1 por los extremos.

## 6. Control numérico

No prueba órdenes ni asintótica. Resultados:
- constantes de la cola: `0,0876 < 1/8`, `0,04503 > 1/25`, `0,6875 ≥ ½`;
- último rango del segundo momento, con 3000 ternas `(c₀, ω, C₁)` **inventadas** y `y` entre `10²` y `10⁶`: 0 fallas;
- `P_{1/2}(t-regular)·(2πy)^{(y−1)/2}`, exacto: `5,9; 18,6; 64,9; 152,4; 233,4` en `(y,t) = (4,1), (6,2), (8,3), (9,4), (10,4)`.
  Es mayor que 1, como pide la Prop. 4.1.

Desvío de las reglas: el script se escribió en `/tmp`, fuera de la carpeta del frente; ya lo borré.

<details><summary>Script</summary>

```python
import math,re,random
from math import pi,log
from collections import Counter
t=open('review/2026-12-23/v3_propuesta.tex').read().split(r'\end{document}')[0]
t=re.sub(r'(?<!\\)%.*','',t)
L=set(re.findall(r'\\label\{([^}]*)\}',t)); R=set(re.findall(r'\\(?:eq)?ref\{([^}]*)\}',t))
print('refs sin label',R-L)
C=set(sum([c.replace(' ','').split(',') for c in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]*)\}',t)],[]))
B=set(re.findall(r'\\bibitem\{([^}]*)',t)); print('citas',C-B,B-C)
st=[]
for a,b in re.findall(r'\\(begin|end)\{(\w+\*?)\}',t):
    if a=='begin': st.append(b)
    else: assert st.pop()==b
print('abiertos',st,'llaves',len(re.findall(r'(?<!\\)\{',t))-len(re.findall(r'(?<!\\)\}',t)))
print('cola',192/31/110+1/32,(1-math.cos(1.5*pi))/(1.5*pi)**2,1-2/32-2/8)
bad=0
for _ in range(3000):
    c0=random.uniform(.005,1/32);om=random.uniform(.01,.5);C1=random.uniform(1,20);y=int(10**random.uniform(2,6))
    C2=log(C1)+.5*log(1/c0)+.5*log(2*pi)+.1
    lc2=min(log(c0*om/(4*math.e))-(C2+1)/c0,log(om/4)); lmu=log(4/om)+lc2+.5*log(y)
    for k in (int(c0*y)+1,int(.1*y),y//2,y-1,y):
        if k<=c0*y: continue
        lr=log(y)+(y-k)*(log(C1)-.5*log(k))+(y-1)/2*log(2*pi*y); lh=k*(1+lmu-log(k))
        if lr+lh>-y: bad+=1
print('fallas',bad)
def cnt(y,t):
    c=Counter({(0,)*y:1})
    for u in range(y):
        for v in range(u+1,y):
            n=Counter()
            for d,m in c.items():
                n[d]+=m
                if d[u]<t and d[v]<t:
                    e=list(d);e[u]+=1;e[v]+=1;n[tuple(e)]+=m
            c=n
        c=Counter({d:m for d,m in c.items() if d[u]==t})
    return c[(t,)*y]
for y,tt in((4,1),(6,2),(8,3),(9,4),(10,4)):
    print(y,tt,cnt(y,tt)/2**(y*(y-1)//2)*(2*pi*y)**((y-1)/2))
```
</details>

## 7. Cierre

- **Qué queda probado** (condicional a BH 1.4 e IM 4.4, 4.5 y 4.9; un agente): Teorema 1.4, Props. 4.1, 4.3, 4.5 y A.1, y
  Lemas A.2 a A.4 de la v3, con los cuantificadores escritos ahí. Además, sin gate, el refuerzo de §4.
- **Qué no:** la compilación, la descripción del borrador de Charroin y la fecha de su lectura. No reproduje BH ni IM.
- **Primer paso que falla o falta:** en las pruebas, ninguno. En el texto, el resumen (l. 69–71).
- **Siguiente paso concreto:** aplicar el texto de §3, resolver los choques de notación de §5.1 y pedir un gate de §4.

ESTADO: PARCIAL. Todos los pasos de las pruebas pasan con las citas supuestas; falla la frase del resumen (l. 69–71) y quedan sin decidir la compilación y lo dicho del borrador de Charroin.
