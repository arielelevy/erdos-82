# Los anti-gemelos: el hueco **no era de cobertura**, y mi corrección al plan estaba mal

**2026-08-16 (noche).** Cierre de B.1. Etiqueta: **resuelto por lectura de fuente**; la
matemática ya estaba hecha el 15/08. Scripts: `codigo/antigemelos_espejo.py` (queda como
respaldo, ver §4). Estado global: `estado_2026-08-09.md`.

---

## 1. La secuencia, incluida mi propia equivocación

```
el plan decía      B.1 es redacción: "el arreglo ya existe, falta subirlo
                   al enunciado", riesgo BAJO
yo corregí         "es inexacto: es un hueco de COBERTURA, riesgo MEDIO"
                   — porque medí both = −0,07 < 0 para anti-gemelos
la fuente dice     el plan tenía razón. Mi corrección estaba mal.
```

**Dónde me equivoqué**: verifiqué que el banco **no puede** bancar anti-gemelos (`both < 0`,
y `dicb_balance_corregido.py` hace `if both <= 0: return None`) y concluí que había un
hueco. **No verifiqué la pregunta previa: si hace falta bancarlos.** No hace falta.

## 2. Lo que la fuente ya tenía resuelto

`L22_ventana_2026-08-15.md` §129, corrección del gate del 15/08, textual:

> ⚠⚠ **El gap va de UN SOLO LADO.** Con `|w̄| ≤ 1−2ε₀` el enunciado es **falso** — los pares
> anti-gemelos (`w̄ ≈ −1`) existen, **están en clase** y son **imbancables**. Pero para `z`
> normalizado vale **`1 + w_v ≥ 0` siempre**, así que el producto `Π(1+w_v)` **no se
> descontrola por abajo**: alcanza con enunciar `w̄ ≤ 1−2ε₀` (no `|w̄|`) y hacer el paso
> sobre `Δ⁺`.

⟹ **los anti-gemelos están en clase y la cadena corre sobre ellos.** No violan (H1) —que es
de un solo lado, y así debe ser— así que **no hay nada que bancar**. Que sean "imbancables"
es irrelevante: nadie los va a bancar.

**Y el "imbancables" del §6 de `DIC_B1B2` es una advertencia de riesgo, no un pendiente**:
señala que *si* hicieran falta, no se podría. Al no hacer falta, se disuelve.

## 3. Lo que SÍ queda, y es chico

Un chequeo y una redacción:

**(a) Chequeo — ningún consumidor puede usar la forma de dos lados**, porque con `|w̄|` el
enunciado es **falso**, no sólo más fuerte. Hecho:

```
DEF_host (H1)      "de un solo lado"                        ✔ una sola dirección
L22_ventana §124   w̄ ≤ 1−2ε₀+o(1)                           ✔
L22_ventana §218   "(3) el w̄ ≤ 1−2ε₀"                       ✔
L22_ventana §243   "el paso (3) (w̄ ≤ 1−2ε₀)"                ✔
DIC_techo §100     excluye t ≥ 1−2ε₀                        ✔ sólo por arriba
```

**Ningún consumidor vivo usa `|w̄|`.** El chequeo pasa.

**(b) Redacción — la tercera rama de la tricotomía.** `DIC_B1B2` §7 lista como faltante
*"(iii) los anti-gemelos en la tricotomía"*, y eso sigue siendo cierto: la tricotomía tiene
(a) pocos gemelos, (b1) cluster grande, (b2) DIC-B4, y **no menciona** el caso `w̄ ≈ −1`.
La rama que falta es **trivial de contenido**:

> **(c) `w̄ ≤ −(1−2ε₀)` (anti-gemelos):** el par **no viola (H1)**, que es de un solo lado.
> El host está en clase y la cadena corre. **No hay bancado.** *(La legitimidad del gap
> unilateral es L2.2′: `1+w_v ≥ 0` siempre, y el paso va sobre `Δ⁺`.)*

⟹ **B.1 vuelve a ser lo que el plan decía: media jornada de redacción, riesgo bajo.**

## 4. El lema espejo — correcto, pero para un caso que no ocurre

En el camino derivé un **lema espejo de DIC-B4** para bancar anti-gemelos: el desacuerdo se
parte exacto igual que el acuerdo, `dis = |N(u)∩N̄(v)| + |N̄(u)∩N(v)|`, y sobre
`S := N(u)∩N̄(v)` el vértice `u` es **rojo**-completo y `v` es **azul**-completo ⟹ banco
**bicolor** sobre el mismo `S`, que es exactamente lo que DIC-B3.1 ya consume. La cota sale
**idéntica** a la de DIC-B4 por el mismo conteo (`|S|/m ≥ q⁻−2ε₀ = 0,342`, `0,774`
bits/vértice, `tasa +0,0981`).

**Es matemática correcta y no hace falta.** Queda archivada como respaldo por si algún
consumidor futuro sí necesitara bancar ese caso.

## 5. La lección, que es la misma de hoy pero al revés

Hoy anoté que *"esto es sólo escribirlo" resulta no serlo al ir a hacerlo*. **Acá pasó lo
contrario**: dije que no era redacción y sí lo era. En los dos casos el error fue el mismo:
**responder sobre el mecanismo sin verificar antes si el mecanismo se usa**. Medí `both < 0`
sin preguntar quién necesita `both` para anti-gemelos — nadie.
