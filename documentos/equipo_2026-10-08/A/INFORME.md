# A — gate independiente y reparación de F1 §4

Fecha: 2026-10-08. Autor: Codex, frente A, sesión `01a11bca-c456-7870-a545-465c7e0be059`.
Procedencia: revisión independiente de F1 §4; no se leyó ni importó su instrumento.
**Estado: prueba de reparación escrita, sin gate de esta reparación por otra sesión.**
No se cambian etiquetas del mapa ni se declara #82 resuelto. No se usa Git.

## Veredicto sobre el original

La partición off-diagonal es correcta. La oración sobre la cola «dominada por un entorno de
t₀» no acredita una cota para toda la integral ni uniformidad en M→1. El extremo superior
tiene una contribución propia. La tabla usa una grilla de M y por eso tampoco certifica ese
extremo. **Un hueco grave de justificación, reparado abajo; no encontré un contraejemplo al
exponente ni a la inversión.** La reparación conserva `(1/2+o(1)) ln s/ln ln s`.

## 1. Enunciado exacto que se gatea

Sea Q un grafo de k≤s vértices y sean a,b≥0 tales que
Σ_{i∈I} aᵢ≤1 para cada independiente I de Q, y Σ_{i∈C} bᵢ≤1 para cada clique C.
Poner xᵢ=aᵢbᵢ. Existe p_s≥1, dependiente sólo de s, tal que

    Σ xᵢ^{p_s} ≤ 1,      p_s=(1/2+o(1)) ln s/ln ln s.

La uniformidad comprende todos los k≤s, todos los perfiles y todo M=max xᵢ, incluso M=1.
No requiere que Q sea primo. Todas las logarithms de la prueba son naturales.

## 2. Una envolvente explícita, sin o(1) dentro de la integral

Para 0<t≤1/2, dividir S_t={i:xᵢ>t} en aᵢ>√t y su complemento.
La primera parte no contiene independiente de tamaño ceil(t^{-1/2}) ni clique de tamaño
ceil(t^{-1}); la segunda intercambia los dos tamaños. La desigualdad de Ramsey
R(h,q)≤binom(h+q−2,q−1) se obtiene inductivamente de
R(h,q)≤R(h−1,q)+R(h,q−1), con bordes R(1,q)=R(h,1)=1.
Por ello, con r=t^{-1/2}, u=ceil(r)−1≤r y v=ceil(r²)−1≤r²,

    |S_t| ≤ min(s, 2 binom(v+u,u)) ≤ min(s,E(t)),
    E(t)=2 exp[r(1+ln(2r))].                                  (1)

En efecto binom(v+u,u)≤[e(v+u)/u]^u. La función
u↦u[1+ln(1+v/u)] es creciente: su derivada es
1+ln(1+v/u)−v/(u+v)>0. Podemos reemplazar u por r y v por r²,
y luego 1+r≤2r. Esto cubre exactamente los redondeos de Ramsey.

Además xᵢ≤1. Para i≠j, si ij es arista, bᵢ+bⱼ≤1 y a≤1;
si es no-arista, aᵢ+aⱼ≤1 y b≤1. En ambos casos xᵢ+xⱼ≤1.

## 3. Reparación de la cola integral

Sea L=ln s, ℓ=ln L. Para s suficientemente grande tomar

    p=L/(2ℓ−4 ln ℓ),      t₀=(8ℓ/L)²,      y₀=ln(1/t₀).

Entonces p≥1 y 0<t₀≤1/2. Para y=ln(1/t),

    ln[t^{p−1}E(t)] = ln 2 − (p−1)y + exp(y/2)(1+ln 2+y/2).

La segunda derivada del último sumando es
exp(y/2)[(1+ln 2+y/2)/4+1/2]>0 para y≥ln 2.
Luego el máximo sobre t∈[t₀,1/2] está en uno de sus extremos.
Definir

    C_s=max(t₀^{p−1}E(t₀), 2^{1−p}E(1/2)),
    H_s=s t₀^{p−1}+p C_s.

Para **todo** 0<δ≤1/2, por layer-cake y (1),

    J_s(δ):=∫₀^δ p t^{p−1} min(s,E(t)) dt ≤ δ H_s.            (2)

Si δ≤t₀: J_s(δ)≤sδ^p≤δ s t₀^{p−1}.
Si δ>t₀: la primera parte es s t₀^p≤δ s t₀^{p−1}; la segunda
es ≤pδ C_s. Así (2) queda demostrada sin restricción adicional en δ.

Ahora H_s→0. Los dos extremos se verifican por separado:

    y₀=2ℓ−2 ln ℓ−2 ln 8;
    (p−1)y₀−L = [1+o(1)] L ln ℓ/ℓ →∞;
    ln E(t₀) = ln 2 + [L/(8ℓ)](1+ℓ−ln ℓ−ln 4)=(1/8+o(1))L;
    ln[p t₀^{p−1}E(t₀)] = −(7/8+o(1))L →−∞;
    ln[p 2^{1−p}E(1/2)] = −p ln 2+O(ln p)→−∞.

Estas son desigualdades de endpoints, sin truncar la integral en cero y sin grilla en M.

## 4. Uniformidad en M→1

Elegir s suficientemente grande para H_s≤1. Si M≤1/2,
Σxᵢ^p=∫₀^{1/2} p t^{p−1}|S_t|dt≤H_s/2≤1.
Si 1/2<M<1, poner δ=1−M. Por la cota por pares, todos los demás xᵢ≤δ.
Se puede acotar su layer-cake por J_s(δ), sin siquiera restar el máximo:

    Σxᵢ^p ≤ M^p+δH_s ≤ M+δ=1.

