# Reglas de los dibujos de los cuentos

Lee antes, enteros: tools/contos_figuras.py (las figuras: personas, bebés, animales, sitios y cosas), tools/draw_contos_refeitos.py (las ayudas p, lp, xirar, brazo, chao) y tools/debuxos_02_c.py (cómo se compone un cuento). Mira las hojas de docs/capturas/hojas y las de docs/capturas/contos-3a4-es-01.webp en adelante: ese es el nivel.

## Salida
Un fichero tools/debuxos_<edad>_<letra>.py (el nombre lo dice el encargo). Empieza con `from draw_contos_refeitos import *` y los nombres con guion bajo que hagan falta; una función por página, conto_001_s1_1(), con el id entero del cuento; al final ESCENAS = {"conto_001_s1_1": (función, "nota en gallego de una frase")}. Piezas que se vayan a repetir, al final de contos_figuras.py; no cambies las que hay. Sin azar. Los ficheros debuxos_*.py se recogen solos.

## El dibujo cuenta su página
1. Tapando el texto se entiende lo que pasa: una sola acción, grande, en el centro. Las manos tocan de verdad lo que dicen tocar, los ojos miran a lo que importa, la cara dice lo que siente.
2. Lo que pide «sinalar» está y se encuentra a la primera; lo que pregunta «explicar» se deduce; lo que las misiones mandan buscar en un dibujo está en él.
3. El «debuxo» es la guía, pero manda el texto de la página.
4. Las cantidades del texto se cumplen contadas: si dice tres lenguas, se ven tres. Lo enorme, lo pequeño y lo último se ven así a la primera.
5. Una criatura mide de 50 a 62 de alto, un bebé de 34 a 44, una persona adulta de 74 a 90. Como mucho cuatro personajes, separados, sin taparse la cara ni mezclar los brazos.
6. La misma persona, idéntica en todas sus páginas y cuentos: su aspecto se define una vez con su nombre (UXIA = dict(…)). Mira tools/encargo_cuentos/personajes.
7. Lúa es siempre lua_icona, tal cual, con cualquier pose que tenga. Ningún otro gato se le parece.
8. Nada que se sostenga tapa una cara; una marca o un dedo nunca cae sobre un ojo; nada flota ni se corta por el borde por descuido.
9. Cada cuento, su sitio y su paleta. No todo es pared, ventana y alfombra: la cocina, el patio o la calle se reconocen. Dentro del cuento cambia el encuadre: más cerca, más lejos.
10. Sin texto escrito. Los globos de pensar, solo si la historia los necesita, y sin montarse con nadie.
11. Nada que un niño pueda imitar con riesgo.

## Cómo se ven
Escribes el código y subes. GitHub pinta los dibujos y deja una hoja por cuento en docs/capturas/hojas. Traes la rama, abres cada hoja y la miras: lo torcido, tapado, flotando o que no se entienda se corrige y se vuelve a subir. Dos vueltas por cuento como mínimo.

## Lo aprendido en el encargo 01
- Ningún brazo mide más que la persona que lo lleva: si no llega, se acerca la persona a la cosa. El dedo que señala es corto (como mucho medio antebrazo) y nunca cruza una cara, ni la de una foto.
- Barba, bigote, hocico y lengua van centrados en la cara y pegados a la boca, no a un lado ni por debajo de la barbilla.
- Quien se agacha o gatea va de perfil, con la cabeza a la vista; nunca de espaldas ni del revés.
- Lúa no se gira ni se le añade una segunda cola por delante de la cara. Si una pose no existe, se cuenta con una que sí exista.
- Dos personas juntas: la de detrás asoma la cara entera.
- Pies y muñecos enteros dentro del dibujo, salvo en un primer plano.

## Lo aprendido en el encargo 02
- Cada persona se reconoce por lo que es: la abuela y el abuelo, con canas; mamá, la tía y la maestra, con melena, moño o coleta bien visibles; papá, el tío y el abuelo, con pelo corto. Nadie parece otro.
- La barba es una franja corta en la barbilla, separada del pelo por las orejas. Nunca un anillo alrededor de la cara: parece un mono.
- Cuenta las manos antes de entregar: dos por persona, ni una más, y la manopla va en el sitio de la mano.
- Una criatura en las rodillas va sentada encima, de frente, con la persona mayor detrás y la cara de las dos a la vista; las piernas de la mayor bajan por delante. Nada de tubos sueltos.
- Nada tira de algo atado al cuello de nadie.

## Lo aprendido en el encargo 03
- Cuenta también las piernas: dos por persona. La persona sentada con una criatura encima solo tiene las dos que bajan por delante.
- Chsss es un dedo de pie, recto, delante de los labios. No cruza la nariz.
- Nada de velas ni fuego cerca de una criatura: lámpara.
- Los ruidos se dibujan con rayas u ondas, nunca con letras ni algo que lo parezca.
- No todos los sillones son iguales: si el cuento lo permite, cambia la postura de una página a otra (en brazos, en el suelo, de pie).

## Lo aprendido en el encargo 05
La forma estaba bien y la historia no. Antes de dar por buena una página, mira solo el dibujo y contesta:
1. ¿Se puede hacer lo que pide «sinalar»? Lo que hay que tocar o imitar está entero, sin nada delante.
2. ¿Se puede contestar «explicar» sin leer el texto?
3. ¿La cara siente lo que dice el texto? Si protesta o se asusta, no se ríe.
4. Si el texto dice que algo está escondido, no se ve. Si dice que está mojado, tapado o lleno de espuma, se ve.
5. Lo que cae, cae encima de lo que toca; lo que se coge, está en la mano; lo que se entierra, está dentro.
Si una respuesta es no, se corrige antes de subir la vuelta siguiente.
