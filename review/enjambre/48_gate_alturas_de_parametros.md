# 48 · Gate de la tabla de alturas del informe 16

24/12/2026. Un agente (`claude-opus-5-6`), sin subagentes, en dos sesiones (la primera se cortó por límite de uso).
Fuente: `~/howe82` (existe; sólo lectura, nada recompilado). Rutas relativas a `Conjectures/Erdos/P82/`; `Flat03` y
`Sparse02` son los de `review/enjambre/_gate_lean/`. **No fue ciego:** leí el informe 16 antes de rehacer las cuentas.

## Respuesta corta

- **Pasan los trece parámetros.** Ninguna altura del 16 está mal, y **ninguna fila de las catorce tablas cambia por este motivo**.
- La base `X = C⁵log⁶C`, que el 16 daba por buena, también la rehíce desde el Lean: `D/σ ≍ C⁵ log⁶ C`.
- Hay **choques de nombre**: `H`, `D`, `d`, `σ`, `ρ`, `η` y `b` nombran cosas de altura distinta según el archivo (§3).
- Todo vale **con elecciones mínimas** donde el código usa elección clásica. Es la lectura de una prueba: ninguna
  altura es un enunciado de Lean.

Notación: altura `k` = `exp_k(O(X))`; altura 0 = polinomio en `C` (salvo logaritmos). `ξ' = ξ/8`. `H = 512`.

## 1. La base: `σ`, `H`, `D`

| Paso | Dónde | Cuenta | Tamaño |
|---|---|---|---|
| `K` | `weights`, Part001:1216–1224 | `K > max(1, 128aC)`, `a = −log(1−e^{−1/(128C)}) ≍ log C` | `C log C` |
| `σ` | `scales`, Part001:1293 | `σ = 1/(8K)` | `1/σ ≍ C log C` |
| `ρ` de riqueza | Part001:1302–1305 | `(1−e^{−β})/4`, `β = σ/(64(C+2))` | `1/ρ ≍ C² log C` |
| `A` de `SplitLemma` | `exclude` pasa `2C` (Part001:1381); `local_splits` pasa `4(2C+1)` y `σ/4` (Part014:1148) | | `≍ C` |
| `A` de `Post` | `exclude`, Part001:1383 | `4(C+1)`: no es la anterior, mismo orden | `≍ C` |
| `H` (Marton) | `ggmt`, Part026:1886; `exists_ggmt`, 1890 | `64·2³` | **512, absoluta** |
| `d₁`, `Q` | Part035:1753–1754; `ScaleOK`, Part034:693; `packetB`, `priority`, `radius`, Part033:435–441 | `radius ≤ (ρ/1000)·√(2d)` da `log d₁ ≍ log C`; `Q = 2·radius(d₁)+1` | `Q ≍ C log C` |
| `1/α_q` | `alpha`, Part033:250; `M`, `eps`, Part005:603–604; `entropyConstant = 64q³`, Part034:220 | `α = −log(1−eps)/log 2`, `1/eps = 10⁴(64q³+1)` | `≍ q³` |
| `d_q` | Part035:1733; Part034:102–124 (`d^{−α/2} ≤ σ/4`); `residue_scale`, Part033:513 | `log d_q ≳ (2/α_q)·max(log(4/σ), log(10·M_q·(B+1)·2⁸))` | `log d_q ≍ q³ log C` |
| escala binaria `D₀` | Part035:1846; `large_binary`, 1788 | `D₀ ≥ d_q` para todo `q ≤ Q`; lo demás es polinomial en `Q`, `1/ρ` | `log D₀ ≍ C³ log⁴ C` |
| `K_r` (la `D` de `SplitLemma`) | `packet_rank_bound`, Part033:551 | `U+V`, `U = P((A+4)log(2D₀+3)+12)+3`, `V = P(A+4)·2/α₂`, con `P`, `α₂` absolutos | `C⁴ log⁴ C` |
| **`D`** (la de `Post`) | `const_split`, `Flat03`:349 y ss. | `D = K_r·(1+log(2048/σ))` | **`C⁴ log⁵ C`: altura 0** |

De ahí `D/σ ≍ C⁵ log⁶ C = X`: pasa.

