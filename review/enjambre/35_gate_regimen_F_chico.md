# Encargo 35 · Gate del informe 06 (qué sobrevive bajo `F(G) < n^c`)

24/12/2026 · frente 35 del enjambre en erdos4 (Claude Opus 5.6), una sola sesión, sin subagentes. **Es un gate de un agente.**
Objeto: `review/enjambre/06_potencia_estructura_bajo_F_chico.md` (Claude Fable 5.2). No abrí ningún `GATE*.md`.
Sí leí `review/enjambre/LEEME.md`, que dice que 06 está sin gate y resume los veredictos de otros informes.
Notación, la de 06: `H(c)` es `F(G) < n^c`; `c* = limsup ln f/ln u`, `c_* = liminf ln f/ln u`.

## 0. Veredicto

**Las cuentas de 06 cierran; fallan tres enunciados que las rodean.** Las que pedía rehacer el encargo (§1.2, §1.4, §1.5, §2.1)
pasan. Falla lo siguiente, en orden de aparición:

1. **Tabla del resumen, fila «E₁, (P), R, V».** Para R no es cierto que «la desigualdad siga valiendo» ni que su
   corolario sea «falso». R no acota `F`, y lo que pierde es la hipótesis. El §2.4 del propio 06 lo dice bien (CORTADO).
2. **§1.8, dos frases rotuladas PROBADO.** «La clase `{F < n^c}` tolera injertos de `n^c` vértices arbitrarios» es falsa
   al pie de la letra para `c* < c < 1`: se pierde un factor 2. «**Toda** lejanía a particiones modulares con módulos sin tope es
   falsa por encima de `n^{1+c}` ediciones» es falsa para `2/3 < c < 1`. Contraejemplos en §2.
3. **§1.9, la equivalencia con `Q_lin(γ, η)`.** P3 no la prueba con el mismo `γ`: en una dirección da sólo `γ′ < γ`.

Ninguna toca la conclusión principal de 06. Las tres se arreglan cambiando el enunciado (§5).

## 1. Una fila por afirmación

