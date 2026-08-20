# GATE del paper A (workflow, 21 agentes): 13 graves/bloqueantes, TODOS confirmados, TODOS dispuestos

> **Qué es esto.** El gate adversarial por workflow sobre los 8 enunciados del paper A
> (8 referees hostiles con código + verificadores escépticos independientes por hallazgo
> grave, default refutar). Resultado: **2 bloqueantes y 11 graves, los 13 confirmados por
> los escépticos** — ninguno refutado — más ~20 menores. Todo dispuesto el mismo día.
> JSON completo: `codigo/resultados_funsearch/gate_paperA_2026-08-20.json`.

---

## 1. Los que cambiaron enunciados (dispuestos)

```
BLOQUEANTE  S1  la hipótesis del paso (ρ,θ) era VACUA sin uniformidad (H = un vértice da
                pendiente arbitraria; la Prop literal probaría f ≥ n^{γ−ε}, contra el
                techo √n). FIX: constantes UNIFORMES en Prop 1' y en la Proposición de
                nota_reduccion; propagado a CLAUDE/MAPA.
BLOQUEANTE  S6  el «Teorema» del paso suave no entrega O(σ√log m): dos términos Θ(σ√m)
                sin acotar ((X𝟙)_u en la conversión banda→g; el rango de f_u(B) que SEL
                no toca). FIX: DEGRADADO A ESQUEMA con las dos reparaciones identificadas
                (ajuste aditivo ⟹ X𝟙=0; deslocalización de sumas parciales).
GRAVE  S1/S2   «techo demostrado» era etiqueta superior al estado: r ≤ 2^{−1+1/(2γ)} es
                CONDICIONAL a γ (Medido); γ=½ ⟹ SIN techo; γ<2/3 AFLOJA el techo.
                FIX: fórmula condicional en las dos notas del 07/08 + CLAUDE/MAPA.
GRAVE  S2      «r > ½ ⟹ #82 resuelto» requiere el endgame γ>0 como SEGUNDA hipótesis
                (sin él: c·log n). FIX: el corolario reescrito con las dos hipótesis; la
                reducción re-descripta como «paso uniforme + #82 restringido a spread ≤ 1».
GRAVE  S2      el soporte de γ = 2/3 no alcanza el cuantificador: caso duro certificado
                sólo m ≤ 28 con F = ⌊m/2⌋ (pendiente 1,0 — no separa exponentes); serie
                adversarial de TRES puntos (m=32 existía y no estaba citado) con pendiente
                0,536 ≈ √m; «certificados hasta m=48» era sólo el régimen fácil d=2.
                FIX: salvedad completa en teorema_pendiente.
GRAVE  S3      «el azar da pendiente EXACTAMENTE 1» tenía sólo la cota superior; la
                inferior es falsa por host (outliers). FIX: θ ≤ ρ + o(1); exacto sólo en
                perfiles suaves.
GRAVE  S4      «ninguna selección LINEAL» sobredeclarado: lo derivado cubre lo afín EN EL
                GRADO (contraejemplo del gate: x_v lineal en la assortatividad g_v
                comprime +0,30 — pero g_v es información cuadrática del grafo: refuerza
                la tesis, corrige la frase). FIX en retencion_paso §3.
GRAVE  S5      el Lema SEL era falso para σ < 1 (X=0 ⟹ D=0 exige masa exacta imposible)
                y usaba |X_uv| ≤ 1 sin declarar. FIX: D = C₀·max(σ,1)·√log m + hipótesis
                explícita.
GRAVE  S6      «p → 2 con margen (y > 2 eligiendo ρ)»: FALSO — p = (a+2b)/(a+b) < 2
                estricto. FIX: p < 2, se alcanza 2 sólo en ρ→1; el proxy 2,46 rinde MÁS
                que banda+SEL (explota otra cosa).
GRAVE  S7      la fila gnp NO es diente del mecanismo banda (ancho real 0,292·s; el 0,496
                es fluctuación residual, coincidencia numérica) y el factor β del lado v
                sólo está verificado en kernels aditivos. FIX en seleccion_cuadratica §1.
GRAVE  S8 (×2) el «techo DM 0,707» de la tabla estaba RETIRADO desde el 07/08 (los datos
                0,750 lo violaban sin que nadie lo note) y la corrección nunca llegó al
                título/§3/§5 de la propia nota que la contiene. FIX: título y las tres
                líneas corregidas; prints del código corregidos; la tensión ¾ (aritmética
                del borrado) vs 2^{−1/2} (triple coincidencia) declarada como abierto.
```

## 2. Menores dispuestos (selección)

`m=32` corrió 300 pasos (serie no homogénea — declarado) · el «650 totales» tiene el
prefijo `250+` hardcodeado (declarado; procedencia no verificable) · semilla ÚNICA por
tamaño (declarado — el defecto que `R1_B_adversario_propio` ya catalogó) · «cuatro
derivaciones de `2^{−1/2}`» → tres (la cuarta retirada; corregido en `teorema_pendiente`
§4) · numeración «Proposición 1» → 1′ · la banda p=2 para graphons ya estaba probada en
`teorema_pendiente` §3.1 y las notas del 20/08 la re-derivaron sin citar (anotado en ambas).

## 3. Lo que el gate DEJÓ EN PIE (y verificó por su cuenta)

La estructura lógica de la reducción bifase (la composición sobre grafos intermedios es
válida con la cuantificación uniforme; verificada numéricamente por el referee:
`n·ρ^k = n^{1−1/p}` exacto, `p(0,70) = 1,943` ⟹ exponente `0,324`, techo `0,841` con
`γ=2/3`, umbral `r > ½ ⟺ p > 1`) · el Lema SEL con el enunciado corregido («sí merece su
etiqueta») · la aritmética del borrado en `2com` · la identidad del tilt · la serie
adversarial como cota superior del mínimo con criterios prefijados · `c = 1,4` reproducido.

## 4. La foto para el paper A después del gate

```
Teorema 1 (reducción bifase, cuantificada uniforme, DOS hipótesis)   PROBADO — el núcleo
Teorema 2 (techo condicional r ≤ 2^{−1+1/(2γ)})                      PROBADO como implicación
Prop 3 (azar ≤ umbral; afín-en-grado se cancela)                      PROBADO (alcance fino)
Teorema graphon (banda p=2 Lipschitz + F ≥ m^{1/2−o(1)} por tipos)   §3 de teorema_pendiente:
                                                                      Lema 2 probado; Teorema 3
                                                                      en ESBOZO (falta el 2º
                                                                      momento inhomogéneo)
Lema SEL (corregido)                                                  PROBADO módulo clásicos
paso suave no-graphon                                                 ESQUEMA — NO entra como
                                                                      teorema salvo reparación
evidencia adversarial                                                 Medido, con TODAS las
                                                                      salvedades del gate
γ = 2/3 del endgame                                                   Medido DÉBIL — el paper
                                                                      debe presentar γ como
                                                                      parámetro, no como 2/3
```
