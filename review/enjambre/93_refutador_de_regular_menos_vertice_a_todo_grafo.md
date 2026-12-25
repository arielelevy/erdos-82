# Encargo 93 · Refutador de la ruta: de «regular menos un vértice» a todo grafo

24/12/2026. Un agente (Claude Opus 5.6), sin gate. El informe 79 (la parte que prueba) no estaba en esta carpeta, así
que no se cotejó. No se usó `~/howe82`: del teorema de Howe se toma sólo el enunciado, según `AGENTS.md`.

**Veredicto.** El núcleo no está probado ni refutado.
- Refutarlo exige una familia de grafos con `F(G) = n^{o(1)}` (§2). Ninguna de las familias del encargo lo mata.
- «Se puede probar ahora» no tiene respaldo: Howe vuelve vacua la TR de `FILTRO_2`, y la vacuidad no da tasa (§3).
- Caen la versión con `c = 1` para todo `n` y las regularizaciones que usan a `G` como módulo (§4 y §5).

## 1. El núcleo con cuantificadores

`q(m) = min{F(R − v) : R regular de orden m, v ∈ V(R)}` y `q̲(x) = min_{m ≥ x} q(m)`. Para `g` no decreciente, la
premisa «`F(R−v) ≥ g(m)` para todo `R` regular y todo `v`» equivale a `g ≤ q̲`. La mejor `g` es `q̲`, y el núcleo es:

> **(N)** `∃c>0 ∃n₀ ∀n≥n₀ : f(n) ≥ q̲(⌈n^c⌉)`.

En forma constructiva: para todo `n ≥ n₀` y todo `G` de orden `n` hay un `R` regular de orden `m ≥ n^c` y un `v` con
`F(R − v) ≤ F(G)`. No se pide que `R` contenga a `G`, ni cota superior para `m`.

- Si `g` no es monótona, se lee `f(n) ≥ q(⌈n^c⌉)`; §2 vale igual.
- (N) no es trivial ni vacuo: la premisa siempre se cumple con `g = q̲`.
- Si `c ≤ 1/2`, las cotas superiores conocidas no obligan a nada nuevo. En general (N) da `q̲(n^c) ≤ f(n) ≤ C√n`; con
  `c > 3/4` ya mejoraría el techo `q(m) ≤ m^{2/3+o(1)}` (Corolario de `FILTRO_2` §5.2, condicionado al Teorema A, que
  tiene gate de un agente) a lo largo de infinitos órdenes.

## 2. Por qué no se refuta hoy

**Prop. 1 (PROBADO).** Si (N) es falso, entonces `liminf_n log f(n)/log n = 0`.
*Prueba.* Si (N) falla, para cada `c ∈ (0,1)` hay infinitos `n` con `f(n) < q̲(⌈n^c⌉) ≤ q(⌈n^c⌉) ≤ ⌈n^c⌉ − 1 < n^c`,
porque `R − v` tiene `m − 1` vértices. Entonces el `liminf` es `≤ c` para todo `c`. □

Equivalente: `f(n) ≥ n^ε` para `n` grande ⟹ (N) con cualquier `c ≤ ε`. Un contraejemplo a (N) refuta de paso
`F(n) ≥ n^ε`. El mejor techo conocido es `f(n) ≤ C√n`; `AGENTS.md` (enjambre, frente 13 y gate 18) registra que no hay
construcción con `F = o(√n)`.

**Cor. 2 (PROBADO): criterio para un contraejemplo.** Si `F(G) ≥ ⌈n^c⌉ − 1`, `G` cumple la forma constructiva con `R`
vacío de orden `⌈n^c⌉`. Una familia con cota inferior polinomial para `F` nunca sirve contra (N) con `c` chico.

| Familia pedida | Qué pasa con (N) |
|---|---|
| Paley, circulantes primos | `G` es regular: `F(G) = n`. No sirve. |
| Circulante primo menos un vértice | Es un `R − v`: cumple con `R` el propio circulante, `m = n+1`. No sirve. |
| Incidencia (bipartitos) | `F ≥ n/2` por el lado mayor. No sirve. |
| `G(n,½)` | `F = n^{2/3+o(1)}` a.a.s. (Krivelevich–Sudakov–Wormald, citado por `FILTRO_2` §4.2, no releído). No sirve. |
| `G ⊔ Ḡ` | `F(G ⊔ Ḡ) ≥ F(G)` y el orden sólo se duplica: contraejemplo sólo si `F(G)` ya es subpolinomial. |
| `Q_t[G]`, `Q_t` de orden `t` | `F(Q_t[G]) ≥ F(Q_t)·F(G)`: para `F` subpolinomial hacen falta los dos factores subpolinomiales respecto del orden total. |
| Código-ventana | `G[W]` es `G(m/2,½)` (`documentos/COLAe_A1_segundo_momento_2026-09-02.md` §4), así que a.a.s. `F ≥ F(G[W]) ≥ m^{2/3−o(1)}`, por la misma cita de KSW. No sirve. |