| § de 06 | Enunciado revisado | Veredicto |
|---|---|---|
| 1.1 | Para todo `U` con `\|U\| = m ≥ n^γ`: `F(G[U]) < m^{c/γ}` | **Pasa.** `n ≤ m^{1/γ}` |
| 1.2, cota | `d̄ > n^{1−c} − 1`, y lo mismo en el complemento y en todo `U` | **Pasa.** Cuenta en §3.1 |
| 1.2, ejemplo | En `G(n, n^{−a})`, `a < c`: `hom < n^c`, y densidad `≥ ε` sólo en `O_{ε,a}(1)` vértices | **Pasa**, si «densidad» es `e/(m²/2)`. Con `e/C(m,2)` la cota explícita falla por uno: triángulos con `a = 0,9` y `ε = 1`, donde daría `m ≤ 2,2…`. El `O(1)` no cambia |
| 1.3, conteo | Clases de gemelos `< n^c`; más de `n^{1−c}` filas distintas | **Pasa** |
| 1.3, límite | La diversidad de Bukh–Sudakov no tiene análogo con `hom < n^c` | **Pasa con un paso que faltaba.** La cita permite pasar a un inducido lineal y 06 sólo mira `Q^{[d]}` entero. Lo completo en §3.2 |
| 1.4 | `G[U]` sin `P₃` inducido: `\|U\| ≤ F·(1 + ln\|U\|)` | **Pasa.** §3.3 |
| 1.5 | Cocientes primos `≤ s` en `G[U]`: `\|U\| < n^{2cπ(s)}` | **Pasa.** Rehíce C1 y el Teorema 1 de F2. §3.4 |
| 1.6 | Para `c > c*` y `a < (c−e)/(1−e)`, el testigo de copias cumple `H(c)` | **Pasa.** §4.1 |
| 1.7 | Para `c < c_*`, `H(c)` es vacía; con `c ≤ 1/2`, un contraejemplo exige mejorar el techo | **Pasa** para `n` grande. La segunda parte depende del techo conocido: su constante, según el informe 13, es `√(2e)+o(1) > 1`, así que vale también en `c = 1/2`. Es una observación, no un teorema |
| 1.8, desigualdades | `F(G ⊔ B) ≤ F(G) + F(B)`; aislar `⌊n^c⌋` vértices deja `F < 2n^c` a costo `≤ n^{1+c}` | **Pasa** |
| 1.8, «tolera injertos» | La clase `{F < n^c}` es estable por injertos de `n^c` vértices | **Falla al pie de la letra** para `c* < c < 1`; vale con `2n^c`. §2.1 |
| 1.8, «toda lejanía» | Sin tope de tamaño, ninguna lejanía mayor que `n^{1+c}` | **Falla** para `2/3 < c < 1`, dado KSW. §2.2 |
| 1.8, contraria | `F(G)` no se acota por `F(G−S) + \|S\|` | **Pasa.** `C₅`: `5 > 2 + 1` |
| 1.9, host | Hay `Y` con `\|Y\| ≥ c(ε)n`, `(1+ε)`-casi regular y con el mismo exponente | **Pasa, dado AKS 1.2** |
| 1.9, equivalencia | `Q_lin(γ, η) ⟺ f(n) ≥ c·n^γ` | **Falla el cuantificador.** `f ≥ c·n^γ` con `c < 1` da `F(H) ≥ c\|H\|^γ`, no `\|H\|^γ`. P3 enuncia `γ′ < γ` |
| 1.9, densidad | El host puede tener densidad `1 − n^{−a}` | **Pasa con otro testigo.** El de 06, el complemento de `G(n, n^{−a})`, no se sabe que cumpla `H(c)`. Sirve el complemento de 1.6: grados en `[n − ⌈n/m⌉, n − 1]` |
| 2.1 | `F(R_B−v) < Φ` da `h > 2N²/Φ − N` | **Pasa.** Además no necesita simetría. §3.5 |
| 2.1, fórmula (1) | Mejora a Turán sólo si `c < 1/16384` | **Pasa.** `1/(8192c) > 2` |
| 2.2 | El corolario de E₁ es falso para `c > c*` | **Pasa**, con `δ < min(a, 1−a)` estricto: con igualdad, los redondeos sacan los módulos del rango |
| 2.2, final | Bajo `H(c)`, `τ·f(⌈q/2⌉) < n^c` | **Pasa** |
| 2.3 | El corolario de (P) es falso para `c > c*` | **Pasa.** Primos `≤ 2n^{1−a}` |
| 2.4 | R y V quedan CORTADOS | **Pasa.** Para V se puede decir más: su corolario es falso. §4.2 |
| 3.1 | `π(s) > 1/(2c)`; si `c → 0`, `ln s ≥ (1+o(1))·ln(1/c)/(4c)` | **Pasa.** De `y/ln y > X` sale `y ≥ (1+o(1))X ln X`, con `X = 1/(4c)` |
| 3.2 | Con `hom` sola es óptimo salvo la constante | **Pasa.** 06 lo escribe para `n = k^d`; para otro `n` se toma un inducido del `Q^{[d]}` siguiente, y el factor constante lo absorbe el margen de `c` |
| 3.3 | `F(Q)F(H) ≤ F(Q[H]) ≤ \|Q\|F(H)` | **Pasa** |
| 4.1 | `s(G[U]) ≤ s(G′)` | **Pasa.** Hay que leer `G′[U]` en el enunciado |
| 4.2 y corolario | `hom(G) ≥ (n²/(2h+n))^{1/(2π(s))}` | **Pasa.** Usa que `π` es creciente, y lo es: vale `log₂ s` hasta `s = 2^{19}` |
| 5.2, proposición | L1′ implica `f(n) ≥ exp(min(c₁, 1/8)·√(ln n · ln ln n))` | **Pasa**, condicional a L1′. §4.3 |
| 5.2, título | «`F(n) ≥ n^c` no se reduce a primos con lo que hay» | **Observación, no barrera probada.** §4.3 |
| 5.5, fila 1 | La riqueza con `ρ` constante no sale de `hom < n^c` | **Pasa** con la definición del informe C, que admite `\|R\|^{1/8}` vértices excepcionales. 06 omite esa salvedad |
| Tabla, fila 3 | Corolarios de E₁, (P), R y V falsos para todo `c > c*` | **Pasa** en E₁ y (P); en V con §4.2; **falla en R** |

## 2. Contraejemplos a §1.8

