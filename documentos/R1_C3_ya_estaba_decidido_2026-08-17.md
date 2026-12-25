# C3 no había que correrlo: **estaba decidido desde el 11/08**, y en negativo

> ⚠ **Etiqueta**: esta nota es una **lectura documental** (qué se corrió y cuándo), no un
> resultado matemático; su «Probado» debe leerse como *verificado en el registro*.

> **Qué es esto.** El paso siguiente era correr `C3`, que `MAPA.md`, `CLAUDE.md`, `README.md`,
> `SUBIR_la_cota_2026-08-16.md` y `PARA_EL_QUE_SIGA.md` describen como *«binario y sin
> correr»* — y que **yo mismo propagué hoy** a cuatro documentos como «el experimento de mayor
> valor del proyecto». **Es falso: `C3` se corrió el 2026-08-11 y falló.** El Bloque 2 de la
> propia línea `k`-swaps **es** la corrida de `C3`.
>
> Pero al separar `C3` de `C4` la recomendación de hoy **sobrevive** — apoyada en la rama que
> pasó, no en la que falló. Y aparece el precio real de entrar en la banda.
>
> Etiquetas: **Probado (lectura de los enunciados) / Derivado / Refutado**.

---

## 1. `C3` ya estaba corrido, y el resultado es negativo

```
C3 (kswaps_plan §3, prefijado):
  «El bloque cierra si la negación del perfil a escala y = ω(log m) produce un τ CRECIENTE
   en y (no constante). Si τ queda O(1), la rama estructural no paga y hay que rediseñar la
   dicotomía, no ajustar constantes.»

kswaps_B2_A1A2_2026-08-11.md §2 (el Bloque 2 ES el bloque de C3):
  A1 no está disponible (el eslabón «gemelos-entre-clases ⟹ A1» está refutado con
  certificado) ⟹ la rama estructural es A2 SOLA.
  Un sesgo t entre filas es distancia de Hamming σ = m(1−t)/2, y A2 da
        F ≥ Ω(m/σ) = Ω(2/(1−t))  ←  CONSTANTE para todo t fijo < 1
  En el t que la dicotomía produce (t = 0,89): τ ≈ 18, y NO crece con m.
```

> **`τ = O(1)` ⟹ `C3` FALLA.** Y el Bloque 2 saca exactamente la consecuencia que `C3`
> prescribía: *«El hueco no es una constante: es `log m`. Y está en la única rama que la
> escalera tiene disponible en su régimen objetivo»* (§3), *«hay que rediseñar la dicotomía»*.

⟹ **la afirmación «`C3` sigue sin correr» es un error de documentación de seis días**, y el
`MAPA` es internamente inconsistente: dice «`C3` sin correr» **y** «hueco conocido: `log m` en
la rama estructural a escala `ω(log m)`» — que es el resultado negativo de `C3`.

⚠ **Y yo lo empeoré hoy**: propagué «`C3` es el experimento de mayor valor del proyecto» a
`CLAUDE.md`, `MAPA.md`, `README.md` y el índice, en el commit `512aa16` (sha anterior a la reescritura del 25/12). Corregido acá y en
los cuatro. Es literalmente el patrón que la regla del repo describe: *uno corrige donde está
trabajando y los documentos que se leen PRIMERO se quedan con la versión vieja* — sólo que esta
vez la versión vieja se propagó hacia adelante.

## 2. ⚠ Pero `C3` y `C4` NO son la misma rama, y eso salva la recomendación

Son dos mecanismos distintos, y la nota de ayer los mezcló:

```
C3 / A1-A2   «hay estructura de gemelos (filas a distancia Hamming chica) ⟹ F ≥ τ»
             es la RAMA ESTRUCTURAL DE LA DICOTOMÍA.        ✗ FALLA: τ = O(1)

C4 / descenso «desde un conjunto casi-regular existe un k-swap que baja el spread»
             es DISPONIBILIDAD DE MOVIMIENTO LOCAL.          ✓ PASÓ el 16/08:
             enumeración completa validada par por par, control k=1 en 0,0–2,0 %
             (reproduce el 0–4 % de medir_steering), y la fracción con bajada va
             0 % → 77 % → 100 % en k = 1,2,3
```

Y la ruta que propuse ayer para la cota inferior de R1 —(1) muchos conjuntos casi-regulares
por concentración, (2) arreglarlos por intercambio— **usa (2) = `C4`, no `C3`**. O sea que
descansa en la rama que **pasó**.

⟹ **la recomendación sobrevive, con el criterio correcto atado**: no es «correr `C3`», es
**«llevar `C4` a la banda»**.

