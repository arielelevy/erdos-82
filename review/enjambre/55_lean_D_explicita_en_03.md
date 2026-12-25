# 55 · Lean: tamaño de `D`, `H`, `1/σ` y `1/ξ` en `C`

24/12/2026. Autor: un agente (`claude-opus-5-6`). **Sin gate de otro agente.** Lean 4.36.0 contra los módulos compilados
de `~/howe82`; `lean_suelto.sh` da `rc=0` en unos 12 s.

**Resultado.** `_gate55/DenC.lean` compila sólo con `propext`, `Classical.choice` y `Quot.sound`. Da `D`, `H`, `σ`, `ρ` y
`ξ` como funciones cerradas de `C`, prueba que `1/σ`, `1/ρ` y `D` son polinomiales en `C` y que `1/ξ ≤ exp(c·C^k)`, con
`c` y `k` absolutas, y llega al teorema final con esos parámetros. «`1/ξ` en `exp₁`» deja de ser una lectura.

**Qué `D` se acota.** No el `D` que devuelve `Flat03.pool_explicit`: ése es un testigo de `∃ D`, sale de
elecciones clásicas y su tipo no permite acotarlo. Se rehace la cadena con un `D` cerrado que cumple la misma conclusión.

## Qué queda probado

Todo es **PROBADO** en Lean, en `DenC.lean`. `C` es la constante de `F ≤ C log n`; la extracción se llama con `2C`,
como en `exclude` de Howe.

| Enunciado | Contenido | Cuantificadores |
|---|---|---|
| `ggmt512` | `GGMT 2 512`: **`H = 512`**, no depende de `C` | — |
| `sigC_inv_le` | **`1/σ ≤ 16 + 1024·C·log(1+128C)`**, con `σ = sigC C` | todo `C > 0` |
| `rhoC_inv_le` | `1/ρ ≤ 4 + 256(C+2)/σ`, con `ρ = rhoC C` | todo `C > 0` |
| `splitE` | el enunciado de `SplitLemma` con la constante cerrada `Kfin A ρ σ 2`, que no depende de `M` ni de `τ` | los de `SplitLemma` |
| `four_closed` | los cuatro bloques con **`D = Dflat (2C) ρ σ`** y `ξ = xi 512 σ D` | todo `C > 0` y `M > 0`; `n` grande según `C, M` |
| `pool_closed` | la `Conclusion` entera de `PoolLemma` con esos `D` y `ξ` | además todo `B > 0`; `n` grande según `C, M, B` |
| `sizes` | existen `c ≥ 0` y `k` absolutas con `1/σ`, `1/ρ`, **`D ≤ c·C^k`** y **`1/ξ ≤ exp(c·C^k)`** | `∃ c k`, para todo `C ≥ 1` |
| `target_closed` | `F(n)/log n → ∞` pasando por los parámetros cerrados; tiene el mismo tipo que `Bounty.target` (`rfl`) | — |

### Las fórmulas

Con `A = 4(2C+1)`, `s = σ/4`, `E(q) = 64q³` y `α(E) = −log(1 − 1/(10⁴(E+1)))/log 2`:

- `sigC C = 1/(8·⌈1 + 128·C·log(1+128C)⌉)` y `rhoC C = (1 − exp(−σ/(64(C+2))))/4`.
- `TL a b c α = (1 + 4a/(cα) + 2(a·log 3 + b)/c)^{2/α}`: desde ahí vale `a·log(2d+1) + b < c·d^α` (`packet_logE`).
- `scaleT` suma `2 + d₀` y tres `TL` (escala que cumple `ScaleOK`). `prefT` es `1 + TL` (la de `prefix_packet`).
- `QX = 2·radius(⌈scaleT⌉) + 1`. `dq q` es el techo de `scaleT + prefT(E(q)) + (1/s)^{2/α(E(q))}`.
- `DX = scaleT + resT + prefT(E(2)) + d₁ + Σ_{q ≤ QX} dq q`, con `resT` el umbral de `reserve_large`.
- `Kfin = KX(E(2), A, DX)`, la constante `U+V` de `packet_rank_bound`: lineal en `A` y en `log DX`.
- **`Dflat (2C) ρ σ = Kfin·(1 + log(2048/σ))`**, y `1/ξ` se acota con `xi_inv_le` de `Flat03` y `H = 512`.

### Dónde dejaba de ser explícita la dependencia

| Lugar | Elección | Reemplazo |
|---|---|---|
| `weights`, Part001:1216 | `exists_nat_gt` para `K` | `KC C`, un techo |
| `choose_prime_scale`, Part035:1733 | `.exists` de un `∀ᶠ d`, para cada `q` | `dq q` |
| `choose_fixed`, Part035:1753 | `.exists` para `d₁`, que fija `Q` | `⌈scaleT⌉`, `QX` |
| `choose_binary`, Part035:1846 | `.exists` para la escala binaria | `DX` |

Las dos fuentes de los `∀ᶠ` eran `packet_log` (Part033:445, por `isLittleO`) y `prefix_packet`.

## Control

- **Mutaciones**, una por copia; las tres dejan de compilar: `10·M C` → `5·M C` en `prefT`, `128` → `64` en `KC`, y quitar
  `prefT(E(q))` de `dq`. Muestra que esos términos se usan, no que sean óptimos.