Si M=1, la cota por pares fuerza xᵢ=0 en los demás vértices y hay igualdad.
**El margen de cola relativo a δ tiende a cero uniformemente: J_s(δ)/δ≤H_s→0.**
Esto es más fuerte que un control absoluto o una grilla finita, y resuelve el encargo M→1.

Para los s bajo el umbral asintótico se toma p_s=log₂ s (s≥2).
La relajación por pares acredita Σxᵢ^p≤1: si M≤1/2, k2^{-p}≤1;
si M≥1/2, convexidad de M^p+(k−1)(1−M)^p en [1/2,1] y sus endpoints.
El umbral es existencial, **no se afirma un umbral computacional certificado**.

## 5. Inducción e inversión a un primo casi del tamaño total

Para un G con máximo orden de cociente primo s (convención s≥2), usar el mismo p_s
en todos los nodos. Hoja: 1. Serie/paralelo: p_s≥1 da superaditividad;
nodo primo: aᵢ=αᵢ/α, bᵢ=ωᵢ/ω satisface las hipótesis y la inducción da

    n ≤ (αω)^{p_s} ≤ F(G)^{2p_s}.                            (4)

Supongamos n→∞ y F(G)≤K ln n, K fijo. Primero la cota elemental
n≤F^{2log₂s} da, con N=ln n,

    ln s ≥ (ln 2) N/[2 ln(KN)],       ln s≤N.

Por tanto s→∞ y ln ln s/ln N→1. Aplicando (4) con el exponente reparado,

    N ≤ (1+o(1)) [ln s/ln ln s] ln(KN),
    ln s ≥ (1−o(1))N,             s≥n^{1−o(1)}.

El o(1) es uniforme para K fijo: la cota previa pone ln s entre c_K N/ln N y N.
Un cociente primo máximo se realiza como inducido de G eligiendo un representante
por módulo en su nodo. Así existe Q primo con |Q|=s y

    F(Q)≤F(G)≤(1+o(1))K ln|Q|.

Primalidad sólo se afirma de ese Q inicial; sus inducidos posteriores pueden no ser primos.
Esto mejora la reducción de F2; no produce por sí solo una retención ni un endgame para #82.

## 6. Optimalidad del exponente universal (argumento independiente)

Para m grande, elegir h=ceil(3log₂m). En G(m,1/2), el número esperado de cliques
o independientes de h vértices es ≤2m^h 2^{-h(h−1)/2}<1.
Existe entonces Q de orden m con α,ω<h. No necesitamos que Q sea primo.
Su ancho modular es ≤m. Cualquier exponente universal de ancho ≤m satisface,
ya aplicado a Q,

    p*(m)≥ln m/ln(αω)≥ln m/(2ln h)=(1/2−o(1))ln m/ln ln m.

Junto con la cota superior esto acredita la constante 1/2. Las torres son
opcionales. No se afirma α=ω ni que un resultado aleatorio dé esa igualdad exacta.

## 7. Instrumento, pruebas, límites y próxima acción

`gate_integral.py` es stdlib y propio; controles pequeños, un proceso, sin F1.
Resultados y recorrido de skills en `resultados/`. No se aprueban baselines ni casos.
Ejecución directa código 0: **297** bordes de Ramsey, **400** brechas exactas
con δ=2^{-j}, j≤80, **404** puntos de convexidad y **7** endpoints asintóticos.
El menor ln s de esa tabla es 10.000: su log H medido es −285,5552.
Esto no implica que el umbral sea ln s=10.000 para todo s posterior.

Recorrido secuencial Explorer→Analyser→Designer→Executor→Detective registrado.
`delta`, `certificar`, `trazabilidad`: código 1; propuestas válidas pero sin aprobar.
Trazabilidad además señala 3 faltantes (positivo, negativo, vínculo al estado).
`compuerta`: código **2**, por ausencia de `actual.json` de aceptación.
**No hay PASS agéntico** ni mutaciones medidas: faltan aprobaciones humanas y baseline.
No se detiene la prueba matemática por esa ausencia; se limita la etiqueta del control de código.
Una invocación intermedia falló por argv de PowerShell; se conservan sus logs y los
logs de la invocación corregida, separados. No se presenta esa falla como defecto del lema.
Los controles numéricos no prueban (2), la asintótica ni un umbral para todos los s;
eso lo hace la argumentación escrita. Se registra el veredicto real de los validadores.
Code review en `code-review-2026-10-08.md`.

Cierre del registro, a pedido de COORD: corregida la igualdad de ln E(t₀) con
el término −ln 4, pues 1+ln(2r)=1+ℓ−ln ℓ−ln 4 para r=L/(8ℓ).
`log_envelope(y₀)` en el instrumento ya contenía ese término: no cambia el código
ni la evidencia medida. Se releen los logs reales y `controles.json`; no se repiten
corridas por esta corrección documental. Resumen verificable en `resultados/cierre.json`.
Se conserva **sin gate de reparación**, compuerta código 2 y propuestas sin aprobar.

Próxima acción de COORD: revisar (1)–(4) y decidir integración; no necesita aceptar
la tabla numérica de F1. La reparación de A todavía no tiene gate externo propio.
Procesos vivos propios al entregar: ninguno.
