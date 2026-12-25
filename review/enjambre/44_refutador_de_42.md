# Encargo 44 · Refutador de `42_potencia_ruta_nueva.md`

24/12/2026 · tanda 4 del enjambre, objetivo `17442acd`. Autor: una sesión de Claude Fable 5.2, sola, sin subagentes.
**Es la lectura de un agente; no es gate multiagente.** Papel más un control de segundos (§6). `~/howe82` no se
consultó: el informe 42 no pasa por la prueba formal.

## 0. Veredicto

El informe 42 ya trae refutado su propio primer lema (L-S). Lo que había para romper era esa refutación (3.1–3.4), el
filtro de entropía (E, E′), la tabla de §4 y el testigo `G ⊔ Ḡ`. **No encontré error en ninguna de las pruebas.**
Encontré tres defectos menores, ninguno toca una etiqueta PROBADO del resumen:

| # | Dónde | Defecto | Gravedad |
|---|---|---|---|
| D1 | §4, fila «producto lexicográfico» | la cota `≤ m²/8 + O(m log m)` pide `a ≥ 2` **y** `b ≥ 2`; el informe sólo pone `b ≥ 2`. Con `a = 1`, `Q[H] = H` es cualquier grafo y la entropía es `C(m,2)` | menor, con arreglo de una palabra |
| D2 | §3 «Lectura», §4 nota, §6 | «`F(G(n,½)) = Θ(n^{2/3})` (KSW)» está escrito como hecho en tres lugares, con la fuente sin leer. De memoria, y también sin leer la fuente acá, KSW da existencia para órdenes `o(n^{2/3})` e inexistencia desde `Cn^{2/3}`, que no es un `Θ`. El repo tiene el abstract leído por otro agente (`equipo_2026-10-07/F3_primos_F_chico.md` §6): «a largest induced regular subgraph of G(n,1/2) has about n^{2/3} vertices»; dice «about», no `Θ`. No entra en ninguna prueba | menor; citar F3 §6 y escribir «about `n^{2/3}`» |
| D3 | E′ | el enunciado fija el orden en `m = n^c` exacto. Una ruta real da «orden `≥ n^c`»; la conclusión correcta es «existe `m ∈ [n^c, n]` con `β_m ≤ log₂ n + 1`». La prueba es la misma | menor, de cuantificador |

Además hay una cuestión de alcance, que el informe dice en la nota de §4 pero no en el resumen: E′ **no entierra
ninguna ruta por dicotomía** (§3 de este informe).

## 1. El enunciado principal, copiado, y si está bien cuantificado

> **L-S.** Existe `c > 0` tal que todo grafo de `n` vértices tiene un inducido vértice-transitivo de orden `≥ n^c`.

- Cuantificadores: `∃c>0 ∀n ∀G`. La negación que hace falta es `∀c>0 ∃n ∃G` sin inducido VT de orden `≥ n^c`. El
  Teorema 3.4 la da para todo `n` con `4 log₂ n + 6 < n^c`. **Bien cuantificado, no vacuo.**
- L-S es exactamente la ruta S, no una versión más fuerte: una órbita `O` de `K ≤ Aut(G[S])` da `G[O]` VT
  (Obs. 3.2), y al revés, un inducido VT `G[O]` es una órbita de `Aut(G[O])` con `S = O`. Refutar L-S refuta la ruta
  entera, no un caso.

> **Lema E.** Si `log₂|𝒫_m| ≤ C(m,2) − mβ_m` (`𝒫` cerrada por isomorfismo), entonces
> `E #{S : |S| = m, G(n,½)[S] ∈ 𝒫} ≤ 2^{m(log₂ n − β_m)}`.

Bien cuantificado. Vale para cada `m` por separado; la hipótesis «para todo `m ≥ m₀`» sólo se usa en la cola.

## 2. Prueba paso por paso

