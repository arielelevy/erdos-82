# Erdős Problem #82, en palabras

> **Texto anterior a diciembre de 2026.** Donde dice o supone «está abierta», ya no rige: Howe, Huffman, Kohlmeyer y
> Kruer dieron una prueba formal. El estado actual está en el [README](../README.es.md).

## El problema

Imaginá una fiesta con n personas. Algunas se conocen, otras no. Esto se puede dibujar como puntos (las personas) conectados con líneas (las relaciones). Eso es un grafo.

Ahora viene la pregunta interesante. Decimos que un grupo de personas dentro de la fiesta es "regular" si todas dentro del grupo conocen exactamente a la misma cantidad de personas del propio grupo. Por ejemplo, si tomo 5 personas y cada una conoce exactamente a 3 de las otras 4, ese grupo es regular.

La pregunta de Erdős, Fajtlowicz y Staton, planteada alrededor de 1980, es: **¿qué tan grande puedo garantizar que sea el grupo regular más grande, sin importar cómo sea la fiesta?**

Llamémosle F(n) al tamaño del grupo regular más grande que se garantiza en cualquier fiesta de n personas. La conjetura dice que F(n) crece más rápido que el logaritmo de n. En la práctica eso significa: a medida que la fiesta crece, los grupos regulares grandes son inevitables, y crecen relativamente rápido.

Hace unos 46 años que está abierto.

## Por qué es difícil

Sería fácil si pudiéramos asumir cosas sobre la fiesta. Por ejemplo, si supiéramos que todas las personas tienen aproximadamente la misma popularidad, hay técnicas para encontrar grupos regulares grandes. Pero el problema pide que valga **siempre**, sin importar cómo sea la fiesta. Hay fiestas raras —donde algunas personas son super populares y otras totalmente aisladas, donde hay grupos cerrados que se conocen entre sí pero nadie afuera, donde la red está armada para esquivar regularidad— y la respuesta tiene que valer para todas ellas.

Lo que se sabe de antes:

- **Cota inferior trivial**: cualquier fiesta de n personas tiene al menos un grupo regular de tamaño aproximadamente la mitad del logaritmo de n. Eso sale del teorema clásico de Ramsey.

- **Cota superior**: existen fiestas raras (construidas por Bollobás, después mejoradas por Alon, Krivelevich y Sudakov en 2008) donde el grupo regular más grande es aproximadamente la raíz cuadrada de n, multiplicado por una potencia chica del logaritmo.

Entre el "al menos logaritmo" y el "a lo sumo raíz cuadrada por algo", hay una brecha enorme. La conjetura dice que la realidad está más cerca del techo que del piso. Probarlo es lo abierto.

## Lo que hicimos

Trabajamos sobre el problema desde dos ángulos: matemático y computacional.

**Por el lado matemático**, demostramos tres resultados parciales. No resuelven la conjetura completa, pero la limitan a un caso específico.

El primer resultado se aplica a fiestas donde no hay tres personas mutuamente amigas (lo que en jerga se llama "sin triángulos"). Probamos que en estas fiestas, el grupo regular más grande crece al menos como raíz cuadrada de n por raíz cuadrada del logaritmo de n. Eso es bastante mejor que el logaritmo trivial.

El segundo resultado generaliza: si en la fiesta no hay r personas mutuamente conocidas (para algún r fijo), el grupo regular más grande crece como una potencia fraccionaria de n. Cuanto más grande es r (más permisiva la restricción), más chica la potencia, pero siempre es una potencia, no un logaritmo.

El tercer resultado es más interesante. Demuestra que la condición "fijo r" se puede aflojar: incluso si r crece con n —siempre que crezca lento, más lento que el logaritmo dividido por el logaritmo del logaritmo— la conclusión sigue valiendo. Eso significa que la conjetura completa solo necesita atacarse en un rango específico: las fiestas donde el grupo de mutuamente conocidos más grande crece muy rápido, comparable a un logaritmo o más.

Eso es lo que se llama una "reducción". No resolvimos el problema, pero lo hicimos más chico. Sabemos exactamente dónde vive la dificultad real.

**Por el lado computacional**, construimos las fiestas más raras conocidas (las construcciones de Bollobás-AKS) hasta n = 200 personas, y medimos exactamente el tamaño del grupo regular más grande en cada una. Para hacer esto usamos un solver de programación entera —un algoritmo que resuelve problemas combinatorios duros— que nos da el valor exacto en lugar de aproximaciones.

Lo que encontramos confirma computacionalmente que la conjetura es plausible: a medida que crece n, el cociente entre el tamaño del grupo regular y el logaritmo de n crece. De 3.3 en fiestas de 50 personas a 4.5 en fiestas de 200. No es prueba, pero es evidencia consistente.

## Por qué no resolvimos la conjetura completa

Hay un caso que las técnicas estándar no muerden. Es el caso donde la fiesta tiene grupos cerrados grandes (gente que se conoce mucho entre sí) y al mismo tiempo está distribuida de forma rara.

Evaluamos las tres herramientas más potentes de combinatoria moderna que aparecieron en las últimas dos décadas: una que se llama "elección dependiente aleatoria", otra que se llama "método de containers", y una tercera para grafos casi-aleatorios. Las tres se descartan, cada una por una razón estructural específica. La conclusión es: para resolver el caso difícil hace falta una idea genuinamente nueva, no una combinación de técnicas existentes.

Por eso lleva unos 46 años abierto.

## Lo que sigue

Tres direcciones posibles. La primera es publicar los resultados parciales, después de validar con los expertos del área que efectivamente son novedosos y no folklore conocido sin escribir. La segunda es seguir con el experimento computacional: en lugar de medir el grupo regular en fiestas conocidas, buscar fiestas nuevas donde el grupo regular sea sorprendentemente chico. Si encontramos una mejor que las conocidas, eso es una contribución concreta. La tercera —atacar el caso difícil— requiere colaboración con un experto activo en el área y probablemente meses de trabajo. No se hace en una sesión de chat.

Para alguien con curiosidad pero sin background técnico, esto es básicamente el panorama. El problema es chico de enunciar pero gigante de difícil. Hay avances parciales pero el corazón sigue intacto. Los matemáticos buenos del mundo lo saben y han intentado.

Lo que tiene de lindo: cualquier persona con paciencia puede entender qué se está preguntando. Lo que tiene de profundo: nadie puede contestarlo todavía.
