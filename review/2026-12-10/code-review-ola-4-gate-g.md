# Code review: ola 4 del objetivo 0708e800e074 (gate G)

**Fecha**: 2026-12-10
**Alcance**: revisión de PR (skill code-audit, proporcional, en la sesión del QA qa-3)
**Archivos**: `codigo/objetivo_2026-11-13/G/gate_g.py` (diff sin commitear sobre `abae755`),
`codigo/objetivo_2026-11-13/G/test_gate_g.py` y `codigo/objetivo_2026-11-13/G/pruebas-agenticas.json` (nuevos).
**Revisión previa que se reutiliza**: el code-audit manual de `review/factory/0708e800e074-ola-4-qa-2.md`.
Cotejó cada valor esperado del gate contra INFORME B §3, TABLAS y INFORME C §3.1–3.2. No se repite.

## Resumen

| Severidad | Cantidad | Acción |
|---|---|---|
| CRÍTICO | 0 | — |
| ALTO | 1 | corregido (docstring con una afirmación falsa) |
| MEDIO | 2 | aceptados con motivo |
| BAJO | 1 | aceptado |

## ALTO

### 1. La docstring de `gate_g.py` decía que el runner del plugin había corrido el gate

La versión sin commitear que dejó qa-2 decía: «corrió la parte liviana … en local con el runner de
pruebas-agenticas: 0 fallas». Es falso. qa-2 corrió el script a mano y no por el runner (su propio informe lo
dice: «diagnóstico, no lo corrió el runner»). Además, esa corrida local fue una excepción a la regla de cómputo,
y Ariel no la ratificó. Una docstring que acredita evidencia inexistente es una falla silenciosa de procedencia.
**Corregido**: ahora dice que la corrida fue a mano, que fue una excepción y que no cambia etiquetas. El gate entero,
con y sin `--pesado`, queda PENDIENTE-VM en erdos3.

## MEDIO

### 2. Las simplificaciones que pidió qa-2: equivalencia comprobada

- `analiza_familia`: `a ^ b == todos` ya implica `a & b == 0` cuando `a, b < 2^D`. Si cada bit difiere, ningún bit
  es 1 en los dos. Quitar la conjunción no cambia el conteo. Una prueba lo cubre: el mutante M3 (`a & b == 0` sola)
  muere.
- Host de C: `arista()` hace OR sobre bits, así que es idempotente. El `if not adj…` previo sobraba. Con
  `nU = 16`, el salto 8 da `x+8 ≡ x−8`, y el comentario nuevo lo dice.
  **Aceptado sin prueba local**: `arista` está anidada en `bloque_C`, y correr `bloque_C` es cómputo del gate.
  Los chequeos «C host: grados = 12» y «aristas = 156» del propio gate lo verifican en erdos3 (PENDIENTE-VM).

### 3. Ruta absoluta del intérprete en la config

`pruebas-agenticas.json` invoca `C:/Users/ArielLevy/AppData/Local/Python/bin/python.exe`. No es portable a otra
máquina. **Aceptado**: Factory vuelve a correr la PRUEBA en una copia limpia de esta misma PC, y QA qa-2 ya usaba
esa ruta. El `python` del PATH en Windows puede resolver al stub de WindowsApps.

## BAJO

### 4. La prueba reemplaza `gate_g.chequear` durante una llamada

`ParejasComplementarias.obtenidos` sustituye la función global y la restaura en `finally`. Así lee el conteo sin
tocar `FALLAS`. **Aceptado**: el alcance queda acotado y la restauración está garantizada. Inyectar el
verificador cambiaría la firma del gate solo para la prueba.

## Métricas

Las funciones nuevas son cortas (≤ 10 líneas), con anidamiento ≤ 2 y sin dependencias externas (solo biblioteca
estándar). No hay código muerto: `math` e `itertools` siguen en uso. No hay entradas no confiables, secretos ni
procesos externos.

## Pruebas relacionadas

Runner en verde (`ejecutar.mjs`, código 0). Mutación: 3 de 3 mutantes muertos y el control vivo. La compuerta
da ESCALAR porque faltan las aprobaciones humanas. Detalle en `review/factory/0708e800e074-ola-4-qa-3.md`.