| Paso | Qué revisé | Resultado |
|---|---|---|
| 3.1 | Burnside con `K` finito, acción posiblemente no fiel. Promedio de `fix` igual a 1 y `fix(id) = m ≥ 2` ⟹ algún `g` con `fix(g) = 0` | cierra |
| 3.2 | La restricción de `K` a una órbita cae en `Aut(G[O])` porque `G[O]` es inducido en `G[S]` | cierra |
| 3.3 | Un par fijo por `σ` sin puntos fijos es `{x, σx}` con `σ²x = x`; son disjuntos, `≤ m/2`. El resto, órbitas de tamaño `≥ 2`. Total `≤ C(m,2)/2 + m/4` | cierra; exacto en `m = 4, 6` (control) |
| 3.4 | `P(σ ∈ Aut) = 2^{−(C(m,2) − #órb)}`; unión `C(n,m)·m! ≤ n^m`; exponente `m(log₂ n − (m−2)/4)`; con `m ≥ 4log₂ n + 6` es `≤ −m`; cola `2^{1−m₀} ≤ 2^{−4log₂ n − 5}` | cierra; rehice la aritmética |
| E | `P(G[S] ∈ 𝒫) = |𝒫_m|·2^{−C(m,2)}` usa el cierre por isomorfismo. `β_m ≥ η(m−1)/2 ≥ log₂ n + 1` ⟺ `m ≥ (2/η)(log₂ n + 1) + 1` | cierra |
| E′ | Si toda `G` tiene un inducido en `𝒫_m`, la esperanza es `≥ 1`, luego `β_m ≤ log₂ n` | cierra, con D3 |
| `G ⊔ Ḡ` | Las componentes de un VT son isomorfas y VT; la unión disjunta de copias de un VT es VT; `Ḡ ~ G(n,½)`; unión de dos eventos | cierra |

**Primer paso que no cierra: ninguno.** No hay hipótesis escondida de `m` chico: 3.4 usa `m ≥ 2` y la cota vale
para todo `n ≥ 1`.

Filas de la tabla de §4, recontadas:
- VT: `≤ m!·2^{C(m,2)/2 + m/4}`. Correcto.
- Circulante o Cayley sobre un grupo dado: `≤ m!·2^m`. Correcto.
- Cografos: `2^{O(m log m)}` etiquetados. Correcto. Ancho modular `≤ s` fijo: árbol modular con `O(m)` nodos, cada
  uno con un cociente de `≤ s` vértices, `m!·2^{O(s²m)}`. Correcto para `s` fijo, con constante que depende de `s`.
- Lexicográfico: correcto sólo con `a, b ≥ 2` (D1).
- Bipartito con lados independientes: `≤ 2^m·2^{m²/4}`. Correcto.
- `q` clases con bloques homogéneos: `≤ q^m·2^{C(q,2)+q}`. Correcto.
- Las dos filas «no la filtra» están bien marcadas.

## 3. Alcance de E′ (lo que el resumen no dice)

E′ se aplica a la familia `𝒫` de **todos** los certificados que una ruta puede emitir. Una ruta por dicotomía
(«o estructura de baja entropía, o bloque pseudoaleatorio con regular genérico») tiene como `𝒫` la unión, y la
unión con la rama genérica tiene entropía plena. E′ no la toca. Lo que E entierra, **PROBADO**, es sólo esto:

> ninguna ruta cuyo **único** certificado tenga entropía `≤ (1−η)C(m,2)` da más de `(2/η)(log₂ n + 1) + 1` en
> `G(n,½)`, y por lo tanto no da `F(n) ≥ n^c`.

El informe lo dice en la nota al pie de la tabla («filtro sobre métodos, no sobre grafos») y en §5. La frase del
ESTADO («extiende el entierro a todo certificado de entropía `≤ (1−η)C(m,2)`») es correcta leída así, y sería falsa
leída como «ninguna ruta puede usar esos certificados en alguna rama». No sube ni baja etiqueta; es una precisión.

## 4. Contraejemplos buscados

- **`G(n,½)`**: es el testigo del propio informe, contra L-S. No es contraejemplo a 3.4 ni a E: son enunciados
  sobre ese modelo. Control en `n = 12` (§6): el mayor inducido con automorfismo sin puntos fijos tiene 8 vértices,
  contra la cota `20,3`. No prueba nada asintótico.
- **`G ⊔ Ḡ`**: prueba revisada (§2), cierra.
- **`Q_t[G]`**: el informe no afirma cota. Sin nada que refutar. Queda **ABIERTO**, como él dice.
- **Paley y circulantes primos**: son VT, la ruta da `F = n` y es trivial. No contradicen 3.4 (no son típicos) ni E
  (`|𝒫_m| ≤ m!·2^m` para circulantes: E dice que en `G(n,½)` no aparecen circulantes inducidos grandes, y eso no
  dice nada de `F` de un circulante). Coherente.
- **Contra E**: probé si la cota `2^{m(log₂ n − β_m)}` podía fallar por contar mal `|𝒫_m|` con etiquetas. No: la
  cuenta es sobre grafos etiquetados en `[m]` y el cierre por isomorfismo la hace independiente de `S`.
- **Código-ventana**: el informe no afirma nada. No lo examiné tampoco.

## 5. ¿Repite un entierro del repo?

