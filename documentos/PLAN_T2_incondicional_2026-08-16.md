# Plan: lo que falta para **T2 incondicional** — la vara y los tres mecánicos

**2026-08-16 (cierre de jornada).** Plan de trabajo para las dos cosas que quedan entre el
resultado actual y `f_𝒞(n) ≥ 0,5224·log₂n` **sin hipótesis**. Estado global:
`estado_2026-08-09.md`. Ruta general: `ruta_incondicional_2026-08-16.md`.

---

## 0. Por qué esto y no otra cosa

Con el ítem (a) cerrado hoy —(H2) la entrega el corte por construcción— **el inventario de
lo que falta cabe en dos bloques**:

```
BLOQUE A   la vara            Medido, no Probado      ← el único ingrediente empírico
BLOQUE B   tres mecánicos     anti-gemelos · DIC-B3.1 · nota de re-entrada
```

Si los dos cierran: **`f(n) ≥ 0,5224·log₂n` incondicional**, contra el piso heredado
`0,5193`. Excedente `+0,0031`, chico pero **incondicional y no-Ramsey** — que es el punto
del aparato entero. Nada más en la cadena está abierto.

⚠ **Y hay una asimetría que ordena el plan**: el Bloque B **no pide ideas nuevas** (los tres
tienen el arreglo identificado y sólo falta escribirlo con sus constantes), mientras que el
Bloque A **puede fallar**. Por eso B va primero: es barato, es seguro, y deja el resultado
en su mejor forma posible aunque A no cierre.

---

## BLOQUE B — ✔✔ **CERRADO el 16/08** (`BLOQUE_B_cerrado_2026-08-16.md`)

> **B.1** anti-gemelos: **nada que bancar** — no violan (H1), que es unilateral; el chequeo
> de consumidores pasa y la rama quedó escrita. **B.2** `|B_R−B_B| ≤ 2g·L_f`: **PROBADA sin
> hipótesis sobre los colores** —vale en el peor reparto posible, margen `31,6×`— y eso
> identifica el "32× medido" como esta cuenta. **B.3** re-entrada: presupuesto `0,187`
> bits/vértice, y el peel reparado entra en `o(1)` por vértice; **AKS no se re-paga por
> escala** (si lo hiciera serían `1,27·10³·log₂n` bits, fatal).
>
> ⟹ **T2 queda condicional a UNA sola cosa: la vara.**

## BLOQUE B — los tres mecánicos (sin ideas nuevas)

### B.1 Anti-gemelos — *el arreglo ya existe, falta subirlo al enunciado*

**El problema** (`DIC_B1B2` §6): los anti-gemelos (`w̃ ≈ −1`) están **en clase**, tienen
ventana perfecta y `both → 0` ⟹ son **imbancables**. El banco no los cubre.

**El arreglo, ya identificado**: pedir el gap de **un solo lado** (`1 + w_v ≥ 0` vale
siempre para `z` normalizado). Y **ya está incorporado en la definición** — `DEF_host` (H1)
dice textual *"de un solo lado"*.

**El trabajo**: subirlo del nivel de convención de la Definición al **enunciado del
teorema**, y verificar que ningún consumidor de (H1) usa la versión de dos lados.

```
esfuerzo    media jornada
criterio    grep de todos los consumidores de (H1); cada uno declara qué lado usa
riesgo      BAJO — si algún consumidor pide dos lados, el anti-gemelo vuelve
```

### B.2 La hipótesis `|B_R − B_B| ≤ 2g·L_f` de DIC-B3.1

**El problema**: DIC-B3.1 está **Probado**, pero bajo esa hipótesis, que hoy figura como
supuesto de contabilidad. Margen medido: **32×**. Falta además el encogimiento por `η`
(`∂ℛ`, no `ℛ_*`).

**El trabajo**: o bien **probar** la hipótesis desde la construcción del banco (el reparto
de colores no es adversarial: lo produce el propio peel), o bien **enunciarla** como
condición del lema y verificar que el uso la satisface con el `32×`.

