# Encargo 67 · La constante `c` de la tasa candidata

24/12/2026. Un agente (`claude-opus-5-6`), sin subagentes. **Sin gate.** Fuente: `~/howe82` (sólo lectura, nada recompilado),
más `Flat03.lean` y `Sparse02.lean` de `review/enjambre/_gate_lean/`. Rutas relativas a `Conjectures/Erdos/P82/`.

## Respuesta corta

- **Valor candidato (PARCIAL): `c = 10⁻⁶`.** Con los recortes 02 y 03 y escalas mínimas, los cuellos leídos se cumplen si
  `log₄ n ≥ x(C)`, con `x(C)/(C⁵ log⁶ C) → K_∞ = 8,9344·10³²`. Eso admite todo `c < (5⁶/K_∞)^{1/5} = 1,7723·10⁻⁶` para
  `n ≥ n₀(c)`.
- **`H` es explícita: `H = 512`.** `Marton.ggmt` (Part026:1886) prueba `GGMT m (64·m³)` y `exists_ggmt` usa ese testigo.
- **No encontré ninguna constante numérica inexplicitable** entre las que entran en los cuellos. Lo que el término
  compilado no fija son las escalas sacadas de un `∀ᶠ` con `.exists`. Hay que reemplazarlas por el menor valor admisible.
- `n₀` para `c = 10⁻⁶`: los cuellos dan `n₀ = exp₄(2,4·10⁴¹)` (caso `C = 2`). Es candidato: supone que ningún otro
  umbral pide más.
- No es un teorema ni un corolario de `target`. Todo lo de abajo es lectura del código más aritmética.

`log` es natural. `C` es la constante de `F ≤ C log n`. `L = log |R|`, con `R` el conjunto rico y `|R| ≥ √n`.

## 1. De `C` a `D/σ`

La tabla de `L_contraste.md` daba los órdenes. Acá van las constantes, leídas de nuevo en el Lean.

| Paso | Definición leída | Dónde | Equivalente cuando `C → ∞` |
|---|---|---|---|
| `K` | menor entero `> max(1, 128aC)`, `a = −log(1−e^{−1/(128C)})` | `weights`, Part001:1215 | `128 C log C` |
| `σ` | `1/(8K)` | `scales`, Part001:1288 | `1/σ ~ 2¹⁰ C log C` |
| `ρ` | `(1−e^{−β})/4`, `β = σ/(64(C+2))` | ídem | `1/ρ ~ 2¹⁸ C² log C` |
| `A` | `4(2C+1)`; `exclude` pasa `2C` a `PoolLemma` | Part001 (`exclude`); `local_splits`, Part014:1143 | `8C` |
| `radius d` | `⌈2((A+4)log(2d+1)+11)+8⌉` | Part033:435, 441 | `16 C log d` |
| `d₁` | `radius ≤ (β'/100)·⌊√(2d)⌋`, `radius ≤ (β'/100)²·d`, `count`; `β' = ρ/10` | `ScaleOK`, Part034 | `log d₁ ~ 6 log C` |
| `Q` | `2·radius(d₁)+1` | `choose_fixed`, Part035:1753 | `192 C log C` |
| `M_q`, `α_q` | `M = 100(64q³+1)`; `α = −log(1−1/(100M))/log 2` | Part005:603–606; Part033:250; Part034:220 | `1/α_q ~ 640000·log 2·q³` |
| `d_q` | `d^{−α/2} ≤ σ/4` y `10M(B(d)+1)·128·2^α < d^{α/2}` | `eventual_fixed_test`, Part034; `residue_scale`, Part033:513 | `log d_q ~ (2/α_q)·7 log C` |
| `D₀` | `≥ d_q` para todo primo `q ≤ Q` (`hdom`) | `large_binary`, Part035:1795 | `log D₀ ~ 14·640000·log 2·192³·C³ log⁴C` |
| `K_r` | `U+V`, `U = P((A+4)log(2(D₀+1)+1)+12)+3`, `V = P(A+4)·2/α₂`, `P = 10·51300/log 2` | `packet_rank_bound`, Part033:551, `C_g = 512` | `8CP·log D₀` |
| `D` | `K_r·(1+log(2048/σ))` | `const_split`, `Flat03` | `K_r·log C` |
| `depth` | `⌈51200·log 8/capL⌉`, `1/capL = max(1, 16384·log 2·D/σ)` | `capL`, `depth`, `Flat03` | **`3,2224·10³²·C⁵ log⁶C`** |

- El 7 de `log d_q` es `3 + 1 + 3`: 3 de `M ≍ Q³`, 1 de `A` y 3 de `log d_q ≍ C³`. Gana a la otra condición, que pide 1.
- Las demás exigencias sobre `D₀` (`reserve_large`, Part029:429; `ScaleOK`) son polinomios en `Q` y `1/ρ`, así que piden
  `log D₀ = O(log C)`. No mandan.