**`D` no depende de `M` ni de `B`, con elecciones mínimas** (el 16 lo dejó sin rehacer). El filtro que elige `D₀` es el de
`packet_parameters` (Part033:596, usado en Part034:69–75) junto con `large_binary`; en ninguno figuran `M` ni `τ`. En el
término compilado sí podría depender, porque el predicado al que se aplica `.exists` los menciona.

## 2. Los demás parámetros, con 02 y 03

| Parámetro | Dónde se elige | De qué depende | Cuenta rehecha | Altura | 16 |
|---|---|---|---|---|---|
| `1/ξ` | `capL`, `depth`, `xi`: `Flat03`:305–309 | `H, σ, D` | `128·4^j`, `j = ⌈100H log 8/l₀⌉`, `1/l₀ = 16384·log 2·D/σ`. `log(1/ξ) ≈ 1,68·10⁹·D/σ` | **1** | pasa |
| `1/l` | `capRate`, Part014:1501 | `ξ, σ, D` | el mínimo es `ξ/8` porque `ξ ≪ σ`: `1/l = 16(D+1)log 2/ξ` | 1 | pasa |
| `m` | Part014:1540 → Part013:397–402 → 252 → Part008:417–421 | `H, l, D, ξ'` | `m = 2^{j+1}`, `j > (100H/l)·log(800·D log 2/ξ')`: `log m ≍ (D/ξ)·log(D/ξ)` | **2** | pasa |
| `1/δ` | Part014:1541 → Part009:1905 → `choose_delta`, 1134 | `ξ', m` | `δ = ξ'/100/(m+1)`: `1/δ = 800(m+1)/ξ` | **2** | pasa |
| `u` | `choose_budget`, Part009:1193 | `A, ξ'` | `u ≥ (12A+2ξ')/ξ' = 96A/ξ + 2`; **no depende de `δ`** | **1** | pasa |
| `1/α` | `Sparse02`:5–13, en lugar de Part009:1142 | `A, δ` | `20000·log(1+4000A/δ)/δ` | 2 | pasa |
| `g` | Part014:1542, misma cadena que `m` con `δ` en lugar de `ξ'` | `H, l, D, δ` | `log g ≍ (D/ξ)·log(D/δ) ≍ (D/ξ)²·log(D/ξ)` | **2** | pasa |
| `T` (= `W`) | `choose_width`, Part009:1799 | `δ, α` | `T = 2δ/α = 40000·log(1+4000A/δ) ≍ (D/ξ)log(D/ξ)`; `e^T = (1+4000A/δ)^{40000}`, altura 2 | **1** | pasa |
| `1/η` (ancho) | Part009:1800–1802 | `A, δ, T, g` | `800A(e^T+g)/δ` | **2** | pasa |
| `1/σ_w` (la `η` de `Post.Parameters`) | Part009:1801; llega por 1838, 1891 y Part014:1543 | igual | `8A·(200(e^T+g)/δ)²` | 2 | pasa |
| `1/ρ` (inclinación) | Part014:1544 → `far_global_cost`, Part012:1068 y 1083 → `far_constants`, 912–925 | `A, D, ξ', σ_w` | `ρ = σ_f/M`, `M = 2A+2D log 2+ξ'`; el menor término es `ξ'β/(48M)`, con `β = ξ'σ_w²/(16·1024²M²)`: `1/ρ ≍ M⁴/(ξ'²σ_w²)` | **2** | pasa |
| `d` (profundidad de `prior_cost`) | Part013:415 → 273 → 252 | `H, l, D, δ` | `d > (100H/l)·log(32·D log 2/δ)`; `2^{d+1}` es como `g` | **1**; `2^{d+1}`: **2** | pasa |
| `b` (propuesta de 01) | no está en el Lean: ahí es 80 (Part003:619) | `A, η, ρ` | `24 + ⌈log(6A/min(η,ρ))⌉ ≍ log g` | **1** | pasa |
| `a` | Part017:550; `expandedBound`, Part004:1475; `Bank.scaled`, 1697 | nada | `scaled` y `universal` no reciben parámetros, aunque `bank_preparation` pone `∃ C` después de `ξ` | 0, absoluta y enorme (`> 2^{648}`) | pasa |