```
esfuerzo    una jornada
criterio    prefijado — el reparto que produce el peel debe cumplir |B_R−B_B| ≤ 2g·L_f
            en TODAS las escalas, no sólo en promedio. Medirlo sobre el peel simulado.
riesgo      BAJO-MEDIO — el margen 32× es cómodo, pero es un máximo sobre escalas
```

### B.3 La nota de re-entrada (1 página)

**El problema** (`DIC_B1B2` §4): la escala `i+1` necesita normalización y (F-recentrado)
sobre `G[T]`. El costo de re-normalizar es **una constante de bits por escala** (la `γ` de
AKS) y lo amortiza `b = ω(1)` en (b1).

**El trabajo**: escribir la página que (i) fija ese costo con el `γ(ε,½)` ya calculado
—`log₂(1/γ) = 1,2–5,9·10⁴`, ver `DEF_host` (P2)— y (ii) verifica que **F.4 corre por-host
sin consumir nada del padre**.

```
esfuerzo    una jornada
criterio    el costo por escala × #escalas debe quedar en o(log n).
            Con σ = 0,0318 y O(log n) escalas: verificar que γ constante alcanza.
riesgo      BAJO — pero ⚠ toca el n₀, que ya tiene DOS generadores (layer-cake y AKS)
```

⟹ **Bloque B: ~2,5 jornadas, riesgo bajo, sin ideas nuevas.** Al terminarlo, T2 queda
condicional **sólo a la vara**.

---

## BLOQUE A — la vara: de *Medido* a *Probado*

### Lo que ya está resuelto (hoy)

```
el objeto        una SUMA DE CARÁCTER: la paridad (−1)^{α−a₁+d₁} sobre un ensemble
                 con ventana de grados. No es cancelación genérica.
el enunciado     localizado: basta ϱ_eff(w) ≤ 0,91 en la franja media
los extremos     REGALABLES gratis (Λ_w ≤ 1 probado + C(k,w) exponencialmente chico)
la alarma        tasa → 1 está confinada a w = 0,1 — o sea a la zona regalable
la tendencia     en los w medios es NEGATIVA (k = 3..7, dos hosts, pendientes que
                 coinciden a dos cifras)
```

### A.1 La corrida — ⚠ **RECORTADA el 16/08 al cerrar la línea**

> Con la línea cerrada, esta corrida ya no alimenta ninguna conclusión: entrega margen y
> robustez sobre notas ya escritas. Se **mataron los nueve procesos ** (los de
> , el más caro de ~29 h) y quedan **siete ** — en ,
>  y — con los 16 cores para ellos solos. Dan lo mismo con menos presupuesto
> y terminan mucho antes. **Deallocar la VM al terminar.**

### A.1 Terminar la corrida en curso *(estado original del plan)*

16 procesos: `k = 5,6,7` en `titan`/`bestia` y **`k = 8,9`** — el rango que nunca se había
medido porque el diccionario de presupuestos **no tenía entradas por encima de `k=7`**.

```
entrega     (i) las celdas noresu resueltas ⟹ margen 0,79 % → ~10,8 % (T1)
            (ii) la tabla de tendencia de 5 puntos a 7
criterio    PREFIJADO: si la pendiente en los w medios sigue negativa a k = 8,9,
            la presunción se refuerza; si se da vuelta, A.2 pasa a ser urgente
            y hay que reconsiderar el Plan B.
costo       ya pagado (VM corriendo); deallocar al terminar
```

### A.2 La DFT a `w ≥ 2` — **primero pinchar la semántica de `σ`**

⚠ **No se puede escribir a ciegas.** La DFT implementa `w=1` como `fD^{k−1}` con el vértice
1 separado, y el signo `(−1)^{α−a₁+d₁}` involucra **sólo** al vértice 1. Para `|J₀| = 2` el
producto pasa a `fD^{k−2}`, pero **no está escrito si el signo se vuelve
`(−1)^{α−a₁−a₂+d₁+d₂}` o queda igual** — y eso decide el número.

