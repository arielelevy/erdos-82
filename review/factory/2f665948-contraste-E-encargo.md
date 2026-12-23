# Encargo de contraste: qué tasa da la prueba formal de Erdős #82

Objetivo 2f665948, punto E. Lectura **independiente**: quien la haga no debe abrir `review/2026-12-23/` (en particular
`C_primera_mitad.md`, `D_segunda_mitad.md`, `E_tasa.md` y `L_tasa_umbrales.md`) hasta haber entregado.

## Código a leer (público, sin credenciales)
- Repo: `https://github.com/CGandGameEngineLearner/goldbach-proofs`
- Commit: `dd81e2d790b6f31d4d411b771a435043374af6a2`
- Archivos: `lean/Conjectures/Erdos/P82.lean` y `lean/Conjectures/Erdos/P82/Part000.lean` … `Part036.lean`
  (38 archivos, unas 69.000 líneas, Lean 4.36.0).
- Crudo: `https://raw.githubusercontent.com/CGandGameEngineLearner/goldbach-proofs/dd81e2d790b6f31d4d411b771a435043374af6a2/lean/Conjectures/Erdos/P82.lean`
  (y lo mismo con `P82/Part0NN.lean`).
- sha256 de `P82.lean`: `0b7bd568c015efc8a82b2046f2ef8bc7ff2fb9f24be970f83d7b83b8dc6ef099`.
  Las 38 huellas están en `review/2026-12-23/fuentes_sha256.txt`; ese archivo sí se puede abrir.

Es un port del envío `d1dfe82e…` de conjectures.io (Howe, Huffman, Kohlmeyer y Kruer). Ya se recompiló dos veces con
los tres axiomas estándar: no hace falta compilar. Sólo leer.

## Qué se pide
El teorema final dice: para todo `C > 0` existe `N` tal que todo grafo de `n ≥ N` vértices tiene un inducido regular
de al menos `C·log n` vértices.

1. Seguir cómo depende `N` de `C` a lo largo de la prueba: en qué lemas aparece cada «para `n` suficientemente
   grande» y qué pide cada uno en función de `C`.
2. Decir qué función `g` se puede leer con `F(n) ≥ g(n)·log n`, o cuál es el primer paso donde la dependencia deja de
   ser explícita. Nombrar el lema y el archivo.
3. Separar lo leído en el código de lo estimado a mano.

## Entrega
Un solo informe, `review/2026-12-23/E_contraste.md`, en español. Estado PROBADO, PARCIAL o CORTADO, con
cuantificadores. Sin cómputo pesado, sin subagentes, sin escribir en ningún repo ajeno y sin enviar nada a terceros.