- `depth` es el doble del `j₁ ~ 1,61·10³²` de `l_contraste_controles.py`: `Flat03` parte `σ/4096` entre cuatro bloques
  (`16384`) y el original usaba `4·2048`.

## 2. De `depth` a `log₄ n`

Sea `Λ = log(1/ξ) = log 128 + 2 log 2·depth` (`xi`, `Flat03`).

1. `l = capRate ξ σ D` (Part014:1501), así que `1/l = 16(D+1)·log 2/ξ`: el mínimo de `capRate` es `ξ/8`.
2. `prior_depth` (Part013) con `ξ/200` y `choose_depth` (Part008:417) dan `j_m ≤ 51200·l⁻¹·log(6400·D·log 2/ξ)+1`,
   y `m = 2^{j_m+1}`.
3. `1/δ = 800(m+1)/ξ` (`choose_delta`, Part009:1134).
4. Segunda vuelta, con `δ/25`: `j_g ≤ 51200·l⁻¹·log(800·D·log 2/δ)+1`, `g = 2^{j_g+1}` (Part014:1542).
5. Con 02, `e^T = (1+4000A/δ)^{40000}` (`choose_sparse_log`). Es despreciable frente a `g`, porque
   `log g ≥ l⁻¹·log(1/δ)` y `l⁻¹ ≥ e^Λ`.
6. `y = δ/(200(e^T+g))` y `σ_w = y²/(8A)` (`choose_width`, Part009). `σ_w` es el `η₀` que recibe `far_constants`.
7. `1/ρ_t ≤ 48·16·2²⁰·M⁴/(ξ'²·η₀²)` salvo que mande otro mínimo, que es más chico; `M = 2A+2D log 2+ξ'`, `ξ' = ξ/8`
   (Part012:912–925 y `far_global_cost`).
8. `envelope` llama a `tilt_window` (Part008:1032), que pide `log L ≥ max(6A/ρ_t, 1)`.

El paso 7 da `log(1/ρ_t) = 2 log(1/η₀)+… = 4 log g·(1+o(1))`. Los pasos 1 a 4 dan `log log g = 2Λ + O(log(DΛ))`. Entonces

> `log₄ |R| ≥ log log(6A/ρ_t) = 2Λ + O(log(DΛ)) = 4 log 2·depth·(1+o(1))`.

El error es insignificante: `depth ≥ 5·10³⁹` desde `C = 1`. Pasar de `|R| ≥ √n` a `n` cambia `L` en un factor 2 y tampoco se nota.

**Los otros dos cuellos piden menos.**

- `pattern_uniform` pide `log L ≥ 400(u+1)/δ` (Part008:945, 1343), o sea `log log(1/δ) ~ Λ`: la mitad.
- `prior_density` pide `log L ≥ 8·2^{d+1}·a/δ*` (Part013). En sus tres llamadas el logaritmo de eso es a lo sumo
  `log g + log a + O(log(1/δ))`, contra `4 log g` de `tilt_window`.
- **`a` es explícita.** `a = 6 + 216·C_b·(2⁶⁴⁸+1)` (Part004:1469–1475, Part017) y `C_b = 3068+4320·K_b` (`slots`, Part004:1605).
  `K_b = m+a'+2`, con `m > C_x` y `a' > 2(1+C_x²)` mínimos (`transfers_of_auxiliary`, Part004:1239), y
  `C_x = max(10¹⁰, opConstant)` (`exists_aux`, Part002:345). `opConstant = 32(momentConstant+1)+2`, y `momentConstant` es
  `e^{1/16}·Σ_{z∈ℤ} e^{−z²/32}` (Part002:36 y 50), unos 10,7, así que `C_x = 10¹⁰`. Haría falta que `a` pasara de
  `exp₂(10³⁹)` para que importara.

**La rama `SplitLemma` no compite.** El informe 33 lee ahí `L ≥ H_s^{2048}` como máximo, con `log H_s` dominado por el
logaritmo del factorial `divisor`, del orden de `D₀ log D₀`. Eso pide `log₄ n` del orden de `log log D₀`, que vale unos 44
en `C = 2`, contra `2,4·10⁴¹`. Tomo esa fila de 33; no la releí.

## 3. La constante

`K_∞ = 4 log 2·(51200·log 8)·(16384·log 2)·2¹⁰·(10·51300/log 2)·8·(14·640000·log 2·192³) = 8,9344·10³²`.

Si `log₄ n = x = K·C⁵log⁶C`, entonces `log C ~ (1/5) log x` y