**Paso 1 (bloqueante)** — ✔ **RESUELTO el 16/08** (`vara_es_Hw_2026-08-16.md`). Estaba
escrito: **Corolario TD-F′** (`TD_reparacion` §3, Probado 0/4348).
```
J' := J₀        si w es PAR
J' := J₀∪{a}    si w es IMPAR
T(J₀,τ) = Σ_{F⊇J₀} η_F · Π_{u∈F∖J₀} χ_{J'}(u) ,   χ_{J'}(u) = (−1)^{|N(u)∩J'|}
η_F = Σ_{π∈Π(F)}(−1)^{wπ_a+⟨τ,π⟩} ∈ {0,±1,±2}
```
⚠ Y la asimetría par/impar es **estructural**: para `w` par el vértice `a` **no entra**, así
que `w = 2` es **más simple** que `w = 1`, no más complicado. **El paso 2 (matching contra
el exacto) ya no hace falta**: la derivación fija el signo.

**Paso 2**: si la derivación no lo fija, **determinarlo por matching**: extender la
enumeración **exacta** a `w=2` (factible hasta `k ≈ 6`) y probar ambos candidatos de signo;
el que reproduzca el exacto es el correcto. **Es el método que el repo ya usa para validar
ports (`pyrandom`, tolerancia 0).**

**Paso 2bis (NUEVO, bloqueante)** — ⚠ al especializar TD-F′ a `w = 2` sale que el twist
individual sobre los vértices del resto **desaparece** (no hay `a` en `J'` para `w` par),
lo que predice **menos** cancelación en `w` par — y el perfil medido no muestra ninguna
alternancia par/impar. **Sin resolver**: ver `vara_w2_tension_2026-08-16.md`. Protocolo
obligatorio antes de correr: extender la enumeración **exacta** a `w=2` (factible hasta
`k ≈ 6`) y exigir que la DFT la reproduzca **a 6 dígitos**, igual que el control
`m1 = dft` que ya existe para `w = 1`.

**Paso 3**: correr la DFT extendida a `k = 24..80` en los `w` medios.

```
esfuerzo    2–3 jornadas (paso 1 puede ser 1 hora si está escrito, o 1 día si no)
criterio    PREFIJADO, antes de correr: ϱ_eff(w = k/2) a k = 80 debe quedar ≤ 0,91.
            Si queda por encima, la vara es FALSA asintóticamente y se activa el Plan B.
riesgo      ALTO — es el único punto del plan que puede dar un resultado negativo duro
```

### A.3 La prueba — ★ **no es matemática nueva: es `(H_w-cond)`**

`TD_reparacion` §3, justo después del corolario, identifica el objeto: *"la 'cancelación de
signos sobre cores' **no es un objeto nuevo**: es la no-alineación entre la familia de cores
compatibles y un XOR de `≤ y+1` filas"* — o sea **la familia (H_w)**. Y trae el baseline
Probado: con la familia **libre**, `T` es un Krawtchouk y
`|T|/C(|Ω|,k−w) = |1−2N/|Ω||^{k−w}`, exactamente de la forma `ϱ^{k−w}` con `ϱ` el desbalance
del carácter. La familia real está restringida por la ventana de grados, y **la desviación
respecto de ese baseline es (H_w)**.

⟹ **la vara y `(H_w-cond)` son el MISMO frente**, y ahí ya hay medio camino:

```
(H_w) EN MEDIA          PROBADA INCONDICIONAL                    plan_5it §20
(H_w-cond)              falta sólo la PRUEBA — "la clausura
                        localizada en UNA condición"             plan_5it §14
(H_w-cond, rebanado)    PROBADO módulo el colapso β_w ≤ β₂^{w/2} TRANS_rebanado
```

```
esfuerzo    el frente, pero con la versión EN MEDIA ya probada
riesgo      ALTO — pero cualquier avance en (H_w-cond) ES avance en la vara
```

⚠ **Y hay que unificarlos en el manuscrito**: hoy figuran como dos pendientes separados —la
vara en §3.7 y `(H_w-cond)` en el árbol de (EB-cond)—, y **duplicar un pendiente hace
parecer que falta el doble de lo que falta**.

---

