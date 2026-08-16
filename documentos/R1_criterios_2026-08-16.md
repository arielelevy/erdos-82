# R1 — criterios fijados ANTES de medir. Un fracaso cierra la rama.

**2026-08-16.** Ataque a R1 (`rutas_nuevas_2026-08-16.md` §4): *¿vale (LLT) en la clase que
el problema realmente obliga a atacar?* Decisión tomada: **si R1 fracasa se cierra
definitivamente**. Por eso este documento se escribe **antes** de correr nada y **no se
edita después de ver un número**. Etiquetas: **Probado / Medido / Cuenta / Abierto**.

⚠ **La regla que protege la decisión.** Un criterio mal diseñado cierra una rama viva —
pasó cuatro veces en este proyecto. Por eso todo el diseño lleva **dos controles**:
> **(V) control de verdad** — el instrumento debe reproducir un caso ya conocido;
> **(D) control de dientes** — un host que *debe* fallar tiene que fallar.
> **Si (V) o (D) no se cumplen, no se lee el criterio principal y no se cierra nada.**

---

## 1. La afirmación que R1 pone en juego

```
F(G) ≥ max(ω,α)                                    PROBADO (trivial)
⟹ WLOG hom(G) ≤ C·log₂n  — G es C-Ramsey           HIPÓTESIS GRATIS
(LLT) en la clase C-Ramsey  ⟹  F = n^{Ω(1)}         la apuesta de R1
```

**Lo que se mide** no es la implicación (eso es la prueba), sino su **premisa fáctica**:
¿el conteo de conjuntos regulares en hosts duros se comporta como en el host puro, o
colapsa? Si colapsa, (LLT) es **falsa** en la clase y R1 muere — junto con la familia
entera de rutas que comparten el cuello ((RAM)/P1-EQ, el teorema condicional de la v2,
T1-RLCD).

## 2. El observable

Para un host `G` (fijo, `m` vértices) y un tamaño `y`:

```
N_y(G)      = #{S ⊆ V, |S| = y : G[S] es regular}        EXACTO, por enumeración completa
N_y^pred(G) = C(m,y) · P_LLT(G,y)                         la predicción de CLT local
ϱ(G,y)      = [N_y/N_y^pred](G)  ÷  [N_y/N_y^pred](gnp)   ← EL OBSERVABLE
```

`ϱ` está **normalizado por `gnp` a igual `(m,y)`**. Eso cancela toda constante de
modelado que dependa sólo de `y`, que es justo donde una predicción aproximada podría
mentir. Lo que queda medido es exactamente lo que (LLT) afirma: **el host duro cuenta
como el puro, salvo constante**.

**Dos predicciones, y se reportan las dos** (si discrepan, manda la segunda):

```
(P-int)  intercambiable:  P = 2^{[y par]} (2π(σ²−ρ))^{-(y-1)/2} y^{-1/2}
         con σ², ρ EXACTOS del host (no la aproximación q(1−q)·codeg)
(P-perf) consciente del perfil: E_S[ Σ_r Π_{v∈S} N(r ; μ_v, σ_v²) ] , μ_v y σ_v²
         calculados de los grados REALES del host  ⟸ la correcta si el host es heterogéneo
```

⚠ **Por qué (P-perf) importa**: aplicar la fórmula intercambiable a un host heterogéneo
la hace fallar **por la razón equivocada** (estructura de medias, no retículo). Sin esta
separación, un host tipo AKS "fracasaría" sin que (LLT) tenga nada que ver.

## 3. Los hosts

```
gnp        G(m,½)                                        referencia y normalizador
gnp'       G(m,½), otra semilla                          ← CONTROL DE VERDAD (V)
aks        p_i = ¼ + i/(2m)                              el perfil extremal de AKS
logi       p_i = logística centrada, rango [0,15 , 0,85] el género del perfil de D–M
spike      p_uv = ½ + η·v_u v_w , v = ±1, η = 0,15       el spike difuso que rompió Rama D
twin       gnp + Θ(m^{1/2}) casi-gemelos plantados       el adversario de (H1)
2cliques   K_{m/2} ⊍ K_{m/2}                             ← CONTROL DE DIENTES (D)
```

Cada host se **certifica C-Ramsey o no** midiendo `ω` y `α` **exactos** (CP-SAT):
`hom(G) ≤ 2,5·log₂m` ⟹ dentro de la clase. `2cliques` debe salir **fuera** (hom = m/2),
y eso es parte del control (D): un host degenerado que además es no-C-Ramsey muestra que
la hipótesis del §1 **excluye** algo.

## 4. Los criterios, fijados

**(V) Control de verdad.** `ϱ(gnp', y)` debe caer en `[0,7 , 1,4]` para todo `y` de la
franja. Esa banda define además el **ruido** del instrumento. Si `gnp'` se sale, el
script está mal y **no se lee nada**.

**(D) Control de dientes.** `2cliques` debe dar `|log ϱ| ≥ 2` en al menos la mitad de la
franja. Si no, el observable no tiene poder de resolución y **no se lee nada**.