> `C ~ (5⁶/K)^{1/5}·x^{1/5}/(log x)^{6/5}`, con `(5⁶/K_∞)^{1/5} = 1,7723·10⁻⁶`.

El factor `5^{6/5} ≈ 6,9` viene de `log C ~ (log₅ n)/5`; el informe 16 lo mencionaba sin calcularlo.
`exclude` da `F(n) > C log n` en cuanto `n` pasa el umbral, así que queda

> **Lectura candidata, no teorema:** `F(n) ≥ 10⁻⁶·log n·(log₄ n)^{1/5}/(log₅ n)^{6/5}` para `n ≥ n₀`.

- **PARCIAL:** todo `c < 1,7723·10⁻⁶` sirve con `n₀(c)`, bajo las hipótesis de lectura de «Qué no».
- **Control numérico, no prueba:** el `c` efectivo del script no baja de `1,7723·10⁻⁶` en los 40 valores de `C`
  probados, con `log C` de 0,05 a 3,2·10⁶. Decrece hacia el límite para `C` grande. Por eso propongo `n₀ = exp₄(2,4·10⁴¹)`.
- En ese `n₀` la cota con `c = 10⁻⁶` vale unos `0,8·log n`; a tamaños accesibles no dice nada.

## Script

Biblioteca estándar, unos segundos. Redondea hacia arriba (`log(2d+1) ≤ log d + log 3`, techos con `+1`).

```python
from decimal import Decimal as D, getcontext
getcontext().prec=60; getcontext().Emax=10**17; getcontext().Emin=-10**17
L2=D(2).ln(); H=D(512)
def u1(x): return x-x*x/2+x**3/6 if x<D("1e-15") else 1-(-x).exp()
def l1(x): return x+x*x/2+x**3/3 if x<D("1e-15") else -(1-x).ln()
def minlog(f):
    lo=hi=D(2)
    while f(hi)<0: lo,hi=hi,hi*hi
    for _ in range(170):
        m=(lo*hi).sqrt()
        if f(m)>=0: hi=m
        else: lo=m
    return hi
def cadena(lc):
    lc=D(lc); C=lc.exp()
    K=max(D(1),128*C*(-u1(1/(128*C)).ln()))+1       # exists_nat_gt: minimo <= max+1
    s=1/(8*K); rho=u1(s/(64*(C+2)))/4
    A=4*(2*C+1); b=rho/10; l3=D(3).ln()
    B=lambda x:(A+4)*(x+l3)+11                      # log(2d+1) <= log d + log 3
    rad=lambda x:2*B(x)+9                           # techo: +1
    # small: rad <= b/100*(sqrt(2d)-1);  errors: rad <= b^2/10^4*d;  count
    def ok(x):
        r=(x/2).exp(); p=r*D(2).sqrt()
        return min(b/100*(p-1)-rad(x), b*b/10000*r*r-rad(x), r/(32*D(2).sqrt())-A*(x+l3)-2)
    x1=minlog(ok)+1                                 # +1: redondeo de d a entero
    Q=2*rad(x1)+1
    M=100*(64*Q**3+1); al=l1(1/(100*M))/L2
    xD=max(minlog(lambda x: al/2*x-(1280*M*(B(x)+1)).ln()-al*L2-D("1e-9")), 2/al*(4/s).ln())+1
    M2=D(100*513); a2=l1(1/(100*M2))/L2; P=10*M2/L2
    Kr=P*((A+4)*(xD+3)+12)+3+P*(A+4)*2/a2           # log(2(D+1)+1) <= log D+3
    Dd=Kr*(1+(2048/s).ln())
    icap=max(D(1),16384*L2*Dd/s)
    dep=100*H*D(8).ln()*icap+1
    Lam=D(128).ln()+2*L2*dep                        # log 1/xi
    # x = log log(6A/rho_tilt) en escala logaritmica
    il=(16*L2*(Dd+1)).ln()+Lam                      # log 1/l
    j1l=(100*H).ln()+il+((8*L2*Dd*800).ln()+Lam).ln()  # log j
    # log 1/delta = log(800)+Lam+(j1+2)log2 ; se guarda su logaritmo
    ld=j1l+D("1e-9")+L2.ln()
    jg=(100*H).ln()+il+ld+D("1e-6")                 # log de j_g
    # log(6A/rho) <= 4 log M+2 log(1/eta0)+..., eta0=y^2/8A, log(1/y)=log200+log1/d+log(e^T+g)
    x=jg+L2.ln()+D(4).ln()+D("1e-3")
    return dict(Q=Q,xD=xD,D=Dd,is_=1/s,dep=dep,x=x,Lam=Lam)
print("logC      dep/(C^5 l^6)   log4n/(C^5 l^6)   log4n/dep  c_finita")
for lc in ["0.7","1","2","3","5","10","20","50",100,1000,10**4,10**5,10**6,10**7]:
    z=cadena(lc); l=D(lc); X=5*l+6*l.ln()
    r=(z['x'].ln()-X).exp()
    y=z['x']; c=(l-(y.ln()/5)+D(6)/5*y.ln().ln()).exp()
    print(f"{lc!s:>8} {(z['dep'].ln()-X).exp():.5e} {r:.5e} {z['x']/z['dep']:.6f} {c:.5e}")
K=4*L2*51200*D(8).ln()*16384*L2*1024*(10*51300/L2*8*2*640000*L2*7*192**3)
print("K_inf",f"{K:.6e}","c_inf",f"{(D(5)**6/K)**(D(1)/5):.6e}")
v=[]
for i in range(40):
    l=D(10)**(D(i)/5)*D("0.05"); y=cadena(l)['x']
    v.append(((l-y.ln()/5+D(6)/5*y.ln().ln()).exp(),l,y))
print("min c en log C de 0.05 a 3.2e6:",f"{min(v)[0]:.6e}","x creciente:",all(a[2]<b[2] for a,b in zip(v,v[1:])))
```

