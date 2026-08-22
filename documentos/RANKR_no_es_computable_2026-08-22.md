# ⚠⚠ (RANK-R) no es alcanzable por cómputo certificado: la certificación de clase explota entre `m = 256` y `m = 512`

> **Qué es esto.** El ítem `[VM-5]` —el adversario que minimiza `rank_{F₂}` con `hom`
> certificado— es el experimento más decisivo que teníamos: decide si `(LOW-W)` a `j=3` vive
> o muere. El hallazgo del 22/08 (certificar clase en modo **decisión** en vez de maximizar)
> bajó `m = 256` de cinco días de cola de VM a 6 segundos, y abrió la pregunta de si el
> bucle entero se volvía local. **Medido: no, y por un margen enorme.**
>
> Etiquetas: **Medido (CP-SAT, 8 workers, límite 1800 s) / la extrapolación a la VM: cuenta
> aritmética, declarada como tal.**

---

## 1. El dato

```
m = 256   cap = 20,00   k = 21   clique y alpha: UNSAT en ~5 s cada uno
m = 512   cap = 22,50   k = 23   clique: TIMEOUT a 1800 s
```

Un salto de **5 s a más de 1800 s al doblar `m`**. No es sorprendente en retrospectiva
—decidir «¿hay un clique de 23?» en un `G(512, ½)` es una instancia dura clásica de
max-clique— pero **contradice la extrapolación optimista** que el hallazgo de la mañana
invitaba a hacer.

## 2. El presupuesto, con el número

El bucle adversarial necesita la certificación **dentro** del recocido, cientos de veces:

```
                       por certificacion    300 llamadas
local (8 workers)            ~1800 s           150 h
erdos2 (80 cores)            ~ 180 s            15 h     (extrapolando lineal en cores)
credito de la VM: ~23 h/mes  =>  UNA corrida a m = 512 consume 2/3 del mes
m = 1024                     no entra en ningun presupuesto
```

## 3. ⚠ Y lo que eso significa para `(RANK-R)`, que es lo grave

El cruce del simpléctico está en **`m ≈ 512`** (`R1_simplectico_2026-08-22.md` §4): por
debajo, rango mínimo y `C`-Ramsey son compatibles, así que **ningún dato a `m ≤ 256`
distingue los dos modelos**. Y la certificación explota exactamente ahí.

> **⟹ el experimento que decidiría `(RANK-R)` cae justo en el tamaño donde la herramienta
> deja de funcionar.** No es una limitación de la máquina: es que el `m` donde la pregunta se
> vuelve legible es el `m` donde certificar `hom` deja de ser tratable.

Es la misma pared que apareció tres veces hoy —el corpus vive en el régimen equivocado— pero
esta vez con el diagnóstico preciso de dónde está y por qué.

## 4. Lo que queda

- `(RANK-R)` sigue como **problema abierto en el §12 del paper**, que es donde ya está, y con
  la salvedad del cruce en `m ≈ 512` ya escrita.
- Si alguna vez se quiere decidir, hace falta **otra cosa que CP-SAT** para certificar `hom`
  a `m ≥ 512`: cotas espectrales certificadas, o una relajación con certificado (Lovász
  theta), o restringir a familias donde `α` sea calculable en forma cerrada — como el propio
  simpléctico, que es por lo que sirvió.
- ⟹ el ítem `[VM-5]` se **reclasifica**: no es «correr cuando vuelva la VM», es «hace falta
  un instrumento nuevo».

## 5. Código

```
codigo/decision_m1024.py    (T-1)..(T-3): el barrido, con el limite de 1800 s declarado.
```