**2.1 Injertos · PROBADO.** Sea `c* < c < 1`, `c* < e < c`, y `X` extremal de orden `n₀`, con `F(X) ≤ n₀^e`. Sea
`G = X ⊔ I_a` con `a = ⌊n₀^c − n₀^e⌋ − 1` y `n = n₀ + a`. Entonces `F(G) ≤ n₀^e + a < n₀^c ≤ n^c`: `G` está en la clase.
Se injerta `I_b` con `b = ⌊n^c⌋`. El independiente `I_a ⊔ I_b` da `F(G ⊔ I_b) ≥ a + b = (2 − o(1))·n^c`, mientras que
el umbral nuevo es `(n+b)^c = (1 + o(1))·n^c`. El grafo sale de la clase. El **exponente** sí se conserva. Incondicional para
`1/2 < c < 1`, dado AKS 1.4. ∎

**2.2 Lejanía · PROBADO, dado KSW** (`F(G(n,½)) ≤ 2n^{2/3}` a.a.s.; cita del repo, `FILTRO_2.md` §4.2, sin releer la fuente).
Sea `2/3 < c < 1` y `c/2 < δ < 1/2`. La clase es la de los `G′` con una partición modular en al menos `n^δ` módulos de
orden `≥ n^δ`, sin tope. Sea `G = G(n, ½)`; a.a.s. cumple `H(c)`.
- Para un conjunto `M` de orden `μ ≥ n^δ` y un `v` de afuera, `v` tiene menos de `μ/4` vecinos o menos de `μ/4` no
  vecinos en `M` con probabilidad `≤ 2e^{−μ/8}` (Hoeffding). Que esto pase para `n/4` vértices `v` y algún `M` de orden `μ`
  tiene probabilidad `≤ n^μ · 2^n · (2e^{−μ/8})^{n/4} = exp(−μn/32 + μ ln n + O(n))`, que sumada en `μ` tiende a 0.
- Todo módulo que no sea el mayor tiene `μ ≤ n/2`, luego `≥ n/2` vértices afuera. Hacerlo módulo cuesta
  `≥ (n/2 − n/4)·μ/4 = nμ/16` ediciones en su frontera.
- Cada par está en a lo sumo dos fronteras. El total es `≥ (n/32)·(n^δ − 1)·n^δ ≥ n^{1+2δ}/64`, y `1 + 2δ > 1 + c`. ∎

Lo que sí prueba el argumento de 06: para `q` módulos de orden `≥ b` **con `qb ≤ n^c`** la distancia es `≤ n^{1+c}`.

## 3. Cuentas rehechas

**3.1 Densidad (§1.2).** Turán da `α ≥ n/(d̄+1)`; con `α < n^c` queda `d̄ + 1 > n^{1−c}`. La densidad `d̄/(n−1)` es
`≥ n^{−c}(1 − n^{c−1})`. En `U` se usa `α(G[U]) < n^c`. En el ejemplo, un independiente de orden `t = (3/p) ln n` pide
`ln n ≥ p(t−1)/2 ≈ 1,5 ln n`, imposible a.a.s.; `ω = O(1/a)`.

**3.2 Diversidad (§1.3), el paso que faltaba · PROBADO.** Supongamos que `Q^{[d]}`, con `k` fijo y `n = k^d`, tuviera un inducido
`L` con `|L| ≥ c₀n` donde cada vértice tiene a lo sumo `|L|^η` otros a distancia `< c₀|L|`, con `η < 1` y `c₀` fijos. Sea
`θ = k^{−i} < c₀²`. Algún módulo de orden `θn` tiene `≥ θ|L|` vértices de `L`, y dos cualesquiera difieren en
`≤ θn ≤ θ|L|/c₀ < c₀|L|` posiciones. Entonces `θ|L| − 1 ≤ |L|^η`, falso para `n` grande. ∎

**3.3 Sin `P₃` (§1.4).** De cada una de las `N(t)` cliques de orden `≥ t` se toman `t` vértices: es `(t−1)`-regular de orden
`t·N(t)`. Luego `|U| = Σ_{t ≤ |U|} N(t) ≤ F·Σ 1/t ≤ F(1 + ln|U|)`.

**3.4 Ancho modular (§1.5).** Con `x_i = α_iω_i/(αω)`:
- C1: `x_i + x_j ≤ 1` para todo par, y `M^p + (k−1)(1−M)^p` es convexa en `[½, 1]`, con extremos `k/2^p ≤ 1` y `1`.
- F2: seguí los Lemas A a D. El Lema A usa `b_i ≤ 1`; los casos D3 y D4 cierran con las constantes escritas para
  `k ≥ e^{13}`; debajo de eso alcanza `19 > log₂ k`. El control de §6 no encontró fallas entre `ln k = 13` y `10⁴`.
