# Segunda pasada de simplificación (a mano, post-reparaciones): el Lema MX SALE de la cadena, y el plano del manuscrito queda en 4 lemas maestros

**2026-08-16.** Revisión hecha en primera persona sobre la cadena **tal como quedó después
de las reparaciones del 16/08** — no sobre la del 15/08, que es la que revisó el gate. Las
reparaciones cambiaron la estructura lo suficiente como para que aparezcan simplificaciones
que antes no existían. Etiquetas: **Probado / Reducción / Adoptado**.
Estado global: `estado_2026-08-09.md`.

## 1. ★★★ EL HALLAZGO DE ESTA PASADA: `E_den` desaparece, y con él el Lema MX

`RAM_redacciones_finales` §3 justifica el Lema MX como *"lo que E.2/`γ_T`/el ensamble
consumen"*. Hoy:

- **`γ_T`** ya no lo consume: la Cauchy–Schwarz de L2.2′ acota `ε_D` **sin stack, sin
  Markov y sin MX** (verificado: HG5 + HG6).
- **E.2** ya no lo consume: la ruta no expande (Lema D + condicionar en `π`).
- **`E_den` del ensamble** — el que yo mismo declaré "el único que queda" — **TAMPOCO**,
  y por la misma razón. `E_den := Σ_{T≠∅}(λ_T/λ_∅)·bias_T` **sólo existe dentro de la
  expansión**: es el denominador de
  ```
  Avg_adm[dev²]        1 + Σ_T (λ_T/λ_∅)corr_T
  ───────────── = ─────────────────────────────
    Avg[dev²]          1 + Σ_T (λ_T/λ_∅)bias_T
  ```
  Pero **sin expandir**, el mismo objeto es, por definición de promedio condicionado,
  ```
  Avg_adm[dev²]      Avg[ω·dev²]
  ───────────── =  ─────────────────── ,
    Avg[dev²]        Avg[ω]·Avg[dev²]
  ```
  donde `Avg[ω]` aparece **una sola vez, sin expansión**. **No hay numerador y denominador
  separados: hay un cociente.** ⟹ `E_den` es un artefacto de la ruta muerta.

> **⟹ El Lema MX se queda SIN CONSUMIDORES y sale de la cadena.**
> No se repara: **se elimina**. (MX′ queda documentado en `MX_prima_2026-08-16.md` como
> el enunciado correcto, para el apéndice y para el registro de que el viejo era falso.)

**Ganancia**: −1 lema del cuerpo, −1 pieza `PROBADO cond. clase` que había que rehacer, y
desaparece la única cuenta que dependía de la ley por orden vs por vértices.

## 2. La cadena, después de las reparaciones — **4 lemas maestros**

```
LM1   Parseval de trazas graduado          — la identidad; corolarios: Q/ε₂, R′(i),
                                             el piso de L2.2′, W-max, el puente del árbol
Lema M  transferencia grado-s ← grado-1    — subsume BK-K.1 (=LM2), mejor constante
Lema E  energía espectral (Frobenius/B.1)  — el input de host: B_spec
LM4   Markov masa-típico                   — el cuantificador "todos salvo m^{−δ}"
+ motor Gram (BK-K.2/Schur)                — insustituible en 2 ≤ w ≪ log m
```

**Salieron** (todos con razón escrita): **LM2** (subsumido por Lema M) · **W1-central**
(sin consumidor y dominado por el Lema W1 del 08/08) · **L2.2′ como entrada propia**
(corolario de LM1 + Lema M) · **W-max** (corolario de `ζ_v = θ_v z_v`) · **R′(iii)**
(= A.1, y peor) · **MX** (§1, sin consumidores) · **BK-W.1′ para el ensamble** (la ruta
que lo usaba está muerta; sigue vivo para su uso original).

**De las tres "pruebas largas": queda UNA.** E.2 bajó a media página con el Lema D, y
el **ensamble COLAPSA con E.2** (sin expandir son el mismo cociente — ver
`ensamble_colapsa_2026-08-16.md`). Queda **S1.1**.

## 3. Lo que las reparaciones dejaron como instrumento único

Un patrón se repitió tres veces hoy, y conviene enunciarlo una sola vez en el manuscrito:

> **No expandir.** Cada vez que un objeto se expandió en una base y se acotó término a
> término por valor absoluto, la cota resultó **más débil que el objeto y con la
> dependencia en `k` invertida**: en L2.2′ (el piso diagonal), en E.2 (la serie en `n_c`),
> y en `E_den`. La estructura que la expansión destruye es siempre la misma:
> **coordenadas disjuntas** (Lema D) o **una identidad exacta** (LM1).

⟹ **El Lema D sube a preliminares**, junto a LM1: son las dos piezas que hacen que los
objetos se traten enteros.

## 4. El plano del manuscrito (actualizado)

```
CUERPO
 §1  Preliminares exactos:  LM1 (Parseval graduado) · Lema M · Lema D · LM4
 §2  El input de host:      Lema E (Frobenius/B.1) ⟹ B_spec; motor Gram
 §3  Preparación:           (F-recentrado) — re-centrado POR PARES, 0 bits (HG12: 19×)
                            + la tricotomía con borrado
 §4  El conteo global:      E_L[Q] y el piso diagonal ⟹ L2.2′ (corolario de §1)
 §5  ε₂ ≡ Q y el rebanado:  R′(i), R′(ii) · el puente Q(L∪F) (HG7, exacto) · el árbol (A.1)
 §6  (SMOOTH):              S1.1 [larga] · el ensamble [larga] · E.2 [media página, §1+§3]
                            · Paley–Zygmund
 §7  RATIO-EQ dim-1 + F.3c · la conjunta/δ* paramétrica
 §8  T1 y T2 (T2 como COROLARIO de T1, con su enunciado y sus condiciones)
APÉNDICES
 A  Bancos: DIC-B4 (both-sides) · DIC-B5(b′) acumulativo · DIC-B3.1 · DIC-B2 · la cuenta δ′
 B  La vara (arquitectura + evidencia)
 C  Redundancias verificadas: H-cola ⚠ CON el layer-cake (que vuelve al cuerpo si δ* lo
    necesita — ver §5 del plano viejo, corregido) · (H̄)/B.2 · MX′ · la ruta espectral
```

⚠ **Dos correcciones al plano del 15/08**: (i) **el layer-cake NO puede ir entero al
apéndice** — `δ*` se calcula con su `γ` (gate, confirmado); (ii) **E.2 baja de "prueba
larga" a media página**, y **MX sale**.

## 5. Lo que falta antes de escribir (lista corta y completa)

1. **Revalidar E.2 con la `ω` real de S1.1** (hoy el control twin no discrimina con la
   `ω` simplificada). **Es el único ítem que puede cambiar un enunciado.**
2. El control de órdenes superiores en la cuenta de `max_π` (mismo género, más margen).
3. Una línea de bookkeeping en DIC-B5(b′): densidad del candidato con los acumulados.
4. La vara: `spread` y `twin` con celdas resueltas (corriendo).
5. Fijar `ε₀` en un solo lugar y propagar (`[0,044, 0,068]`), y la tabla de notación.

**Nada de esto es una idea faltante.** El estado global vive en `estado_2026-08-09.md`.
