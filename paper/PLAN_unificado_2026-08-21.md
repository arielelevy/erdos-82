# PLAN — el paper unificado: «Spread contraction and the tensor obstruction for regular induced subgraphs»

> **Decisión del 21/08 (Ariel): unificar A y B en un solo paper, e ir por lo inédito y
> valioso aunque lleve más tiempo.** Este documento fija el hilo argumental, qué entra de
> cada lado, qué queda afuera, y el orden de trabajo. Reemplaza a
> `retencion/RET_esqueleto_2026-08-20.md` (A) y `r1b/R1B_esqueleto_2026-08-20.md` (B,
> suspendido por su gate) como plan vigente.

---

## 1. El hilo argumental (por qué es UN paper y no dos pegados)

```
(1) el problema pide manufacturar coincidencias exactas de grado
        ⟹ la variable de progreso natural es el SPREAD (no el ratio: satura y no compone)
(2) TEOREMA: con un paso de contracción uniforme de pendiente p > 1 + un endgame
    polinomial, f(n) ≥ n^{(1−1/p)γ}. Y con la forma DÉBIL del endgame ya se sigue la
    conjetura ⟹ el problema queda LOCALIZADO en dos enunciados de la coordenada spread
(3) NINGÚN método de primer orden entrega ese paso (azar, afín-en-grado, banda por rango):
    probado, con la identidad del tilt y su medición
(4) los mecanismos de SEGUNDO orden sí lo entregan, con pendiente 2, en la familia de
    todas las construcciones extremales conocidas ⟹ allí la conjetura vale con cota
    POLINOMIAL (módulo un lema de enumeración, cuyo paso 1 probamos)
(5) ¿y en el caso general? la palanca de segundo orden pide anti-concentración CONJUNTA,
    y ahí está la obstrucción: el objeto es un 4º momento de un 3-TENSOR. Lo probamos
    aislándolo (dualidad de momentos + descomposición) y mostramos con adversarios
    certificados que el 2º momento —la única herramienta espectral disponible— es CIEGO
    a él ⟹ la dificultad tiene nombre, nivel y una razón estructural
(6) mapa negativo: cinco familias de métodos enterradas con certificado, y el puente con
    la anticoncentración en grafos Ramsey (KSSS) como el blanco bien puesto
```

**El paper cuenta una sola historia**: *el problema se reduce a una contracción; la
contracción exige segundo orden; el segundo orden funciona en los extremales conocidos y
tiene una obstrucción identificada en el caso general.*

## 2. Qué entra (y con qué etiqueta)

```
§1 Intro: el problema, el estado del arte, la coordenada spread y por qué
§2 La reducción           Thm (bifase) · Cor (localización débil) · Thm (techo condicional)
                          [PROBADO — de A, ya gateado dos veces]
§3 Primer orden no basta  Prop (azar/afín) · Rem (banda por rango) · la defensa vs AKS 1.2
                          [PROBADO — de A]
§4 Segundo orden          Thm (banda de tipos, pendiente 2) · Lem (SEL, masa fija)
                          · Prop (borrado atómico) · Thm (tipos: F ≥ m^{2/5−o(1)})
                          [PROBADO / condicional a los dos lemas ventana — de A]
§5 ★ El lema ventana      enunciado exacto + PASO 1 PROBADO (cambio de medida = e^{O(L²)},
                          constante en k; verificado exhaustivo) + el paso 2 aislado
                          [NUEVO, 21/08 — es la contribución técnica que se persigue]
§6 ★ La obstrucción       dualidad de momentos ΣT_j^p = ΣT_p^j · descomposición
                          ΣT₃⁴ = matricial + D · Schur nivel 2 · (M4-j3) ⟸ Σf_W³ = O(m²polylog)
                          · EL HECHO MEDIDO: 2º momento ciego a los adversariales de j=3
                          [PROBADO (elemental) + MEDIDO con dientes — de B, lo que sobrevivió]
§7 Deslocalización        Lemas E1/E2 (gratis / sin hipótesis a λ ≤ m^{3/4})
                          [PROBADO — de B]
§8 Mapa negativo          los entierros con certificado que el gate B no tumbó
§9 Evidencia certificada  el protocolo + la serie de retención (con la salvedad de
                          presupuesto) + los hosts con hom certificado por CP-SAT
§10 Discussion            la coordenada como esquema · el protocolo · el puente KSSS
                          (el análogo VECTORIAL de su control puntual)
§11 Open problems         (P) · (Q) · el paso 2 del lema ventana · r* · el balance de clases
```

