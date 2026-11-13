# Traspaso de la tarea tarea-bd92c19b202d367c6a60

- Objetivo: Erdős #82: halving en hosts casi-extremales (EST_σ) y teorema de equivalencia (ab6c5cbfba82a725448b33f3)
- Frente anterior: 43c781a1-ea7a-4006-b883-589c2a67b50e (agente desconocido)
- Motivo: el frente ya no está vivo
- Fecha: 2026-11-13T11:36:43.990-03:00

Lo que hizo el frente anterior sigue en el repo. Revisalo, conservá lo que esté bien y seguí desde ahí; no rehagas lo hecho ni descartes cambios ajenos.

## Encargo

Trabajá en D:\Apps\Teorema. Objetivo: Erdős #82, halving en hosts casi-extremales (EST_σ) y teorema de equivalencia. Esta ola 1 («Filtrar EST») ya fue entregada el 11/11 con 5 frentes Claude en local, sin gate multiagente. Tu encargo es de documentación: dejar el registro de la ola consistente, completo y verificable contra sus fuentes. No construís código ni corrés cómputo nuevo. #82 sigue abierto y nada sube de etiqueta sin gate.

Fuente estable: documentos/factory_2026-11-11/FACTORY.md, los informes A–E y documentos/factory_2026-11-11/CIERRE.md.

Alcance:
1. Leer FACTORY.md, los informes A–E y CIERRE.md completos.
2. Chequear que CIERRE.md refleje fielmente cada informe y corregir lo que no coincida:
   - A: gate del lema H_r con 0 bloqueantes, constantes mejoradas y teorema de equivalencia redactado.
   - B: adversario. EST quedó reformulada, no muerta.
   - C: reducción EST_σ ∧ Q ⟹ #82, con cláusula de spread en el descenso y Teorema U unificado.
   - D: censo exacto n≤10 en Julia. No separa por estructura. Q_t cíclico primo retiene 1/2 con F lineal.
   - E: lado positivo, que estaba pendiente de entrega al registrar.
3. Si el informe E ya está en la carpeta, incorporarlo al registro. Si no está, dejarlo marcado como pendiente. No inventes su contenido.
4. Listar en CIERRE.md, o en una nota hermana, las dudas abiertas y las afirmaciones que siguen sin gate, con la etiqueta real de cada una (redactada, sin gate, no verificada).

Logros que dan por terminada la ola:
- CIERRE.md es coherente con los informes A–E y deja constancia de que EST pasa a EST_σ.
- Cada resultado lleva su estado honesto. No hay etiquetas infladas.
- El estado de E (entregado o pendiente) está explícito.
- Quedan listadas las discrepancias encontradas y corregidas, y las preguntas abiertas.

Features y tareas:
- Verificación cruzada: tabla informe → afirmación clave → estado en CIERRE.md.
- Registro de E: incorporarlo o marcarlo pendiente.
- Lista de abiertos: qué falta gatear (equivalencia, reducción, teoremas A/U/B) sin adelantarse a las olas siguientes.

Fuera de alcance:
- Las olas 2 y 3 (recocido n=16–40, halving de R[G], testigo H_r heterogéneo, barrera para θ, gate multiagente).
- Cualquier uso de máquina Azure. La VM está sin definir.
- Reemplazar EST por EST_σ dentro de FACTORY.md (es la ola 2a).
- Git, commit, push y publicación.
- Editar AGENTS.md o MAPA.md.
- Cambiar etiquetas o declarar probado algo sin gate.

Archivos: documentos/factory_2026-11-11/CIERRE.md, más una nota nueva opcional en esa misma carpeta. Los informes A–E se leen y no se reescriben.

Pruebas focales: no hay tests de código. Verificá que cada número, constante, cota y rango (n≤10, θ=1/2) citado en CIERRE.md coincida con el informe de origen, y que los enlaces o rutas internas existan.