## ⚠ ¿Cuánto de esto depende de la VM? — **casi nada, y eso cambia el orden mental**

Medido el 2026-08-16, no estimado:

```
BLOQUE B (los tres mecánicos)   NO depende de la VM
                                escritura + un grep + una simulación chica del peel

A.1 (perfiles Λ_w a k = 5..9)   SÍ — pero ya está corriendo y ya está pagado.
                                Mejora el margen (0,79 % → ~10,8 %) y extiende la
                                tendencia empírica, pero NO DECIDE NADA.

A.2 (la DFT a w ≥ 2)            NO — corre LOCAL en 78 s.
                                Verificado: control k = 8/12/16 más la serie hasta
                                k = 80, y reproduce el log guardado dígito por dígito
                                (0,8618 · 0,8773 · 0,8892 · 0,9066 · 0,9187 · 0,9316 ·
                                0,9453), lo que de paso confirma que el log no estaba
                                viciado.

A.3 (la prueba)                 NO — no es cómputo
```

⟹ **el camino crítico no está limitado por cómputo: está limitado por entendimiento.** El
paso bloqueante de todo el Bloque A es **pinchar la semántica de `σ` para `|J₀| = w`**, que
es leer una derivación, no correr nada. Una vez resuelto eso, **la medición que decide si
la vara es demostrable o falsa cuesta un minuto en la laptop**.

Y al revés: **la VM no está en el camino crítico.** Lo que hace es valioso —resolver las
celdas `noresu` y extender la tendencia— pero si mañana no estuviera, el plan avanza igual.

⚠ Eso también reordena la prioridad: se venía tratando la vara como *"el ítem que necesita
cómputo pesado"*, y **no es cierto**. Necesita una lectura.

## Orden, y por qué

```
1.  B.1 · B.2 · B.3     ~2,5 jornadas, riesgo bajo, en paralelo si hay manos
2.  A.1                 ya corriendo — leer resultado y deallocar
3.  A.2 paso 1          pinchar la semántica de σ (bloqueante, barato)
4.  A.2 pasos 2–3       la medición que DECIDE
5.  A.3                 la prueba, con la evidencia de 4 en la mano
```

**B primero** porque es barato y seguro: deja el resultado en su mejor forma —T2
condicional **sólo** a la vara— aunque A no cierre nunca. **A.2 antes que A.3** porque
medir es más barato que probar, y porque un resultado negativo en A.2 ahorra la prueba
entera.

## Criterios de corte, fijados ANTES (regla del repo)

```
A.1   pendiente en w medios a k = 8,9:  negativa ⟹ sigue; positiva ⟹ A.2 urgente
A.2   ϱ_eff(w = k/2) a k = 80:          ≤ 0,91 ⟹ A.3;  > 0,91 ⟹ Plan B
B.2   |B_R−B_B| ≤ 2g·L_f en TODAS las escalas del peel simulado, no en promedio
B.3   costo de re-normalización × #escalas = o(log n)
```

## Plan B — si la vara resulta falsa asintóticamente

**No es el final de la línea, y conviene tenerlo escrito antes de necesitarlo.** Ya pasó una
vez con P1: la vara **geométrica por vértice** murió en `k ≈ 80` y **P1-frac** —barra
**constante** sobre un **promedio**, con `E[s²] ~ k^{−1,8}`— prosperó para siempre. La
lección quedó formulada así: *"la cancelación es agregada, no par a par"*.

⟹ si la vara de (TD) cae, **la reformulación análoga es el camino**: pasar de una cota
sobre `ϱ` puntual a una cota sobre el **perfil `Λ_w` completo**, que es lo que el aparato
consume de verdad. El perfil medido —valles en los `w` medios, `1` en los extremos— **es**
la forma que habría que probar.

**Y si ni eso**: el manuscrito sale con la vara como **Medido**, que es lo que hace hoy, con
la evidencia del §3.7 y los márgenes en las dos unidades. **T1 y T2 siguen siendo
resultados**, sólo que condicionales a un ingrediente empírico declarado. Eso ya está
escrito y gateado.