- `n ≤ (αω)^{π}` con `α, ω < n^c` da `n^{2cπ}`. En cografos `π = 1`.

**3.5 B₂ (§2.1).** `H` tiene grado medio `≤ ρN`, así que hay un independiente `I` con `|I| ≥ N/(ρN+1)`; ahí `Δ[I,I] = d·Id`. De
`2N/(ρN+1) < Φ` sale `ρ > 2/Φ − 1/N`. Tomando `ρ` como la densidad exacta, `h ≥ ρN² > 2N²/Φ − N`. Con `N ≥ (n−1)/2` y
`Φ = n^c` da `(½ − o(1))n^{2−c}`. Dos precisiones:
- `n` es el orden de `G`; `R_B − v` tiene `2n − 1` vértices. Aplicar `H(c)` a `R_B − v` cambia la constante por `2^c`, no el exponente.
- **La simetría sobra · PROBADO.** Si `B` no es simétrica, se unen `i, j` cuando `Δ_ij ≠ 0` o `Δ_ji ≠ 0`. El grado medio es
  `≤ 2ρN` y `Δ[I,I] = Δᵀ[I,I] = d·Id`, así que las dos copias siguen siendo regulares del mismo grado y
  `h > N²/Φ − N/2`. No contradice la refutación de B₀, que tiene `h = Θ(n²/log n)`.

## 4. Las tres preguntas de fondo

**4.1 ¿Existen los testigos de §1.6 y están en la clase? Sí.** Por definición de `limsup`, para `c* < e < c` vale
`f(u) ≤ u^e` desde algún `u₀`. Con `m = ⌈n^a⌉` y órdenes `≤ 2n^{1−a}`, `F(G) ≤ m(2n^{1−a})^e ≤ 4n^{a+(1−a)e}`, y el exponente es
menor que `c` exactamente si `a < (c−e)/(1−e)`. La densidad es `≤ n^{1−a}/(n−1) ≤ 2n^{−a}`, la partición es exacta y la raíz es un
nodo paralelo, así que todo cociente primo vive en una copia. Existen para todo `n` grande. Son explícitos en `c` sólo si `c > 1/2`
(`e = 1/2 + ε`, dado AKS 1.4); entre `c*` y `1/2` valen por la definición de `c*`, y puede que ese intervalo sea vacío.

**4.2 ¿Corolarios falsos o vacíos?** Hay que separar tres cosas.
- **Los originales**, con `F ≤ K ln n` y `K` fijo: vacíos para `n` grande, por la prueba formal ajena. No son falsos.
- **Trasladados a `H(c)`:** falsos si `c > c*` (sin condición si `c > 1/2`), vacíos si `c < c_*` y sin decidir entre ambos.
- **Por rama:**
  - E₁ y (P): falsos, con el testigo de 1.6.
  - V: también falso · PROBADO. En el testigo, dos vértices de una copia difieren en `≤ 4n^{1−a}` posiciones. Con
    `θ = exp(−2√ln n)`, `α = exp(−√ln n)` y `b = ⌈exp((ln n)^{2/3})⌉`, **todos** los centros tienen `|B(x)| ≥ b`; el
    corolario de `RAMA_V.md` decía «menos de `αn`». 06 sólo lo daba por CORTADO.
  - R: ni falso ni vacío por este testigo. Con `hom < n^c` y `3/4 < c < 1` su **conclusión** es falsa · PROBADO: en `G(u, ½)[I_t]` con
    `t = n^{c′}` y `3/4 < c′ < c`, en todo `Y` lineal una fracción `≥ (1−o(1))·n^{c′−1} ≫ |Y|^{−1/4}` de las `k`-tuplas
    tiene gemelos en las dos primeras posiciones, y esos no realizan `z₁ ≠ z₂`. Ese grafo cumple `hom ≤ 2n^{c′} log₂ n`; no afirmo que
    cumpla `F < n^c`. Bajo `H(c)`, la conclusión de R queda **ABIERTA**.