La cota de `Q_t[G]`: se levanta un regular de `Q_t` poniendo en cada fibra la misma copia regular de `G`.

## 3. Howe no da la transferencia cuantitativa

**Prop. 3 (PROBADO, dado el teorema de Howe).** La TR de `FILTRO_2` §2 es verdadera por vacuidad.
*Prueba.* TR dice: `∀K ∃C ∃N ∀n≥N`, si `f(n) ≤ K log n` entonces hay `m ≥ n+1`, `R`, `v` con `F(R−v) ≤ C log m`. Como
`f(n)/log n → ∞`, para cada `K` hay `N(K)` desde el cual la premisa es falsa. Sirve cualquier `C`. □

`AGENTS.md` y `MAPA.md` l. 28 y 79 dicen que «TR no se probó». Como enunciado literal, queda probada por vacuidad; lo
que sigue abierto es el constructor, y (N) es una versión cuantitativa suya. No edité esos archivos.

**Prop. 4 (PROBADO).** (N) no se deduce formalmente sólo de estas relaciones: `f` no decreciente, `f(n+1) ≤ f(n)+1`,
`f(n)/log n → ∞`, `f(n) ≤ C√n`, `f(m−1) ≤ q(m) ≤ m^{2/3}` (todas para argumentos grandes).
*Prueba.* Las funciones `f₀(n) = ⌊log² n⌋` y `q₀(m) = ⌈√m⌉` las cumplen todas para argumentos grandes: `log² n` crece
menos de 1 por paso, así que su parte entera sube a lo sumo 1. Pero `q₀(n^c) ≥ n^{c/2} > log² n ≥ f₀(n)` para todo
`c > 0` y `n` grande. □
Esto no dice que `f₀`, `q₀` sean las funciones reales. Dice que probar (N) requiere un argumento sobre grafos que
relacione `q` y `f` a escalas distintas: no sale de Howe como caja negra más las cotas registradas.

**Alcance del informe 07 (gate 36).** `F(R−v) ≥ √m` está probado para Cayley de orden compuesto (dada la cita CFSG del
gate), y B4 da `(m−1)/2` en fuertemente regulares. Si una prueba de (N) aplicara la premisa sólo a esos `R`, daría sin
hipótesis `f(n) ≥ n^{c/2}`, o sea el problema polinomial entero. No es una refutación, pero sirve de control: quien
pruebe (N) tiene que mostrar un `R` fuera de esas clases, o haber resuelto el problema.

## 4. La versión `c = 1` para todo `n` es falsa

**REFUTADO, dependiente del censo de B (sin gate):** «`f(n) ≥ q(n)` para todo `n`». Los grafos del anexo tienen
`F = 4` en órdenes 13 y 14, y el censo da `q(13) = q(14) = 5`; luego `f(13) ≤ 4 < q(13)` y `f(14) ≤ 4 < q(14)`.

