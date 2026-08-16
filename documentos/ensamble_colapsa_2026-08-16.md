# El ensamble no necesita reparación: COLAPSA con E.2 en un solo enunciado — y las tres pruebas largas quedan en UNA

**2026-08-16.** El checklist tenía como ítem bloqueante *"escribir la reparación del
ensamble como tal"*. Al ir a escribirla, resulta que **no hay reparación que escribir**:
sin la expansión, el ensamble y E.2 son **el mismo objeto**. Etiquetas: **Probado
(el colapso, por definición) / Simplificación adoptada**. Estado global:
`estado_2026-08-09.md`.

## 1. Por qué eran dos, y por qué ahora son uno

**En la ruta vieja** el ensamble se expandía en una base de caracteres, y eso lo partía en
dos objetos que había que acotar por separado:

```
Avg_adm[dev²]        1 + Σ_{T≠∅} (λ_T/λ_∅)·corr_T        ← numerador: lo acotaba E.2
───────────── =   ───────────────────────────────
  Avg[dev²]          1 + Σ_{T≠∅} (λ_T/λ_∅)·bias_T        ← denominador: lo acotaba MX
```

**Sin expandir**, el mismo objeto es, por definición de promedio condicionado:

```
Avg_adm[dev²]        Avg[ω·dev²]
─────────────  =  ───────────────────
  Avg[dev²]        Avg[ω] · Avg[dev²]
```

⟹ **no hay numerador ni denominador**: hay un cociente. `corr_T`, `bias_T`, `λ_T`, `E_den`
y la serie en `n_c` **son todos artefactos de la expansión**. El objeto que queda es
exactamente el que `E2_acople` acota (Lema D + condicionar en el patrón + el input
espectral).

> **⟹ El "Teorema del ensamble" pasa a ser un corolario del Lema E.2-B**, no una prueba
> separada. No hay que reparar sus cotas: **esas cotas ya no existen**.

## 2. Consecuencias (tres, y las tres simplifican)

**(a) Las tres "pruebas largas irreducibles" quedan en UNA.** Eran S1.1, el ensamble y
E.2. E.2 bajó a media página con el Lema D; el ensamble **colapsa con E.2**; queda
**S1.1** (la ley de conservación de la ventana, con su doble conteo exacto).

**(b) Se cierra el ítem bloqueante del checklist** — no por escribirlo, sino porque
desaparece. Y con él el ítem A8 (*"decidir si el ensamble sigue siendo prueba larga"*):
**no lo es**.

**(c) La identidad del ensamble (la masa que se cancela algebraicamente) se conserva**
como lo que siempre fue: una identidad exacta, verificada a `1,8e−15`. Lo que se cae es la
maquinaria de acotación que colgaba de ella.

## 3. Lo que hay que cambiar en los documentos

```
esqueleto §3.6        "una prueba larga irreducible" (S1.1) — el ensamble y E.2 son un
                      solo paso, tratado sin expandir
esqueleto §2/checklist  quitar "escribir la reparación del ensamble" (desaparece) y
                      "decidir si sigue siendo prueba larga" (no lo es)
RAM_cierre §2         fila del ensamble: "COROLARIO de E.2-B; la identidad se conserva"
RAM_simplificacion_v2 §2  "de las tres pruebas largas quedan dos" → queda UNA
```

⚠ **Lo que NO cambia**: el `m₀` de la serie del ensamble se citaba como cota del `n₀`.
Con el colapso esa serie desaparece — y de todos modos el gate mostró que **el `n₀` lo
domina el layer-cake** (`log₂n₀` entre `2,5·10⁴` y `3,1·10⁶`), no el ensamble. Las dos
correcciones apuntan en el mismo sentido: el ensamble **no** es el término dominante de
nada.

## 4. Nota de método

Éste es el tercer ítem del día que se cierra **por desaparición y no por reparación**:
primero `E_den`, después el Lema MX (que se quedó sin consumidores), y ahora el ensamble.
Los tres por la misma causa — **eran objetos que sólo existían dentro de una expansión que
no había que hacer**. Es la contracara del principio de §1.2 del manuscrito: cuando se
deja de expandir, no sólo mejoran las cotas — **desaparecen enunciados enteros**.