**Por qué el argumento sigue siendo `O(X)`.** `log log m = log(D/ξ)+log log(D/ξ)+O(1)` y
`log log g = 2·log(D/ξ)+log log(D/ξ)+O(1)`, con `log D = O(log C)` y `log(1/ξ) = O(X)`. El argumento de `g`, `e^T+g`,
`1/η`, `1/ρ` y `2^{d+1}` es a lo sumo el doble que el de `m`, más términos menores. Productos y potencias fijas no cambian la altura.

**La `b` de 01 no crea un círculo:** ni `choose_width` ni `far_global_cost` contienen el exponente 80, así que `η` y
`ρ` se eligen antes que `b`. No revisé el resto del recorte 01.

## 3. Choques de nombre

| Símbolo | En la tabla del 16 | Otro uso | Altura del otro |
|---|---|---|---|
| `H` | Marton, 512 | `H(L) = (4b+2s)·divisor·b⁵` (Part029:345, Part034:690) | 2, por `(log L)^{O(1)}`; `divisor = ∏(2d_q)!` = `exp₂(O(C³log⁴C))` (Part034:481) |
| `D` | rango, 0 | escala binaria (Part035:1846); `TypeChoice.D` = `divisor` | 1; 2 |
| `d` | profundidad, 1 | `1024M/η₀` (Part012:918); `log(1+4000A/δ)` (`Sparse02`) | 2; 1 |
| `σ` | riqueza, 0 | `σ_w` (Part009:1801), `σ_f` (Part012:922) | inversas de altura 2 |
| `ρ` | inclinación, 2 | riqueza (Part001:1305) | 0 |
| `η` | `y/(4A)` | la `η` de `Post.Parameters` es `σ_w` | 2 las dos |
| `b` | 01, 1 | `b(L) = lengthScale` (Part035:1849) | 1, por `(log L)^{O(1)}` |

## 4. Efecto en las catorce tablas

- **PROBADO (como lectura): ninguna fila cambia por un error de altura.** Revisé las alturas que declaran en sus
  encabezados 20 a 27 (o que toman del 16) y 29, 31, 32 y 33 para su rama: coinciden con §1–§3. No releí las filas una por una.
- **28, diez filas SIN DECIDIR** (5, 6, 10, 12, 14, 17, 20, 22 de Part028; 27 y 31 de Part029) y la condición de **30**
  («si las constantes tienen altura ≤ 2»): §1 y §3 dan `d_q`, `D₀` de altura 1 y `divisor` de altura 2. Los exponentes
  son absolutos: `B = 83` y `M = 1100` (Part001:1381), que pasan como `B+4` y `M+2` (Part015:69). Con la regla de 28,
  `máx(altura(K)+1, altura(c)+2)`, quedarían en `≤ exp₃`. **PARCIAL:** apliqué su regla, no releí esas filas; la
  cota de `t_q` la tomo de 33.
- **33, filas `3*`** (`exp₂(Θ(C¹¹ log¹² C))`): su etiqueta es correcta. El argumento supera a `X`, así que no son altura 2
  estricta; caben en `exp₃(O(X))`. No rehíce el 11 ni el 12.
- Los cuellos `6A/η`, `6A/ρ`, `8·2^{d+1}a/δ` y `400(u+1)/δ` tienen altura 2. En un filtro `log L ≥ ·` dan `n ≥ exp₄`, como dice 16.

## Qué queda probado
- La altura de los trece parámetros, como lectura de definiciones con elecciones mínimas: §1 y §2.
- `D/σ ≍ C⁵ log⁶ C`, y que `D` no depende de `M`, `B` ni `τ` con esas elecciones.

## Qué no
- No es un teorema: `K`, `j`, `u`, `d₁`, `d_q` y `D₀` salen de existenciales y el término compilado no los acota.
- La cota inferior de `≍` vale para los umbrales que escriben los lemas, no para el menor valor que cumple el enunciado.
- No es un gate de que `exp₄` sea el máximo: eso depende de leer todos los filtros, tarea de 20 a 33.
- 02 y 03 aplicados juntos: usé sus testigos leídos, no compilé nada.

