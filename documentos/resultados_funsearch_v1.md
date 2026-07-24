# Búsqueda evolutiva de grafos extremales para Erdős #82 — Resultados v1 (validado)

**Fecha**: julio 2026. **Estado**: método implementado y **validado contra ground truth**.
**Código**: `codigo/funsearch.py`, `verify_result.py`, `validate_solver.py`, `true_fn.py`,
`multi_restart.py`, `targeted_attempt.py`. **Datos**: `codigo/resultados_funsearch/`.

---

## 1. Objetivo y definición

Buscar computacionalmente grafos $G$ en $n$ vértices con $F(G)$ mínimo, donde
$F(G) = \max\{|S| : G[S]\text{ regular}\}$, y $f(n) = \min_G F(G)$.

**Convención confirmada rigurosamente**: $f(n) = \min_G \max_S |S|$ ("todo grafo de $n$
vértices contiene un subgrafo regular inducido en *al menos* $f(n)$ vértices"). La página
de erdosproblems dice "*mayor que*", pero eso es impreciso: verifiqué por enumeración
exhaustiva + dos solvers independientes que el mínimo real para $n=5$ es 3 (un triángulo
más 2 vértices aislados no tiene subgrafo regular de tamaño 4), y la literatura da
$f(5)=3$. Bajo "mayor que" estricto daría 2. Luego la convención es "al menos".

**Ground truth** (erdosproblems.com; Fajtlowicz–McColgan–Reid–Staton 1995; McKay):
$$f(5)=3,\quad f(7)=4,\quad f(16)=5,\quad f(17)=6.$$

## 2. Hallazgo metodológico: fitness barato NO sirve

Primer diseño (algoritmo genético con fitness = cota inferior heurística de $F$): **falló**.
El heurístico subestimaba $F$ (reportaba ~5 en grafos con $F$ real 12) y el GA convergía a
grafos que *engañaban al heurístico*, terminando peor que el baseline aleatorio.
**Lección**: para minimizar $F(G)$ hay que usar el valor **exacto** (ILP). Se pasó a
recocido simulado con energía $=F(G)$ exacto.

## 3. Validación (tres partes, todas ejecutadas)

**Parte A — el solver ILP es exactamente correcto.** 124/124 casos coinciden con fuerza
bruta exhaustiva ($n=8\dots16$, densidades 0.3/0.5/0.7) + Paley(13/17) y Turán exactos.
(`validate_solver.py`)

**Parte B — $f(n)$ verdadero por enumeración exhaustiva coincide con la literatura.**
$f(4)=2,\ f(5)=3,\ f(6)=3,\ f(7)=4$ — idéntico a los valores publicados. (`true_fn.py`)

**Parte C — ¿la búsqueda alcanza el óptimo verdadero? A veces, no siempre.**

| $n$ | $f(n)$ real | SA ciego (6 reinicios) | SA dirigido (6 reinicios) | veredicto |
|-----|-------------|------------------------|---------------------------|-----------|
| 16  | **5**       | 6 (0/12 llegan a 5)    | 6                         | **+1 arriba** |
| 17  | **6**       | 6 (1/6 llega; 5/6 → 7) | —                         | alcanza (raro) |

El óptimo verdadero vive en cuencas **raras** que el multi-arranque a veces encuentra
($n=17$, 1 de 6) y a veces no ($n=16$, 0 de 12 con el presupuesto usado). Los movimientos
**dirigidos** (romper el subgrafo regular testigo con el ILP) **no cerraron el gap** en
$n=16$: romper un subgrafo regular de tamaño 6 genera otro en otra parte (whack-a-mole).
Esto refleja el tema central del proyecto: $F(G)$ es una propiedad global/multivariada que
los métodos locales no controlan bien (ver `nota_structural_intractability_draft_v0.md`).

## 4. Tabla de escala (cotas superiores sobre $f(n)$)

Recocido simulado con $F$ exacto, cada valor re-verificado con `verify_result.py`
(60 s/grado, sin poda). **Son cotas superiores** sobre $f(n)$; por la Parte C, algunas
están ~1 por encima del verdadero.

| $n$ | $G(n,1/2)$ min | Bollobás min | **SA (nuestro)** | $f(n)$ real | $F/\log_2 n$ |
|-----|----------------|--------------|------------------|-------------|--------------|
| 16  | 6              | 8            | 6                | **5**       | 1.50 |
| 17  | —              | —            | 6                | **6**       | 1.47 |
| 18  | 8              | 9            | 7                | ?           | 1.68 |
| 20  | 9              | 10           | 8                | ?           | 1.85 |
| 22  | 10             | ~11          | 8                | ?           | 1.79 |
| 24  | 11             | 11           | 9                | ?           | 1.96 |
| 26  | 11             | 10           | 9                | ?           | 1.91 |

Observaciones: (1) SA siempre $\le$ los baselines. (2) $F/\log_2 n$ crece (consistente con
la conjetura, aunque sean cotas superiores). (3) $F/n^{2/3}$ se mantiene ~1.0 — el mínimo
alcanzable rastrea $n^{2/3}$, coherente con Krivelevich–Sudakov–Wormald.

## 5. Cierre del gap: la búsqueda SÍ alcanza el óptimo (con el método correcto)

El SA simple (ciego o dirigido) tocaba techo en 6 para $n=16$. Tres mejoras sucesivas lo
resolvieron:

1. **Circulantes: descartados.** Probé los 256 circulantes de $n=16$: **todos dan $F=16$**
   (un circulante es vértice-transitivo ⇒ regular ⇒ el grafo entero es regular). Los grafos
   simétricos son lo *opuesto* de lo que se busca. El extremal es irregular y sin simetría
   (por eso McKay lo halló por generación exhaustiva, no por estructura). (`circulant_search.py`)

2. **Energía con gradiente.** $F(G)$ es entero con mesetas: romper un subgrafo regular de
   tamaño $F$ crea otro. Solución: energía lexicográfica $(F(G),\, c)$ con $c=$ nº de
   subconjuntos regulares de tamaño $F$. Minimizar $c$ da descenso donde $F$ es plano.
   (`gap_closer.py`) — bajó $c$ de ~50 a ~9 pero no a 0.

3. **Pulido con tunneling.** Desde el mejor grafo $F=6$ (con $c$ bajo), atacar sólo esos
   testigos con descenso + kicks + reheating. **Llegó a $c=0$ ⇒ $F=5$ en el paso 228.**
   (`polish.py`)

**RESULTADO: reproducido $f(16)=5$, verificado exactamente** (`verify_result.py`, 60 s/grado,
sin poda). El grafo tiene $\omega=\alpha=5$ y grados de 2 a 12 (irregular, tipo Ramsey).
Guardado en `resultados_funsearch/polished_n16.json`.

## 6. Veredicto honesto

- El **solver es confiable** (124/124 vs fuerza bruta + literatura).
- La **búsqueda alcanza el óptimo verdadero** con el pipeline correcto: energía-con-conteo
  + pulido-con-tunneling. Reprodujo $f(16)=5$, el valor exacto de McKay. El "techo +1" del
  SA ingenuo NO era fundamental; era falta de gradiente.
- Los valores de la tabla §4 (SA ingenuo) son cotas superiores; con el pipeline nuevo
  varios probablemente bajan 1. **Falta re-correr la tabla con el método ganador.**

## 6bis. Robustez confirmada en $n=17$

Pipeline completo (gap_closer → polish), 3 trials independientes: **3/3 alcanzan
$f(17)=6$**, verificado (`solve_pipeline.py`, `resultados_funsearch/pipeline_n17.json`).
Comparar con el SA ingenuo, que sólo lo lograba 1/6. El pipeline reproduce el óptimo exacto
contra TODO el ground truth disponible: $f(16)=5$ y $f(17)=6$. Método validado end-to-end.

## 7. Próximos pasos

1. **Re-correr la tabla de escala** ($n=18\dots26$) con gap_closer+polish y comparar
   $F/\log n$ vs $F/n^{2/3}$ con valores ya ajustados.
2. **Gurobi** (registro académico): $F(G)$ exacto hasta $n\approx 200$; sin él CBC se
   atasca ~$n=80$. Decisión del autor.
3. Recién con el pipeline validado a más escala tiene sentido gastar Azure en $n$ grande.

## 7bis. VALORES EXACTOS CERTIFICADOS: f(18)=f(19)=f(20)=6

Resultado con estatus de teorema (no solo cota superior), vía un lema elemental:

**Lema (monotonía).** f(n) es no-decreciente. *Prueba:* dado cualquier grafo G en n+1
vértices, borrar un vértice da G' en n vértices, que contiene un subgrafo regular inducido
de tamaño ≥ f(n); ese subgrafo es inducido en G. Luego F(G) ≥ f(n) para todo G, así que
f(n+1) ≥ f(n). ∎

**Certificación.** McKay probó f(17)=6. Por monotonía, f(18) ≥ f(19) ≥ f(20) ≥ 6.
Nuestra búsqueda halló grafos en 18, 19 y 20 vértices con F=6, **verificados exactamente**
(ILP a 90 s/grado, sin poda; `frontier_n{18,19,20}.json`). Luego f(n) ≤ 6 para esos n.
Por lo tanto:
$$\boxed{f(18) = f(19) = f(20) = 6}$$
Tres términos exactos nuevos más allá de McKay (que publicó hasta n=17). El aporte
computacional esencial fue *hallar y verificar* los grafos testigo con F=6 (no trivial:
agregar vértices tiende a subir F). f(22) queda en {6,7} (tenemos testigo F=7 verificado
pero no se puede fijar la cota inferior con monotonía).

## 8. Frontera de valores f(n) (cotas superiores por búsqueda)

Extendiendo más allá de McKay (exacto hasta n=17) con el pipeline validado:

| n | 16 | 17 | 18 | 19 | 20 | 22 |
|---|----|----|----|----|----|----|
| f(n) | **5** | **6** | ≤6 | ≤6 | ≤6 | ≤7 |
| confianza | exacto | exacto | 3/3 | 3/3 | 2/2 | 1/2 |

(16,17 exactos verificados; 18-20 con convergencia 3/3 o 2/2 → alta confianza; 22 menos
firme.) Nota: el SA ingenuo daba n=20→8; el pipeline da 6 (era +2 flojo). Código:
`frontier_to30.py` (resumible). n=24-30 quedaron pendientes por costo de cómputo.

## 9. Búsqueda de construcciones parametrizadas (`structured_search.py`)

Pivote hacia lo único que la computación puede aportar a la conjetura asintótica: una
**construcción parametrizada por n**, analizable (a diferencia de un grafo suelto). Se busca
el kernel W(x,y) de un grafo inhomogéneo (x=i/(n-1)), generalizando Bollobás-AKS
(W=p(x)p(y), p=1/4+x/2).

**Construcción hallada** (score = F/F_Bollobás promedio = 0.75):
```
p(x)   = clip(0.219 + 0.407·x + 0.564·x², 0.03, 0.97)
W(x,y) = clip( p(x)·p(y) + 0.363·|x−y|, 0.03, 0.97)
```
Gradiente cuadrático (más fuerte que el lineal de Bollobás) + término de distancia
|x−y| (vértices lejanos en el orden se conectan más).

**Test de escala (`scaling_test.py`)** — F_kernel/F_Bollobás por n:

| n | 24 | 28 | 32 | 36 | 40 |
|---|----|----|----|----|----|
| ratio | 0.76 | 0.84 | 0.81 | 0.74 | 0.84 |

**Veredicto: mejor CONSTANTE, no mejor exponente.** El ratio es plano (~0.80), no decrece.
La construcción bate a Bollobás por ~20% de forma estable y reproducible, pero con la misma
ley F ~ √n. **NO mejora la cota asintótica O(√n log^{3/4}n) de AKS**; no es un resultado
teórico. Para tocar la conjetura haría falta un kernel cuyo ratio *decrezca* con n — no
hallado en la familia producto+distancia.

## 10. Balance de la sesión

- **Método validado**: solver exacto (124/124), búsqueda que alcanza el óptimo real
  (f(16)=5, f(17)=6 reproducidos y verificados).
- **Frontera extendida**: f(18)-f(22) como cotas superiores de alta confianza (más allá de
  McKay).
- **Construcción**: mejora de constante (~20%) sobre Bollobás, sin mejora asintótica.
- **La conjetura sigue intacta** — como era de esperar en un problema de 70 años. La
  computación aquí es exploratoria y de soporte, no resolutiva.

---

*Experimento computacional y análisis con asistencia de IA (estilo Alexeev–Mixon 2025).*