Busqué `vértice-transitiv`, `automorfismo sin puntos`, `asimétric`, `filtro de entrop` en `MAPA.md`,
`historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md`, `documentos/` y `review/`.
- La ruta S como enunciado global no aparece. Los usos de «vértice-transitivo» que encontré están en el Camino B
  (Q₀, `documentos/objetivo_2026-11-13/B/`), en `equipo_2026-10-07/F3_primos_F_chico.md` y en 13 del enjambre; por
  los nombres y el contexto son sobre hosts transitivos, no sobre inducidos transitivos de un grafo arbitrario.
  **Segunda pasada (leídos los pasajes, no los documentos enteros):**
  - `documentos/equipo_2026-10-07/F3_primos_F_chico.md` §6 (l. 187–190) es el antecedente más cercano: «`F(G) ≥`
    tamaño de la mayor órbita de `Aut(G)`» y «≥ longitud del mayor ciclo de un automorfismo», anotado como
    «generalización gratis» de una clase «sin contenido». Es el principio **O** sobre `Aut(G)` del grafo entero, no
    sobre inducidos, y no trae cota superior ni refutación. **42 no lo cita.** No es un entierro repetido: 42 enuncia
    la versión global sobre inducidos y la refuta; F3 sólo la roza.
  - `documentos/objetivo_2026-11-13/B/INFORME.md` B7 (l. 109–117): órbitas propias en hosts vértice-transitivos, con
    el límite en circulantes primos de estabilizador `{±1}`. Es lo que 07 §3.1 retoma; 42 lo cita vía 07.
  - `review/enjambre/13` l. 160–161 y `07` §1–§3.1: hosts transitivos, coherentes con lo que 42 dice de ellos.
  - El resto de las apariciones (`README.md`, `resultados_funsearch_v1.md`, `centrado_y_conjunta`, informes de la
    ola 2 de Factory) son menciones de que un transitivo es regular; no las abrí más allá de la línea.
- `PARA_EL_QUE_SIGA` l. 83 lista «entropía» entre las 16 herramientas descartadas. Ahí es entropía como herramienta
  para **probar** la cota inferior; el filtro E es un primer momento usado como **entierro de métodos**. No es el
  mismo objeto. El informe 42 cita esa lista en su §1, ítem 10.
- No hay repetición de entierro. Tampoco hay ruta viva: el sublema D(a) es la barrera `k`-local ya nombrada en
  `OBJETIVO.md` del 13/11, y el informe lo dice.

## 6. Control (segundos, un núcleo)

Verifica: (1) Lema 3.3 y la cota de entropía de la fila VT, con la suma exacta `Σ_σ 2^{#órb(σ)}`; (2) el defecto D1;
(3) en una muestra de `G(12,½)`, el mayor inducido con automorfismo sin puntos fijos. No prueba órdenes.

```python
import itertools, math, random
for m in range(2,7):
    pairs=list(itertools.combinations(range(m),2))
    ders=[s for s in itertools.permutations(range(m)) if all(s[i]!=i for i in range(m))]
    def orb(s):
        seen=set(); c=0
        for p in pairs:
            if p in seen: continue
            c+=1; q=p
            while q not in seen:
                seen.add(q); q=tuple(sorted((s[q[0]],s[q[1]])))
        return c
    mo=max(orb(s) for s in ders)
    tot=sum(2**orb(s) for s in ders)
    print(m,"max_orb",mo,"<=",len(pairs)/2+m/4, "sum 2^orb",tot,"<= m!*2^(C/2+m/4)=",round(math.factorial(m)*2**(len(pairs)/2+m/4),1))
for m in (16,64):
    for a in (1,2,4,m//2,m):
        b=m//a; print("lex m",m,"a",a,"b",b,"C(a,2)+C(b,2)=",math.comb(a,2)+math.comb(b,2),"m^2/8=",m*m/8)
random.seed(1); n=12
A=[[0]*n for _ in range(n)]
for i in range(n):
    for j in range(i):
        A[i][j]=A[j][i]=random.getrandbits(1)
def has_der(S):
    k=len(S); img=[None]*k; used=[False]*k
    def bt(i):
        if i==k: return True
        for j in range(k):
            if j==i or used[j]: continue
            if all(A[S[i]][S[t]]==A[S[j]][S[img[t]]] for t in range(i)):
                img[i]=j; used[j]=True
                if bt(i+1): return True
                used[j]=False
        return False
    return bt(0)
best=0
for k in range(n,1,-1):
    if any(has_der(S) for S in itertools.combinations(range(n),k)):
        best=k;break
print("n",n,"mayor inducido con desarreglo-aut:",best,"cota 4log2n+6=",4*math.log2(n)+6)
```

Salida:

