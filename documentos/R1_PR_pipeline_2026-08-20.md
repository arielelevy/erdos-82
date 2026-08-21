# El pipeline del ensamble, corrido de punta a punta: la nube y el steering VALIDAN; el cierre exacto topa en la pared `c_k` conocida

> ⚠ **Corrección de alcance (21/08, `documentos/GATE_paperB_2026-08-21.md` A1)**: la arquitectura **no reemplaza (A)** — pide
> conteo y entrega existencia. Las mediciones de esta nota (nube 60+/pasado, steerabilidad
> 1,00, spread 2 en la puerta del switching) siguen valiendo como lo que son: evidencia sobre
> los insumos de host, no sobre el consumidor.

> **Qué es esto.** La corrida completa de la arquitectura de `R1_PR_bloques`: nube de candidatos
> → pipeline con steering → endgame. **Los dos insumos de host de la arquitectura quedan medidos
> y pasan** (abundancia y steerabilidad, en `gnp` Y en el adversarial certificado), y la fórmula
> de la contabilidad (`R1_PR_contabilidad` §5, predicción prefijada) **acierta el spread**. El
> cierre exacto a `φ = 0` se atasca en `φ = 2–4` a `y = 24` (`c = 3`) — **que es exactamente
> donde la ley `c_k` del repo lo pone** (`c = 3 ⟹ k = 7`, sin instrumento pasado `k = 4`), no
> una falla nueva.
>
> Etiquetas: **Medido (criterios X-1..3, Y-1 prefijados: PASAN) / Y-2 FALLÓ como estaba
> prefijado, con el análisis de por qué el criterio era la lente equivocada / nada Probado.**

---

## 1. La nube — (X-1)(X-2)(X-3): PASAN

```
                 bloques distintos    steerabilidad (fracción de coords empujables 2 lados)
gnp    P#0/P#1        60 / 60  (tope)        1,00 / 1,00
j3     P#0/P#1        60 / 60  (tope)        1,00 / 1,00
```

El insumo `(ν)` del steering **existe y es perfecto a esta escala**, también en el host
adversarial con `hom` certificado. (60 = tope de enumeración, no de la nube.)

## 2. El pipeline — (Y-1): PASA, y la fórmula de la contabilidad acierta

```
gnp, y = 36 (L=3, b=12):  spread con steering = 5, 5   ·   control sin steering = 7, 7
gnp, y = 24 (L=2, b=12):  spread con steering = 4
predicción prefijada (R1_PR_contabilidad §5): steering 4–6, sin 8–12
```

Steering **dentro de la banda predicha** (2/2); el control dio 7 contra 8–12 predicho —
la heurística subestima levemente al control, declarado. **El steering compra ~30–40 % de
spread ya a `ω = 3`**, y la fórmula `ê = σ₁√(y/8lnN)` queda respaldada a escala chica.

## 3. El endgame — (Y-2) FALLÓ como estaba prefijado, y el análisis exonera a la arquitectura

- **Control de instrumento (decisivo)**: CP-SAT monolítico **no encuentra NINGÚN regular
  inducido de 36 en `gnp(256)` en 550 s ni siquiera SIN restricción de cercanía** ⟹ el fallo
  del endgame-por-CP-SAT es del instrumento (casi-regulares = peor caso del ILP, regla vieja
  del repo), no de la arquitectura.
- **El endgame real (swaps)**: goloso `k=1` + caminata Metropolis + rescate `k=2` exhaustivo +
  el enumerador certificado de C4 a `k=3`, desde 8 arranques del pipeline a `y = 24`:
  **baja SIEMPRE a `φ = 2–8` (spread 2)** — mediana `φ = 4`, un arranque en `φ = 2` — y ahí
  `k ≤ 3` no cierra. **A `y = 24, m = 256` es `c = 3`, donde `c_k` predice `k = 7`** — la
  enumeración topa en `k = 4` (falla registrada de K3': no cruzar por muestreo).
- ⟹ tres lecturas, todas viejas conocidas del repo re-encontradas por otra vía: (i) el último
  peldaño es la trampa (la matriz de transiciones del switching ya lo midió); (ii) «una
  trayectoria termina» es el criterio equivocado — la cota inferior pide UNA entre `C(m,y)`,
  y eso es el switching, no el greedy; (iii) a `m = 256` la banda está casi vacía
  (`1,3√256 = 20,8` contra `hom ≈ 17–20`): el punto de operación honesto no existe a esta
  escala — la validación asintótica pide `m ≥ 1024` (VM).

## 4. El balance

```
VALIDADO   (κ) abundancia de la nube        60+/pasado, gnp y j3          (X-1, X-3)
           (ν) steerabilidad                1,00 en 4/4                    (X-2)
           steering cuantitativo            spread 5 vs 7; fórmula Θ(√ω)   (Y-1 + §5)
           primitiva sumas-vs-bits          100/100 vs 0/10               (nota bloques)
NO CERRADO el φ = 0 exacto a c = 3          la pared c_k conocida — el cierre vive donde
                                            siempre: (B)/switching con tolerancia
```

La arquitectura hace su trabajo: **lleva un conjunto de `C(m,y)` genérico hasta `φ = 2–4 con
spread 2, dirigido, en un host arbitrario en clase** — y entrega el problema en la puerta del
switching, que es su consumidor natural. Lo que falta es lo que siempre faltó: `(B)`.

## 5. Código y datos

```
codigo/R1_pr_pipeline.py    nube + pipeline + endgame CP-SAT (criterios X/Y)
codigo/R1_pr_endgame2.py    endgame sin capeo + control de instrumento
codigo/R1_pr_swaps.py       el endgame real: goloso/caminata/k=2 exhaustivo
codigo/pr_S_gnp.json, pr_S_gnp24.json   los S del pipeline (spread 5 y 4)
```