**4.3 ¿§5.2 es una barrera? No: es una cota condicional más una observación.**
- La cota condicional cierra: si `S ≥ S₀`, `S^{c₁} ≥ exp(c₁√(ln n ln ln n))`; si no, `ln ln S₀ ≥ ½ ln ln n` da
  `π(S) ≤ 4√(ln n/ln ln n)`.
- Lo que se puede probar es un límite **del método** · PROBADO: usando sólo `F ≥ S^{c₁}` y `F ≥ hom` no se pasa de
  `exp(O(√(ln n · ln ln n)))`. Con `Q` de Ramsey de orden `S₀` y `d = ln n/ln S₀`, `Q^{[d]}` tiene primos `≤ S₀` y
  `hom ≤ (2 log₂ S₀)^d = exp(O(√(ln n · ln ln n)))`. Pero ese grafo no es un contraejemplo a la reducción: tiene hijos isomorfos y,
  bajo L1′, `F ≥ n^{c₁}`.
- Una barrera de verdad, «L1′ no implica `f(n) ≥ n^{c′}` para ningún `c′ > 0`», exigiría probar L1′ y que `f` no tiene
  cota polinomial. 06 no lo afirma, pero la tabla lo rotula «PROBADO condicional» junto a un «No»: la etiqueta es sólo de la cota.

## 5. Correcciones que pido a 06

1. Tabla, fila 3: sacar R de «las desigualdades siguen valiendo» y de «falsos»; decir «R: pierde la hipótesis». Aclarar que los
   corolarios originales son vacíos y que lo falso es su traslado a `H(c)`.
2. §1.8: «tolera injertos … **al costo de un factor 2 en `F`**», y «toda lejanía a `q` módulos de orden `≥ b` **con `qb ≤ n^c`**».
3. §1.9, §5.1 y §5.4: «equivalente **salvo `γ′ < γ`**» (P3 del informe P).
4. §1.9: cambiar el testigo de densidad por el complemento de 1.6. §2.2: `δ < min(a, 1−a)`.
5. Tabla, fila 5: separar la observación («no con lo que hay») de la cota condicional.

## 6. Control chico

El script de §7 de 06 reproduce su salida (209 pares, 18 estrictos). El propio, en menos de un segundo y un núcleo: criterio de F2 en doce
valores de `ln k`; §1.4 en 20.000 uniones de cliques; la cota de C1 en 4.088 grafos (todos los etiquetados de órdenes 4 y 5, y 3.000
al azar de orden 6); y `F(C₅) = 5`, `F(C₅ − v) = 2`. **Cero fallas. No prueba nada asintótico.** `c06f.py` es la función `F` de 06.