```
2 max_orb 1 <= 1.0 sum 2^orb 2 <= m!*2^(C/2+m/4)= 4.0
3 max_orb 1 <= 2.25 sum 2^orb 4 <= m!*2^(C/2+m/4)= 28.5
4 max_orb 4 <= 4.0 sum 2^orb 72 <= m!*2^(C/2+m/4)= 384.0
5 max_orb 3 <= 6.25 sum 2^orb 256 <= m!*2^(C/2+m/4)= 9133.1
6 max_orb 9 <= 9.0 sum 2^orb 12800 <= m!*2^(C/2+m/4)= 368640.0
lex m 16 a 1 b 16 C(a,2)+C(b,2)= 120 m^2/8= 32.0
lex m 16 a 2 b 8 C(a,2)+C(b,2)= 29 m^2/8= 32.0
lex m 16 a 4 b 4 C(a,2)+C(b,2)= 12 m^2/8= 32.0
lex m 16 a 8 b 2 C(a,2)+C(b,2)= 29 m^2/8= 32.0
lex m 16 a 16 b 1 C(a,2)+C(b,2)= 120 m^2/8= 32.0
lex m 64 a 1 b 64 C(a,2)+C(b,2)= 2016 m^2/8= 512.0
lex m 64 a 2 b 32 C(a,2)+C(b,2)= 497 m^2/8= 512.0
lex m 64 a 4 b 16 C(a,2)+C(b,2)= 126 m^2/8= 512.0
lex m 64 a 32 b 2 C(a,2)+C(b,2)= 497 m^2/8= 512.0
lex m 64 a 64 b 1 C(a,2)+C(b,2)= 2016 m^2/8= 512.0
n 12 mayor inducido con desarreglo-aut: 8 cota 4log2n+6= 20.339850002884624
```

Las filas `a = 1` y `b = 1` muestran D1: `C(m,2)` contra `m²/8`. La fila `b = 1` ya la excluye el informe; la
`a = 1`, no.

## 7. Informe en la forma pedida

**Qué queda probado** (lectura de un agente, de otro modelo que el autor; sin gate multiagente).
1. Lema 3.1, Obs. 3.2, Lema 3.3 y Teorema 3.4, con sus constantes: en `G(n,½)`, con probabilidad
   `≥ 1 − 2^{−4log₂ n − 5}`, ningún inducido de orden `≥ 4log₂ n + 6` tiene un automorfismo sin puntos fijos.
   **PROBADO.**
2. **L-S REFUTADO** para todo `c > 0`, y con él la ruta S completa (§1).
3. Lema E y Corolario E′, con la corrección de cuantificador D3. **PROBADO**, con el alcance de §3: sólo rutas de
   certificado único.
4. Testigo `G ⊔ Ḡ`: todo inducido VT tiene `< 8log₂ n + 12` vértices a.a.s. **PROBADO.**
5. Tabla de §4: las filas marcadas valen, la del lexicográfico con `a, b ≥ 2` (D1).

**Qué no.**
- Ninguna ruta hacia `n^c` sale del informe 42: su sublema D es **ABIERTO** y es la barrera `k`-local.
- «`F(G(n,½)) = Θ(n^{2/3})`»: no verificado por el autor ni por mí (D2). No se usa en ninguna prueba.
- `Q_t[G]` y código-ventana: **ABIERTO**, sin afirmación.
- Novedad de 3.4: no la reclama el autor y no la busqué en la literatura.
- De los documentos del repo que mencionan «vértice-transitivo» leí los pasajes, no los documentos enteros (§5).

**Primer paso que falla o falta.** En las pruebas, ninguno. En la ruta S, el primero que falla es L-S mismo, como
dice el autor.

**Siguiente paso concreto.** En 42: agregar `a ≥ 2` en la fila del lexicográfico; cambiar `Θ(n^{2/3})` por la cita
de F3 §6 («about `n^{2/3}`»), sin `Θ`; citar F3 §6 como antecedente del principio de órbitas; reescribir E′ con «existe `m ∈ [n^c, n]`»; y subir al resumen la frase de alcance de §3
(certificado único). Con eso puede entrar a la tabla de etiquetas aceptadas como «L-S REFUTADO; E y E′ PROBADO,
gate de un agente».

ESTADO: REFUTADO — el lema principal de 42 (L-S: inducido vértice-transitivo de orden `n^c` en todo grafo) es falso, como su propio autor concluye; la refutación (3.4), el filtro E/E′ y el testigo `G ⊔ Ḡ` sobreviven a la revisión, con tres defectos menores (D1–D3) y sin ruta viva hacia `n^c`.