- **Tamaño numérico** de las fórmulas (`tam.py`; suma en `q` reemplazada por su mayor término; no es prueba):

```
C=1e2 D=4.27e+35 1/sigma=9.68e+05 1/rho=2.53e+10 pend(D/sigma)=5.390 (D/s)/(C^5 log^6 C)=4.34e+27
C=1e10 D=2.16e+69 1/sigma=2.85e+14 1/rho=7.31e+26 pend(D/sigma)=5.176 (D/s)/(C^5 log^6 C)=4.14e+25
C=1e20 D=2.81e+110 1/sigma=5.21e+24 1/rho=1.33e+47 pend(D/sigma)=5.104 (D/s)/(C^5 log^6 C)=1.54e+25
C=1e30 D=1.51e+151 1/sigma=7.57e+34 1/rho=1.94e+67 pend(D/sigma)=5.074 (D/s)/(C^5 log^6 C)=1.05e+25
```

```python
# Tamaños de las fórmulas cerradas de DenC.lean (sólo control de orden, no prueba). Todo en logaritmos.
from math import log,exp,sqrt,log1p,expm1
def lY(a,b,ic,al): return log(1+4*a*ic/al+2*(a*log(3)+b)*ic)
def al(C): return -log1p(-1/(1e4*(C+1)))/log(2)
E=lambda q:64.*q**3
def D(C):
    K=1+128*C*log(1+128*C); s=1/(8*K); r=-expm1(-s/(64*(C+2)))/4; A=4*(2*C+1); s4=s/4
    b=r/10
    lS=max(4*lY(2*(A+4),31,200/b,.5),2*lY(2*(A+4),31,1e4/b/b,1),4*lY(A,2,64,.5))
    Q=2*(2*((A+4)*(log(2)+lS)+11)+8)+1
    M=100*(E(Q)+1); a=al(E(Q))
    lp=(4/a)*lY(10*M*(A+4),120*M,128*2**a,a/2)
    lD=max(lp,(2/a)*log(1/s4),lS)
    M2=100*(E(2)+1)
    Kx=10*M2/log(2)*((A+4)*(log(2)+lD)+12+(A+4)*2/al(E(2)))+3
    return Kx*(1+log(2048/s)),1/s,1/r
for e in (2,10,20,30):
    C=10.**e; d,si,ri=D(C); d2,s2,_=D(C*10)
    print(f"C=1e{e} D={d:.3g} 1/sigma={si:.3g} 1/rho={ri:.3g} pend(D/sigma)={log(d2*s2/(d*si))/log(10):.3f} (D/s)/(C^5 log^6 C)={d*si/C**5/log(C)**6:.3g}")
```

La pendiente de `log(D/σ)` baja hacia 5, compatible con la lectura `D/σ ≍ C⁵ log⁶ C` de `L_contraste.md`. La constante es enorme.

## Qué no

- **ABIERTO en Lean:** los exponentes. `sizes` da `c` y `k` absolutas sin valor; que se pueda tomar `C⁵ log⁶ C` sigue siendo
  lectura más el control numérico de arriba.
- **ABIERTO:** los umbrales en `n`. Todos los `∀ᶠ n` siguen sin cota, incluidos los de `splitE` y `get_ordinary`. Esto no da una
  tasa ni prueba la lectura `exp₄`: sólo quita la salvedad sobre `D`, `H`, `σ` y `ξ`.
- `get_ordinary` usa adentro otro `D` existencial (con `τ = (log log n)^{−b}`). No aparece en su conclusión, pero sí
  influye en su umbral. `splitE` ya cubre ese `τ` con la misma `Kfin`; no lo reemplacé ahí.
- `sizes` pide `C ≥ 1`; los otros enunciados, `C > 0`.

## Primer paso que falla o falta

En lo pedido, ninguno. Hacia una tasa, el primero es el umbral en `n` de `splitE`.

## Siguiente paso concreto

1. Gate de otro agente: leer `sizes`, `pool_closed` y las definiciones, y recompilar.
2. Para el exponente: repetir `DX_eb` con `log DX ≤ c·Q³·log(2+C)` y `Q ≤ c·C·log(2+C)` en lugar de las clases `PB`/`EB`.

## Fuente y archivos

- **Leído en la fuente:** `Flat03.lean`; `scales`, `reservoir` y `exclude` (Part001); `local_splits` (Part014); `packet_log` a
  `packet_parameters` (Part033); `eventual_*_test`, `eventual_*_bound` y `ScaleOK` (Part034); `choose_*`, `direct_strong` y
  `trials_of_single` (Part035); `single_lists` (Part036).
- **Dado por bueno:** los demás lemas de Howe que se invocan, ya compilados.
- `DenC.lean` es autónomo (importa `Part036`). Sus primeras 582 líneas son `Flat03.lean` sin cambios. Lo arma `gen.py` con
  `parteA.lean`, `parteB.lean`, `parteC.lean` y copias de lemas de Howe con reemplazos exactos. Salida: `DenC.log`.
- Recompilar: `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh review/enjambre/_gate55/DenC.lean`

ESTADO: PROBADO — `DenC.lean` compila con los tres axiomas habituales: `H = 512`, `σ` y `D` cerrados en `C`, `D ≤ c·C^k` y `1/ξ ≤ exp(c·C^k)` para todo `C ≥ 1`, con `c, k` absolutas sin valor numérico.