- Comprobado acá con código propio: los dos `F = 4` por enumeración, y que el testigo ``M?`FFDwFo}~_|GnG?`` del censo es
  6-regular con `F(R − 11) = 5`. Eso confirma `q(14) ≤ 5`. La cota inferior `q ≥ 5` es del censo y no se recalculó.
- Es la forma con `g = q`, no necesariamente monótona. Para `g` no decreciente haría falta además `q(m) ≥ 5` en
  `m = 15, 16, 17` y todos los siguientes; no lo comprobé.
- Es un hecho finito: no toca a (N), que admite `c < 1` y `n₀`.

## 5. Entierros de rutas

**Lema 5 (PROBADO): módulos.** Si `R` es regular y `M ⊆ V(R)` es un módulo, `R[M]` es regular. En consecuencia,
`F(R − v) ≥ |M|` para todo módulo `M` que no contenga a `v`.
*Prueba.* Todos los vértices de `M` tienen los mismos vecinos fuera de `M`; al restar esa cantidad fija del grado común
queda un grado interno constante. □
- Un `G` no regular no puede ser módulo de un `R` regular. La sustitución en la que `G` es una fibra no regulariza.
- Si `R = Q[M_1,…,M_t]` con fibras iguales y `t ≥ 2`, cada fibra mide `≤ F(R−v)`, y `Q` tiene al menos `m/F(R−v)` vértices.
- Lo mismo con componentes: toda componente de `R`, o de su complemento, que no contenga a `v` da un regular de su tamaño.
- Límite: no excluye que `G` esté inmerso sin ser módulo. Tampoco contradice a GB (G-N1b), que trata gadgets de spread 2,
  no regulares.

Entierros ya registrados que valen para la forma con inmersión (`documentos/objetivo_2026-11-13/B/`):
- `INFORME.md` B1–B3bis: doble complementario, plantillas homogéneas e inmersiones Sidon/Cayley. La inmersión en
  `Z/MZ` con `M` par tiene un regular de `M/2`.
- `FILTRO_2.md` §4: el primer momento deja de certificar por debajo de `m^{2/3}`; es límite de la cota, no imposibilidad.
- `FILTRO_2.md` §5.3: condicionar el logístico de Dyson–McKay a grados fijos da el uniforme.

Ninguno mata a (N), que no pide inmersión. En `MAPA.md` y en `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md` busqué por
palabras (regulariza, injerto, inmersión, gadget, Q₀, transferencia) y no apareció un entierro de (N); no los leí enteros.

**La ruta de extracción tampoco se refuta.** (E): «todo `G` de orden `n` contiene un inducido `R − v` con `R` regular de
orden `≥ n^c`». (E) ⟹ (N). Y todo inducido regular `U` contiene `U − u`, de orden `|U| − 1`: si `f(n) ≥ n^c`, vale (E).
Refutar (E) para todo `c` también exige `F` subpolinomial. **PROBADO** (las dos implicaciones); (E) queda **ABIERTO**.

## 6. La forma más débil que todavía da `n^c`

> **(W)** Si existe `ε > 0` con `q(m) ≥ m^ε` para `m` grande, entonces existe `δ > 0` con `f(n) ≥ n^δ` para `n` grande.

- (N) ⟹ (W): con `g(m) = m^ε`, `f(n) ≥ n^{cε}`. **PROBADO.**
- En contrarrecíproca: si `liminf log f(n)/log n = 0`, entonces `liminf log q(m)/log m = 0`. Alcanza una sucesión de
  órdenes `m_j → ∞` con `F(R_j − v_j) = m_j^{o(1)}`. Tolera pérdidas polinomiales y no pide un `R` para cada `n`.
- (W) es falso si y sólo si valen a la vez `q(m) ≥ m^ε` para algún `ε` y `liminf log f/log n = 0`. **PROBADO** (es la
  negación). Refutarlo pide más que refutar (N), así que (W) sobrevive a todo lo anterior y queda **ABIERTO**.
- (W) sola no da `n^c`: falta además la premisa `q(m) ≥ m^ε`, abierta (circulantes primos y regulares generales).
- Las funciones de la Prop. 4 violan también (W): tampoco (W) sale de esas relaciones.

## 7. Cierre

**Qué queda probado.** Prop. 1, Cor. 2, Prop. 3 (dado Howe), Prop. 4, Lema 5, (N) ⟹ (W), (E) ⟹ (N).
**Qué no.** (N), (W) y (E) siguen abiertos. La falla de `c = 1` depende de un censo sin gate.
**Primer paso que falta.** Para probar (N): dado `G` con `F(G) = n^{o(1)}`, construir un regular `R` de orden `≥ n^c` con
`F(R − v) ≤ F(G)`; el intento registrado (`FILTRO_2` §3.2, cruce de dos copias) se detiene en la suma (CRUCE). Para
refutarlo: una familia con `F = n^{o(1)}`.
**Siguiente paso concreto.** Apuntar a (W), no a (N), y revisar el 79 con dos preguntas: qué `R` construye cuando
`F(G) = n^{o(1)}`, y si `G` queda como módulo de `R` (Lema 5).

**Fuentes.** Leídos: `FILTRO_2.md` entero, `B/INFORME.md` desde B1 hasta el censo, `36_gate…md` hasta §4, y las
cabeceras de `AGENTS.md`, y `COLAe_A1` §4 (construcción del código-ventana). Dados por buenos sin releer: Howe, KSW, Dyson–McKay, Teorema A y el censo.

## Anexo: controles

Segundos de cómputo, un núcleo. El buscador (C, recocido sobre el número de subconjuntos regulares de orden `≥ 5`) dio los
testigos y el verificador (Python, enumeración completa) los comprobó. Salida del verificador:

```text
n 13 F 4
n 14 F 4
n 15 F 4
n 16 F 4
grados {6} F(R-11) 5
```

Los de orden 15 y 16 muestran `f(15), f(16) ≤ 4`; no se usan, porque el censo no llega a `q(15)` ni a `q(16)`.

Verificador (`python3 -I ver93.py`):

```python
def F(a,n,forb=0):
    b=0
    for S in range(1,1<<n):
        k=S.bit_count()
        if k<=b or S&forb: continue
        if len({(a[i]&S).bit_count() for i in range(n) if S>>i&1})==1: b=k
    return b