```python
import math, itertools, random
from c06f import F
# (a) criterio 1-D de F2: J_k(d)+(1-d)^p<=1, en logaritmos, N_k(t)=min(k,4^(1/t))
def crit(lk,p,M=4000):
    worst=-9; J=0; prev=0.0
    # malla geometrica en (0,1/2]; en cada celda cota superior: p*t2^(p-1)*N(t1)*dt
    t0=math.log(4)/lk
    J=math.exp(lk+p*math.log(min(t0,.5)))if t0<.5 else 0
    # tramo d<=t0: k d^p + (1-d)^p <=1, malla
    for i in range(1,M+1):
        d=min(t0,.5)*i/M; worst=max(worst,math.exp(lk+p*math.log(d))+(1-d)**p-1)
    t=t0
    while t<.5:
        u=min(.5,t*1.0005)
        J+=math.exp(math.log(p)+(p-1)*math.log(u)+min(lk,math.log(4)/t))*(u-t)
        worst=max(worst,J+(1-u)**p-1); t=u
    return worst
for lk in (13,14,16,20,25,33,40,60,100,300,1000,10000):
    p=max(2*lk/math.log(lk),19); q=2*lk/math.log(lk)
    print("F2 lnk",lk,"p=max:",crit(lk,p)<=0,"p=2lnk/lnlnk:",crit(lk,q)<=0)
# (b) 1.4: uniones de cliques, |U|<=F(1+ln|U|)
random.seed(1)
for _ in range(20000):
    a=sorted((random.randint(1,60) for _ in range(random.randint(1,40))),reverse=True)
    f=max(t*sum(x>=t for x in a) for t in a); assert sum(a)<=f*(1+math.log(sum(a)))+1e-9
print("1.4 ok")
# (c) 1.5: n<=(alpha omega)^max(1,log2 s) y lema 4.1, exhaustivo n<=5
def hom(adj,mask_all):
    n=len(adj);al=om=1
    for m in range(1,1<<n):
        vs=[i for i in range(n) if m>>i&1]
        ds=[(adj[i]&m).bit_count() for i in vs]
        if max(ds)==0: al=max(al,len(vs))
        if min(ds)==len(vs)-1: om=max(om,len(vs))
    return al,om
def induced(adj,vs):
    return [sum(((adj[v]>>w)&1)<<j for j,w in enumerate(vs)) for v in vs]
def prime(adj):
    n=len(adj)
    if n<4: return False
    for m in range(1,(1<<n)-1):
        if m.bit_count()<2: continue
        if all((adj[v]&m) in (0,m) for v in range(n) if not m>>v&1): return False
    return True
def s(adj): # mayor inducido primo = mayor cociente primo
    n=len(adj);b=2
    for m in range(1<<n):
        if m.bit_count()>b and prime(induced(adj,[i for i in range(n) if m>>i&1])): b=m.bit_count()
    return b
cnt=0
for n in (4,5,6):
    P=list(itertools.combinations(range(n),2))
    for bits in (range(1<<len(P)) if n<6 else [random.getrandbits(15) for _ in range(3000)]):
        adj=[0]*n
        for i,(a,b) in enumerate(P):
            if bits>>i&1: adj[a]|=1<<b;adj[b]|=1<<a
        al,om=hom(adj,0); assert n<=(al*om)**max(1,math.log2(s(adj)))+1e-9; cnt+=1
print("1.5 ok",cnt)
# (d) 2.1 Turan: 2N/(rho N+1)<Phi <=> rho>2/Phi-1/N ; umbrales
for K,name in ((16384,'autora'),(10240,'gate')): print(name,"patrones>Turan sii c<1/",K)
# (e) 1.8: C5
C5=[(1<<((i+1)%5))|(1<<((i-1)%5)) for i in range(5)]
print("F(C5)",F(C5),"F(C5-v)",F(induced(C5,[0,1,2,3])))
```

## 7. Informe en la forma pedida

**Qué queda probado** (un agente). Todas las desigualdades de 06 en §1.1 a §1.8, §2.1, §3, §4 y §5.2, con sus dependencias. Nuevo de este
gate, sin revisar por otro: los contraejemplos de §2, el paso de diversidad (§3.2), B₂ por Turán sin simetría (§3.5), que el corolario
de V es falso para `c > c*`, y el límite del método de §4.3.

**Qué no.** La conclusión de R bajo `H(c)`; la equivalencia con `Q_lin` al mismo `γ`; que la reducción a primos sea imposible.

**Primer paso que falla.** En el cuerpo, §1.8: de `F(G ⊔ B) < 2n^c` no se sigue que la clase `{F < n^c}` sea estable, ni que
**toda** lejanía sin tope caiga. En la tabla del resumen, la fila 3, por R.

**Siguiente paso concreto.** Aplicar las cinco correcciones de §5; con ellas no me queda objeción a las etiquetas PROBADO de 06.

**Fuentes.**
- **Leído:** 06 entero; `RAMA_B2_refutacion.md` (desde la ronda 2), `RAMA_E.md`, `RAMA_P.md`, `RAMA_R.md`, `RAMA_V.md`; `C1_PRIMO_RED.md`;
  `F2_primo_red_completo.md` §§0–5; `factory_2026-11-13/P/INFORME.md` hasta P5; informe C, §§1–3.
- **Dado por bueno, sin releer la fuente:** AKS 1.2 y 1.4 (cita textual del informe P), KSW, Dyson–McKay, Erdős 1947 y Bukh–Sudakov.
- **No revisado:** las filas 2 a 4 de la tabla de §5.5 y los comentarios de §5.3, que 06 no da por probados. De `~/howe82` sólo
  busqué dónde aparece `IsRich`; no contrasté el código.

ESTADO: REFUTADO — las cuentas de 06 pasan, pero la primera afirmación PROBADO que falla es §1.8 (la clase `{F < n^c}` no es estable por injertos de `n^c` vértices, y no toda lejanía sin tope cae por encima de `n^{1+c}`); también fallan el cuantificador de la equivalencia de §1.9 y la fila de R en la tabla, y todo se arregla en el enunciado.