## 3. Qué queda AFUERA (y por qué)

```
B2 (Turán) y (ND-w) tamaño   dominados por richness de KSSS §4.1 — se CITAN, no se enuncian
B3 (anidación)               falso como identificación; el arreglo es el preorden vicinal
                             CLÁSICO (threshold graphs) ⟹ no es nuestro
B5 (degeneración)            two-graphs de Seidel; y el ⟺ sólo vale a y=3
B5' (anti-degeneración)      la aplicación de KSSS 10.1 no cumple sus hipótesis
B10 (casi-gemelos) y B_spec  la cadena tiene condicionales sin cerrar y su contraejemplo
                             estaba fuera de clase (bug + certificado) — no entra
B11/B12 (techos y ventanas)  enunciados falsos como estaban; el techo es del blanco L²
A1/A2 (bloques y KSSS)       A1 confunde conteo con existencia; «espacio idéntico» es falso
el paso suave no-graphon     Esquema (dos términos Θ(σ√m) sin acotar)
```

## 3bis. ¿Y R1? — toca la cota inferior, y entra en TRES capas distintas

**¿R1 toca la cota inferior?** Sí, y es la única línea del repo que apunta a ella **sin
cap**: su forma débil —*todo `C`-Ramsey tiene un regular inducido de tamaño
`y = ω(log m)`*— **ES** #82, y su techo medido (`y* ~ m^{0,51–0,67}`) dice que si cerrara
daría `f(n) = n^{Ω(1)}`, no una constante. Comparar con (RAM), que movía la constante
(`0,5224` contra `0,5`) y estaba capeada en `2·log₂n` por construcción.
⚠ Pero hoy **R1 no tiene ningún teorema de cota inferior propio**: tiene una arquitectura
—(P-1) hecha y auditada (Medido), (P-3) reducida a casi-gemelos ⟸ `B_spec` (Medida; su
refutación quedó retirada el 21/08), (P-2) abierta y concentrando todo— más el cap
potencial en `C` que el gate B señaló. O sea: **apunta a la cota inferior, no la mueve.**

**¿Se puede incorporar al paper unificado?** Sí, en tres capas, y conviene no mezclarlas:

```
CAPA 1 — ENTRA como matemática (ya en el plan, §2 §6 §7):
         la dualidad de momentos · la descomposición ΣT₃⁴ = matricial + D ·
         (M4-j3) ⟸ Σf_W³ = O(m²polylog) de un lado · Schur nivel 2 · E1/E2 ·
         el hecho medido de que el 2º momento es CIEGO a los adversariales de j=3
         ⟹ es la SECCIÓN DE OBSTRUCCIÓN: por qué la palanca de segundo orden que la
         reducción exige es dura. Encaja en el hilo, no lo diluye.

CAPA 2 — ENTRA como marco, pero SÓLO en Discussion/Open problems (1–2 páginas):
         «el mismo problema con la hipótesis C-Ramsey (gratis por F ≥ max(ω,α)) se vuelve
         un problema de conteo cuya obstrucción cuantitativa es el objeto tensorial de la
         sección anterior; y ese espacio de probabilidad es el de KSSS» — que es el puente
         que el paper ya tiene. Sin la arquitectura completa (P-1)+(P-2)+(P-3).

CAPA 3 — NO ENTRA: la arquitectura de R1 como programa con sus enunciados.
         Razones: (i) el gate B tumbó su marco (Lema 2 dominado por richness, Lema 3 falso,
         B5/B5' inválidos, dos correspondencias con KSSS falsas); (ii) sus piezas cargan
         condicionales propios (B_spec Medida, (P-1) Medido) que multiplicarían la
         superficie de ataque de un paper que hoy tiene UN hilo limpio; (iii) el WLOG
         necesita el cuantificador en C y eso hay que resolverlo antes de publicarlo.
         ⟹ si R1 avanza (el balance de clases), es el PAPER SIGUIENTE, no una sección.
```