## 3. ★ El precio de entrar en la banda, con la aritmética de `C4` — **Derivado**

`C4` trae su propia predicción: con `p_k = C(2k,k)/4^k` y `c_k = k/log₂(1/p_k)`, el punto de
operación `c = y/log₂m` sólo lo sirve un `k` con `c_k ≥ c`. Calculado:

```
 k     1      2      3      4      5      6      7      8     11     14     20
c_k  1,000  1,413  1,788  2,138  2,472  2,793  3,104  3,407  4,277  5,152  6,676

k mínimo:   c = 1,898 → k = 4    c = 2,5 → k = 6    c = 3 → k = 7
            c = 4     → k = 11   c = 5   → k = 14
```

Y el techo derivado dice hasta dónde hay que llegar (`c_max = 1,3√m / log₂m`):

```
 m =   80   log₂m =  6,3   1,3√m = 11,6   c_max = 1,84
 m =  256           8,0            20,8           2,60
 m = 1024          10,0            41,6           4,16
 m = 4096          12,0            83,2           6,93
```

> ⟹ **`k` no puede ser `O(1)` en la banda: hace falta `k ≈ c·log₂(πk)/2`, o sea
> `k ~ √m/log m` en el techo.** El mecanismo «`k`-swaps con `k` constante» no alcanza la
> banda; `k` tiene que crecer con `m`.
>
> ⚠⚠ **CORREGIDO el mismo día — `R1_disponibilidad_kswaps_2026-08-17.md`.** El `√m/log m` es el
> `k` del **techo**, y **R1 no necesita el techo**: le basta `c → ∞` tan lento como se quiera.
> Con `c = log₂log₂m` sale **`k = O(log log m)`** (`3, 4, 5, 7` a `m = 2^8..2^16`), que es
> benigno. La lectura correcta no es «`k` explota», es «`k` crece muy despacio».

Dos consecuencias, y son de distinto tipo:

- **Para la prueba**: no es fatal —`k` creciente es admisible en un argumento— pero cambia el
  enunciado que hay que probar: la disponibilidad de descenso tiene que valer con `k` creciendo,
  y eso es más fuerte que lo que `C4` midió.
- **Para la medición**: sí es un muro. `C4` es legible **porque enumera completo**, y la
  enumeración está construida para `k ≤ 4` (`k=4` es «pares + pares» por meet-in-the-middle).
  A `c = 3` hace falta `k = 7`, y a `m = 256, y = 20` eso es `C(20,7)·C(256,7) ≈ 3,6·10^17`
  antes del meet-in-the-middle. **La ruta de verificación por enumeración se cierra en `k = 4`.**

⚠ **Y el punto de operación de `C4` está en el borde, otra vez.** `C4` corrió a `m = 80, y = 12`,
o sea `c = 1,898`, contra `c_max = 1,84` a ese `m`: **`y = 12` está apenas PASANDO el techo
derivado** (`1,3√80 = 11,6`), y a `m = 80` la banda `[2log₂m, 1,3√m] = [12,6 ; 11,6]` está
**vacía**. Es la misma vaciedad que bloqueó los otros tres experimentos de hoy — y esta vez sale
de dos derivaciones independientes (el techo de Fourier y la aritmética de `c_k`) que coinciden
en el mismo lugar.

## 4. Estado, y qué queda accionable

```
C3 / A1-A2 (rama estructural)        ✗ decidido 11/08: τ = O(1), hueco de log m
C4 / descenso a k ≤ 3                ✓ pasó 16/08, en c = 1,898 (borde, banda vacía)
C4 en la BANDA                       ← lo que la cota inferior de R1 necesita. ⚠ pide k
                                       creciente, pero sólo O(log log m) (corregido: el
                                       √m/log m era el k del TECHO, y R1 no lo necesita)
enumeración completa                 ✗ topa en k = 4: la verificación no escala
```

**Lo accionable, y es una cosa:** `C4` a `k = 4` en `m` grande, que es el único punto donde la
enumeración completa todavía llega y donde `c` sube (`c_4 = 2,138`). Da un punto más de la curva
«¿hasta qué `c` hay descenso?» sin romper el control de enumeración completa — que es lo que
hace legible a `C4`. Más allá de `k = 4` hay que cambiar de instrumento (muestreo con control de
cobertura, que es exactamente la falla registrada de K3′: cobertura `0,8 % / 0,06 %`), o probarlo.

⚠ **Lo que esta nota NO hace**: no corre nada nuevo, no prueba nada nuevo, y no reabre `C3`.
Corrige un error de documentación de seis días (que hoy se propagó), separa dos criterios que
estaban mezclados, y pone número al costo de entrar en la banda.