**(P) Criterio principal — el que decide R1.** Para cada host certificado C-Ramsey
(`aks`, `logi`, `spike`, `twin`), ajustar la pendiente `s = d(log ϱ)/dy` sobre la franja
`y ∈ {4,…,9}`, en `m ∈ {24, 28, 32, 36, 40}`:

```
PASA           s ∈ [−0,15 , +0,15]  en TODOS los hosts C-Ramsey, y en todos los m
               ⟹ (LLT) se sostiene en la clase dura: R1 sigue viva y se pasa a la prueba
MUERE R1       s ≤ −0,30 en algún host C-Ramsey, CONSISTENTE en al menos 3 valores de m
               ⟹ el conteo colapsa geométricamente en y donde el puro no: (LLT) es falsa
               en la clase ⟹ se cierra R1 y toda la familia que comparte el cuello
ZONA GRIS      s ∈ (−0,30 , −0,15)  ⟹ NO concluye. Se amplía m y/o y ANTES de decidir.
               No se cierra nada desde la zona gris.
```

⚠ **La pendiente, no el nivel.** (LLT) pide `ϱ = Ω(1)`, no `ϱ ≈ 1`: una constante
multiplicativa no la refuta. Por eso el criterio es sobre `s` y el nivel es diagnóstico.

⚠ **El signo importa.** `s > 0` (el host duro cuenta MÁS que el puro) no refuta nada:
más conjuntos regulares es mejor para #82. Sólo el colapso mata.

## 5. Qué NO se puede leer de esta medición

- **Nada asintótico**: `m ≤ 40` y `y ≤ 9`. Se mide una **pendiente en la franja
  enumerable**, y por eso el criterio de muerte exige consistencia en `m`.
- **Nada sobre la prueba**: que `ϱ` sea plano no prueba (LLT); dice que no es falsa donde
  se puede mirar, y habilita el trabajo de prueba (KSSS / Kwan–Sauermann).
- **Nada sobre hosts fuera de la lista**: un adversario nuevo dentro de la clase C-Ramsey
  puede romperla. Eso es la etapa G3 (búsqueda adversarial con `hom` certificado),
  posterior, y con criterio propio.

## 5bis. Addendum del instrumento — escrito DESPUÉS de la primera corrida

⚠ **Se registra que esto se agregó después de ver números, y qué se cambió y qué no.**

**Lo que pasó**: con **un solo sorteo por familia**, el control (V) se salió en **una**
celda (`m=28, y=9`: `gnp' = 0,677` contra la banda `[0,7 , 1,4]`). Causa diagnosticada:
fluctuación **host-a-host** en celdas de conteo chico, no error del script.

**Lo que se cambió**: el instrumento, no el criterio.

```
antes    1 grafo por familia            ϱ = [N/Npred](host) / [N/Npred](gnp)
ahora    8 grafos independientes        ϱ = [ΣN/ΣNpred](familia) / [ΣN/ΣNpred](gnp)
         (las familias deterministas —2cliques, umbral— siguen con 1)
         + se reporta el cv entre sorteos, que ES el ruido del instrumento
```

**Lo que NO se cambió**: las bandas de (V) y (D), y **el umbral de muerte de (P)
(`s ≤ −0,30`, consistente en ≥ 3 valores de `m`)**. Relajar un umbral después de ver un
número sería exactamente la falla que este documento existe para evitar.

**Y un hueco propio del diseño original, corregido**: el control (D) usaba sólo
`2cliques`, que se desvía **hacia arriba**. Eso prueba resolución hacia arriba y **no
hacia abajo**, que es la dirección que mata. Se agregan dos controles hacia abajo:
`umbral` (vecindades anidadas) y `cascada` (gradiente fuerte de densidad).
⚠ **Los dos también se desviaron hacia ARRIBA** — y eso es un hallazgo, no un fallo:
suprimir conjuntos regulares exige suprimir cliques e independientes, que es
precisamente lo que la hipótesis C-Ramsey pide. El control de dientes hacia abajo que
sí sirve es **G3** (§5ter): el recocido libre.

## 5ter. G3 — búsqueda adversarial dentro de la clase

G3 **no decide sola y no tiene criterio de muerte propio**: produce el peor host que
encuentre y ese host se juzga con el criterio (P), como cualquier otro.

```
minimizar  L(G) = promedio_y log(N_y/N_y^pred),  y ∈ {6,7,8}
sujeto a   hom(G) ≤ 2,5·log₂m   (penalizado con cotas inferiores heurísticas de ω y α;
                                 el ganador se CERTIFICA con CP-SAT, que es lo único que vale)

CONTROL DE PODER  el mismo recocido SIN la restricción debe alcanzar log ϱ ≤ −1,5.
                  Si no lo logra, la búsqueda no tiene poder y G3 no se lee.
                  ⟹ este control es además el control de dientes HACIA ABAJO.
```

## 6. Orden de ejecución

```
1. validar el contador exhaustivo contra fuerza bruta independiente   (m pequeño)
2. certificar hom = max(ω,α) EXACTO en los siete hosts                 (CP-SAT)
3. (V) y (D)                                     ← si fallan, se detiene todo acá
4. (P) sobre los hosts C-Ramsey
5. veredicto, y se escribe ANTES de mirar si gusta o no
```