**La regla operativa**: en el unificado, R1 aporta *por qué la pieza que falta es dura*
(capa 1) y *dónde vive el problema general* (capa 2). El programa completo queda para
después — y lo que lo desbloquearía es el balance, no más marco.

## 4. Orden de trabajo (el largo, sin apuro)

```
1. ★ PASO 2 del lema ventana                            LOCAL — es álgebra + lectura de LW
   (si sale: §4 pasa de condicional a PROBADO para la familia extremal ⟹ el paper
    cambia de categoría, y además paga el condicional del paper type-based)
2. reescribir la parte matricial de §6 (la cadena |Σ'ρ³| ≤ σ_max² usa la matriz CRUDA:
   el gate lo tumbó) y degradar el ⟺ de (M4-j3) a ⟸                     LOCAL
3. leer LW completo (rango de validez, forma exacta del factor gaussiano)  LOCAL
4. VM (mañana): hom certificados de los hosts que §6 y §9 citan (2com/4com/mult2 a
   m ≥ 1024), el pipeline en banda real (m ≥ 1024), y la ventana de densidad a m=256 UNSAT
5. control de presupuesto de la serie de retención a m = 40,44 con ~2 pasos/arista   VM
6. LaTeX unificado → gate final (formato de los dos anteriores) → resumen → decisión
```

## 5. La apuesta, dicha — ⚠⚠⚠ Y PERDIDA EL MISMO DÍA (21/08, tarde)

El paper A solo es publicable ya. **La apuesta de unificar era que el paso 2 del lema
ventana saliera**: con él, la sección 4 dejaba de ser condicional y el paper afirmaba
*«la conjetura de Erdős–Fajtlowicz–Staton vale, con cota polinomial, para toda la familia
de construcciones extremales conocidas»* — un resultado, no un programa. El respaldo de esa
apuesta era el paso 1 («el costo de la ventana es constante»).

> ⚠⚠⚠ **El paso 1 es falso** (`documentos/L22ventana_paso1_2026-08-21.md`, corregido el
> 21/08 a la tarde): `k²w²/8 = L²/8` pide `kw = L` y la hipótesis es `w√k ≤ L`, con la cual
> `k²w² = kL²` ⟹ el costo es `e^{O(kL²)}`, constante **por vértice**. Verificado exhaustivo
> y versionado: la ley medida es lineal en `k` (`k^{0,87–1,04}`, ajuste al 2,7 %).
> ⟹ el paso 1 llega al Lema 4.6 (inferior, que ya tolera `e^{−Ck}`) y **no al 4.5**
> (superior, que pide `C` independiente de `k`). **El Teorema 4.8 sigue condicional en
> pleno.** Y cerrar el paso 2 tampoco alcanza: con el paso 1 en `e^{O(kL²)}` el producto
> queda en `e^{O(kL²)}`.

**⟹ el §5 del paper unificado, tal como está en el §2 de este plan, no tiene contenido**, y
el orden de trabajo del §4 (ítem 1: «PASO 2 del lema ventana — LOCAL, es álgebra + lectura
de LW») está mal priorizado: lo que falta no es álgebra ni lectura de LW, es un argumento
que explote el centrado `Σf = 0` uniformemente sobre la fibra, o una restricción de la clase
de `d`. Es una idea nueva.

**Lo que queda en pie del plan**: §2 §3 (la reducción y el primer orden, PROBADOS, gateados
dos veces), §4 (segundo orden, condicional a 4.5/4.6 como siempre lo fue), §6 §7 (la
obstrucción tensorial y E1/E2, que el gate B dejó en pie), §8 §9 (mapa negativo y evidencia).
**Lo que hay que re-decidir es el eje del paper**: si sigue siendo «reducción + obstrucción»
(publicable, sin la pieza estelar) o si hay otro frente que valga la espera.