W=["1f1c c00 509 7d5 11e9 250 1bb8 1858 1a5d 169 180f 15c3 dd1",
"2840 1c68 1310 2bf2 192c 23da 3d2b a28 1a7c 1dac 2a42 37db b56 c69",
"4db8 1c50 3458 3e75 186f 4719 81e 4101 1ea1 528 5b2f 755b 6d1e 180c 1ca1",
"bc4 9c4 3fab f8f4 5408 f40c 3f0b 360f 2847 8c5 d8f4 374f ccfc c9ec 3438 3428"]
for w in W:
    a=[int(x,16) for x in w.split()];n=len(a)
    assert all((a[i]>>j&1)==(a[j]>>i&1) for i in range(n) for j in range(n))
    assert not any(a[i]>>i&1 for i in range(n))
    print("n",n,"F",F(a,n))
s="M?`FFDwFo}~_|GnG?" # testigo del censo para q(14), v=11
bits=[(ord(c)-63)>>k&1 for c in s[1:] for k in range(5,-1,-1)]
n=ord(s[0])-63;a=[0]*n;t=0
for j in range(1,n):
    for i in range(j):
        if bits[t]:a[i]|=1<<j;a[j]|=1<<i
        t+=1
print("grados",{x.bit_count() for x in a},"F(R-11)",F(a,n,1<<11))
```

Buscador (`gcc -O3 -march=native sa.c -lm`; `./sa 13 1 20000` y `./sa 14 3 20000` reproducen los dos primeros testigos):

```c
// busca G de n vertices con F(G)<=4: recocido sobre #subconjuntos regulares de orden >=5
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int n;unsigned a[20];
int cost(){int c=0;for(unsigned S=1;S<(1u<<n);S++){if(__builtin_popcount(S)<5)continue;
 unsigned t=S;int d=__builtin_popcount(a[__builtin_ctz(t)]&S);t&=t-1;
 while(t){if(__builtin_popcount(a[__builtin_ctz(t)]&S)!=d)break;t&=t-1;}if(!t)c++;}return c;}
int main(int k,char**v){n=atoi(v[1]);srand48(atoi(v[2]));int it=atoi(v[3]);
 for(int r=0;;r++){for(int i=0;i<n;i++)a[i]=0;
 for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(drand48()<.5){a[i]^=1u<<j;a[j]^=1u<<i;}
 int c=cost();for(int s=0;s<it;s++){double T=2.5*pow(0.1,(double)s/it);int i=lrand48()%n,j=lrand48()%n;if(i==j)continue;
 a[i]^=1u<<j;a[j]^=1u<<i;int e=cost();if(e<=c||drand48()<exp((c-e)/T))c=e;else{a[i]^=1u<<j;a[j]^=1u<<i;}
 if(!c){printf("n=%d F<=4 filas:",n);for(int i=0;i<n;i++)printf(" %x",a[i]);puts("");return 0;}}
 fprintf(stderr,"n=%d r%d c=%d\n",n,r,c);}}
```

**Sobre la etiqueta.** El criterio del encargo admite `PROBADO` cuando el núcleo sobrevive a todos los ataques. Acá
sobrevive a los de §2 y §5, pero no hay prueba de (N); se usa `PARCIAL` para que no se lea como teorema.

ESTADO: PARCIAL, el núcleo sobrevive a todas las familias del encargo y refutarlo exigiría `F = n^{o(1)}`, pero no está probado ni se sigue de Howe; sólo cae la versión `c = 1` para todo `n`, módulo el censo sin gate.