## Primer paso que falla o falta
No falla ninguno. Falta reemplazar los `.exists` de Part035:1734, 1753 y 1847 por cotas explícitas para que una altura sea un enunciado.

## Siguiente paso concreto
Cerrar las diez filas de 28 y la condición de 30 con §3, y poner la tabla de choques de nombre al frente de la tabla unificada.

## Control numérico
Segundos, un núcleo; **no prueba órdenes**. Evalúa las fórmulas de §1 y §2 con elecciones mínimas. Columnas: `1/σ`, `Q`,
`log D₀`, `K_r`, `D` y `D/σ`, cada una dividida por su orden. Los cocientes bajan y se aplanan al crecer `C`, compatible con §1:

```
C=1e4  1.56e+03 397 9.13e+14 5.41e+21 1.61e+22 2.52e+25
C=1e10 1.24e+03 278 2.07e+14 1.23e+21 2.23e+21 2.77e+24
C=1e20 1.13e+03 236 1.06e+14 6.27e+20 8.93e+20 1.01e+24
C=1e40 1.08e+03 215 7.12e+13 4.21e+20 5.14e+20 5.54e+23
```

Con `x = D/σ`: `log(1/ξ)/x = 1,676·10⁹`, `log log m/x = 1,676·10⁹`, `log log g/x = 3,352·10⁹` (el doble, como en §2).

```python
from math import log
l2=log(2);H=512
def lam(q): # 1/alpha_q
    C=64*q**3; e=1/(100*100*(C+1)); return l2/e
def least(f,lo,hi):            # menor t=log d con f(t)>=0
    for _ in range(1500):
        m=(lo+hi)/2
        lo,hi=(lo,m) if f(m)>=0 else (m,hi)
    return hi
def base(C):
    from math import expm1
    a=-log(-expm1(-1/(128*C))); K=128*a*C; s=1/(8*K); be=s/(64*(C+2)); rho=-expm1(-be)/4
    A=4*(2*C+1); B=lambda t:(A+4)*(t+l2)+11
    # ScaleOK: radius <= (rho/1000) sqrt(2d)
    t1=least(lambda t:t/2+l2/2+log(rho/1000)-log(2*B(t)+8),1,2000)
    Q=2*(2*B(t1)+8)+1
    ia=lam(Q); Mq=100*(64*Q**3+1)
    tq=max(least(lambda t:t/(2*ia)-log(10*Mq)-log(B(t)+1)-log(256),1,1e200), 2*ia*log(4/s))
    P=10*100*(H+1)/l2; ia2=lam(2)
    Ks=P*(B(tq)+1)+3+P*(A+4)*2*ia2
    D=Ks*(1+log(2048/s))
    return A,1/s,Q,tq,Ks,D
prev=None
for e in (4,10,20,40):
    C=10.0**e; v=base(C); lC=log(C); X=v[5]*v[1]
    print(f"C=1e{e}",*(f"{y:.3g}" for y in (v[1]/(C*lC),v[2]/(C*lC),v[3]/(C**3*lC**4),v[4]/(C**4*lC**4),v[5]/(C**4*lC**5),X/(C**5*lC**6))))
# parametros en doble log, para x=D/sigma grande
for C in (1e4,1e20):
    A,i,Q,tq,Ks,D=base(C); x=D*i
    lxi=2*l2*(100*H*log(8)*4*4096*l2*x)          # log 1/xi
    ll=lxi+log(16*(D+1)*l2)                        # log 1/l
    llm=log(100*H*l2)+ll+log(log(800*D*l2)+log(8)+lxi)          # loglog m
    llg=log(100*H*l2)+ll+llm if llm>50 else None                # loglog g ~ log(100H/l)+log(log 1/delta)
    print(C,"log(1/xi)/x",lxi/x,"loglog m/x",llm/x,"loglog g/x",llg/x)
```

ESTADO: PROBADO — las trece alturas del informe 16 pasan, rehechas desde el Lean junto con `D/σ ≍ C⁵log⁶C`; es lectura con elecciones mínimas, de un agente y no ciega, y ninguna fila de las tablas 20 a 33 cambia por este motivo.