Salida:

```
logC      dep/(C^5 l^6)   log4n/(C^5 l^6)   log4n/dep  c_finita
     0.7 2.18394e+40 6.05518e+40 2.772589 2.53614e-6
       1 2.08854e+39 5.79066e+39 2.772589 2.68655e-6
       2 2.58254e+37 7.16032e+37 2.772589 2.98282e-6
       3 2.73041e+36 7.57032e+36 2.772589 3.05137e-6
       5 2.67917e+35 7.42824e+35 2.772589 2.95124e-6
      10 2.45756e+34 6.81380e+34 2.772589 2.65117e-6
      20 4.47279e+33 1.24012e+34 2.772589 2.35530e-6
      50 1.12849e+33 3.12883e+33 2.772589 2.06981e-6
     100 6.39205e+32 1.77225e+33 2.772589 1.93955e-6
    1000 3.49570e+32 9.69213e+32 2.772589 1.79298e-6
   10000 3.25191e+32 9.01622e+32 2.772589 1.77470e-6
  100000 3.22565e+32 8.94340e+32 2.772589 1.77262e-6
 1000000 3.22277e+32 8.93540e+32 2.772589 1.77238e-6
10000000 3.22245e+32 8.93453e+32 2.772589 1.77236e-6
K_inf 8.934423e+32 c_inf 1.772355e-6
min c en log C de 0.05 a 3.2e6: 1.772364e-6 x creciente: True
```

## Qué queda probado

- **PROBADO (lectura del código, un agente):** `H = 512` es un testigo explícito del Lean.
- **PROBADO (aritmética):** el valor de `K_∞` y el paso de `K` a `c`, **si** se aceptan las filas de las secciones 1 y 2.

## Qué no

- **PARCIAL:** la constante `c`. Depende de que los cuellos sean los del informe 16 y de que ningún otro `∀ᶠ` pida más. Los
  informes 20 a 33 leen todas las filas y ninguno encuentra una por encima de `exp₄`, pero dan alturas, no constantes. Para
  los umbrales de altura 3 no calculé el argumento uno por uno.
- **PARCIAL:** las escalas mínimas (Part035:1733, 1753, 1846). El término compilado usa elección clásica y no acota esos valores.
- **ABIERTO:** `n₀` riguroso, por lo mismo. El límite del script no reemplaza una cota para todo `C`.
- No hay un archivo que compile 02 y 03 juntos (informe 38, en curso), ni un enunciado Lean con la tasa.
- No busqué optimizar `c`. Viene casi toda del cubo `Q³`, con `192³ ≈ 7·10⁶`, y de `640000·14`.

## Primer paso que falla o falta

Ningún paso de la cuenta falla. Lo primero que falta es reemplazar en Part035:1733 el `.exists` por una cota explícita
`log d_q ≤ …`. Sin eso `D`, y por lo tanto `K`, no tiene valor en el término compilado.

## Siguiente paso concreto

1. Gate de la sección 1 con un script propio, en particular el 7 de `log d_q` y el `16384` de `capL`.
2. Escribir en Lean `residue_scale` y `packet_scale` con umbral explícito: son desigualdades `a·log d + b < c·d^α`.
3. Pasar los umbrales de altura 3 de los informes 20 a 33 a forma numérica y compararlos con `x(C)`.

ESTADO: PARCIAL — `c = 10⁻⁶` candidata (límite `1,7723·10⁻⁶`, `K_∞ = 8,9344·10³²`), con `H = 512` explícita; falta que las escalas elegidas con `.exists` y los umbrales de altura 3 tengan cota numérica.