Objetivo de Factory: «Erdős #82: halving en hosts casi-extremales (EST_σ) y teorema de equivalencia». Ola 1: «Ola 1: filtrar EST (entregada 11/11)».
Informe obligatorio en `review/factory/ab6c5cbfba82-ola-1-a.md` (creá la carpeta si falta). Ahí listá lo hecho, las pruebas y lo pendiente, y declará cada prueba que corriste en una línea propia `PRUEBA: <comando>` (sin intérprete de shell; Factory las vuelve a correr al verificar, en este repo, con un tope de 5 minutos en total).
Cerrá el informe y tu respuesta final con `ESTADO: <tema> listo para integrar` cuando esté satisfecho el alcance autorizado de esta ola; si algo de ese alcance falta, con `ESTADO: <tema> bloqueado: <motivo>`. Los trabajos y comprobaciones fuera de alcance se declaran pendientes, sin convertirlos en bloqueos de lo entregado. Si el alcance prohíbe ejecutar verificaciones, avisá la contradicción a la coordinadora para definir una comprobación proporcional; no inventes comandos ni PASS.
Este encargo tiene contrato documental: el entregable es un documento. Declaralo en el informe con una línea `DOCUMENTO: <ruta relativa>` por archivo (tiene que existir y no estar vacío). No hace falta inventar una `PRUEBA:`; si declarás alguna, tiene que pasar.
Si al correr pruebas encontrás fallos que no causó tu cambio (de otro frente, previos o del entorno), no los des por buenos ni los omitas: informá cada uno en el informe en una línea propia `FALLO AJENO: <prueba> | <causa medida> | <cómo reproducirlo>` para la coordinadora, y no lo presentes como verde. No lo corrijas fuera de tus archivos.
Si dejás decisiones abiertas para Ariel, escribí cada una en el informe en una línea propia `DECISIÓN: <pregunta> | <opción recomendada> | <otra opción>` (podés sumar opciones con `|`): Factory se las muestra como tarjetas y la ola no se acepta hasta que elija. Agregá también `RESUMEN: <qué se entregó>` en una o dos líneas, en lenguaje simple y sin ids internos.
Git de sólo lectura está permitido para inspección y para las consultas internas del runner de pruebas (ls-files, rev-parse, diff, status, show, log). No hagas stage, commit, checkout, stash, pull, push, merge ni otras escrituras Git: las hace la coordinadora/Factory. Al aceptarse la ola Factory commitea todo lo pendiente del repo en una copia limpia y vuelve a correr tus `PRUEBA:` ahí. No dejes archivos temporales fuera de .temp/ ni de las carpetas ignoradas. En las `PRUEBA:` preferí `node node_modules/<paquete>/<bin>` (p. ej. `node node_modules/vitest/vitest.mjs run`) a `npx`: se corren sin intérprete de shell. Pytest: Factory prepara el padre de --basetemp dentro de la copia aislada. Los temporales ignorados son salidas; si una prueba necesita entradas, versionalas o preparalas explícitamente.
Si creás servidores de prueba, emuladores o AVD temporales, registralos al crearlos con `C:\Users\ArielLevy\AppData\Local\Python\pythoncore-3.15-64\python.exe D:\Apps\lienzo\lienzo\goals_factory_resources.py --repo D:\Apps\Teorema --goal ab6c5cbfba82a725448b33f3 --wave replan-c2e9ce8d55d52368 --kind <avd|emulator|test_server>`; para procesos agregá `--port <puerto propio>` si es servidor y `-- <ejecutable absoluto> <argumentos>`. El resultado da su carpeta temporal propia; el AVD se prepara allí. Un emulador puede usar un AVD ya preparado de esta misma ola con `--avd-resource <id devuelto>`. Factory detendrá su árbol y limpiará sus archivos después del commit. No se adoptan procesos existentes ni recursos sin recibo; nunca uses el 7321. Conservá informes y evidencia citada.
Verificada no es aceptada: la aceptación de la ola la da una persona.

## Última respuesta del frente

(sin respuesta registrada)

## Último pedido que recibió

(sin pedido)

## Archivos que tocó

(sin registro)

## Estado en Git

```
?? .temp/
?? review/


```
