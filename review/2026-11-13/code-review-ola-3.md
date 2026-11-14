# Code review — ola 3, Camino C

2026-11-13, Codex QA, sesión única; revisión del diff `65c14a14c21ef7a75c5f47983aed7465c5cdc3e7` y de las correcciones de este QA. No es el gate matemático M4. Alcance ya fijado por el encargo: seis scripts/config de C, certificados y documentación vinculada; sin auditoría global de dependencias ni navegador (no hay UI en el diff).

## Hallazgos contrastados

1. **Confirmado, alto: entrada de pruebas ausente en una copia limpia.** La config original, línea 4, escribe y busca el baseline en `C/.temp/A/pruebas`; `C/.gitignore:1` ignora esa carpeta. `git ls-files` no lista ese baseline. El archivo equivalente sí está conservado en `documentos/objetivo_2026-11-13/C/integridad-baseline.json`. Ejecutar el runner directamente en una copia limpia de la ola no puede comparar contra esa referencia. **Corregido:** resultados del QA en `C/qa`, baseline versionado con el mismo ID y código; ningún cambio de expectativa, ninguna fijación de baseline. El runner pasó desde un snapshot de nueve entradas explícitas sin temporales del autor.

2. **Confirmado, medio: README de entrada desactualizado.** Su encabezado y tabla de núcleo abierto seguían fijando TC-2 como caso mínimo. El objetivo vigente y la entrega B nombran Q₀ y mantienen abierta su transferencia inversa. **Corregido:** actualización acotada del bloque de estado, enlace a C y a este QA; etiquetas candidatas sin M4 preservadas.

3. **Descartado: el recibo se presenta como comprobación matemática independiente.** `verify_artifact.mjs:1`, INFORME §8 y la revisión del autor separan integridad de bytes, cálculos del mismo autor y gate independiente. Los hashes congelados vinculan exactamente evidencia, recibo, fuentes Python y transporte. No hay firma de tercero ni prueba matemática ejecutada en esta PC. Se conserva ese límite explícito.

4. **Descartado: la dicotomía se refuta sólo con multiplicidades o con falta de elegibilidad.** INFORME §3.1 contiene un argumento de hiperplanos para trazas distintas; §3.2 separa las paridades forzadas por la codificación de las obstructivas. Lectura de consistencia, sin enumerar grafos ni subir etiqueta. La clasificación en orden seis se justifica por grados 0,1,2 y complemento; los ocho controles computados no se confunden con un censo de todos los hosts.

5. **Aceptado con límite: compuerta completa no certificada.** La compuerta archivada por el autor es ESCALAR; faltan aceptaciones humanas y mutación aprobada. Los validadores de QA también señalan falta de un caso negativo. No se ejecuta `--aceptar`, no se incorpora una mutación ni se declara PASS de compuerta. Para esta ola se conserva el caso portátil existente y se corrige su empaquetado; la aceptación completa y M4 siguen pendientes según su alcance propio.

6. **Aceptado por instrucción posterior: ubicación del code review del autor.** Su `C/CODE_REVIEW.md` es parte de la entrega commiteada. La coordinadora prohibió mover o sobrescribir sus informes. Se conserva y se enlaza desde el QA; esta revisión nueva queda en `review/2026-11-13/`. No se duplican ni eliminan certificados o logs históricos únicos.

## Revisión del código y simplify

Se revisaron `construct.py`, `audit.py`, `remote_run.py`, `verify_vm.mjs`, `verify_artifact.mjs` y la config: Python sin dependencias externas; sin captura silenciosa de errores; subprocess remoto con timeout y `check=True`; transporte por argv sin shell local, nombres fijos/base64, suscripción explícita y comprobación de sentinelas, hostname y hashes. No se imprimen secretos. Las aserciones del constructor se usan con Python ordinario, y el auditor literal usa excepciones explícitas. No se ofrece como API para entradas genéricas: el contrato verificado es el certificado fijo.

Simplificación proporcional: se reutilizan el caso y el baseline existentes, se elimina la dependencia de entradas temporales y se aíslan salidas regenerables (`intentos`, SQLite). No se refactorizan los algoritmos certificados sólo por estilo: alterarlos invalidaría los hashes y exigiría una nueva ejecución remota sin aportar una corrección funcional a este alcance. No se encontraron duplicaciones que justifiquen ese costo.

Contraste bibliográfico de lectura: [Alon–Berman, pp.94–95](https://www.cs.tau.ac.il/~nogaa/PDFS/Publications/Regular%20hypergraphs,%20Gordon's%20lemma,%20Steinitz's%20lemma%20and%20Invariant%20Theory.pdf), [Alon–Vũ, Proposition 3.4.3, p.17](https://web.math.princeton.edu/~nalon/PDFS/av1.pdf), [Eisenbrand–Weismantel, §1.2](https://arxiv.org/html/1707.00481). No se detectó contradicción con las deducciones etiquetadas del autor. El OCR de Alon–Berman es ambiguo en fórmulas; las capturas web fallaron y no se recertifica ese coeficiente desde OCR. Füredi no pudo abrirse por la herramienta web; se conserva como lectura declarada por el autor, sin validación independiente nueva. Estos límites no se usan para elevar etiquetas.

## Verificación de las correcciones

Config válida: 0 errores. Propuestas válidas, sin aceptación humana. Un caso de integridad ejecutado por `runner/ejecutar.mjs` desde snapshot de nueve entradas, código 0 en 85 ms; baseline reutilizado sin cambios. Salida y resultados: `codigo/objetivo_2026-11-13/C/qa/{runner-portabilidad.log,actual.json,salidas/C-integridad-local.log}`. El snapshot es una prueba de empaquetado, no un checkout ni una nueva certificación Git. La repetición automática en la copia limpia de Factory sigue siendo responsabilidad de Factory.

Sin hallazgos de código confirmados pendientes en el alcance revisado. No hay PASS de compuerta ni gate M4.
