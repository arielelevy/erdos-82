# Medición I3: degeneración de retículo del vector de grados

**2026-08-07**, plan I3 (P2). Instrumento: `codigo/latice_degeneracion.py`; datos:
`resultados_funsearch/latice_degeneracion.json` (21 grafos). Etiquetas: **Medido**.

## Qué se midió y por qué

La reducción de T1 (MAPA §4octies): T1 ⟸ validez del CLT local del vector `w = A·1_S`,
o sea ausencia de degeneración de retículo más allá de la paridad. Las degeneraciones
**lineales** mod `q` son exactamente los vectores del núcleo de `A` mod `q` (`A`
simétrica ⟹ núcleo izquierdo = núcleo): `c` con `cᵀA ≡ 0` fuerza `⟨c, w⟩ ≡ 0 (mod q)`
para **todo** `S`. Se midió sobre: minimizadores certificados de spread 1
(`m = 20…36`, 2 por `m`), los tres minimizadores **adversariales** (`m = 24, 28, 32`),
dos hosts densos de `m = 64`, y controles `G(m,½)`.

## Resultado

| grupo | corank mod {2,3,5,7} | soporte mín. del núcleo | SNF (factores ≠ 1) |
|---|---|---|---|
| certificados spread 1 | 0–2 (típico: 2 mod 2) | 6–32, crece con `m` | `[2, D]` o `[D]`, `D` enorme genérico |
| adversariales | 0–2 | 12–28 | ídem |
| `m=64` densos | 0 (una excepción: 1 mod 7, soporte 57) | — | — |
| controles `G(m,½)` | 0–2 | 9–44 | ídem |

**Lectura.**

1. **Los duros son indistinguibles de los aleatorios.** Coranks chicos (≤ 2) aparecen con
   la misma frecuencia y magnitud en minimizadores certificados, adversariales y
   controles: es el comportamiento *genérico* de matrices simétricas 0/1 sobre `GF(q)`,
   no una estructura de los enemigos.
2. **Ningún núcleo ralo.** Todos los vectores de núcleo hallados tienen soporte que
   crece con `m` (mín. absoluto: 6 en `m=24`). Una degeneración de soporte `σ` sólo
   restringe el vector de grados dentro de `S` si su soporte cae esencialmente en `S`,
   con probabilidad `≈ (y/m)^σ`: los soportes medidos la vuelven irrelevante para el
   conteo.
3. **SNF sin estructura**: un factor 2 ocasional más un último factor invariante enorme
   (lo genérico, absorbe el determinante). Nada tipo "todo divisible por `q`".

## Consecuencia

- **A favor de la reducción**: la única degeneración real observada sigue siendo la de
  **paridad** (cuadrática, ya demostrada y contabilizada con constante exacta en `(*)`).
  En el eje lineal no hay enemigo a la vista, ni siquiera en los grafos construidos
  adversarialmente para minimizar `F`.
- **Calibra P6** (el inverso de paridad en spread 1): la forma correcta del enunciado es
  sobre núcleos **ralos** — "si `A` tiene un vector de núcleo mod `q` de soporte `O(1)`
  entonces hay estructura de casi-gemelos" — y lo medido dice que en spread 1 esos
  núcleos ralos **no aparecen**, ni por azar ni por adversario.

## Refinamiento pendiente (anotado, no urgente)

Las degeneraciones que este instrumento no ve: (a) **casi-núcleos** (`cᵀA` con pocas
entradas no nulas mod `q` sin ser 0 — degeneración aproximada, que es lo que un RLCD
detecta de verdad); (b) degeneraciones del **condicionamiento secuencial** (B1), que
dependen de submatrices `A_{T,·}`, no de `A` entera. Ambos son el siguiente escalón del
instrumento si P6 lo pide.
