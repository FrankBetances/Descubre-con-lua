#!/usr/bin/env python3
"""Frases propias de cada cuento de la biblioteca (tarea 7, O-20261221-1).

Cuando dos cuentos decían la misma frase inglesa, el cuento posterior la cambia
por una frase de su propia historia, con las palabras de su lámina y su edad.
Formato: fichero|índice|camino|en|gl|es. Se aplica con --aplicar; --check
falla si alguna frase de la tabla no está en su sitio.
"""
import json
import sys
from pathlib import Path

BIB = Path(__file__).resolve().parents[2] / "assets/content/biblioteca"

TABLA = """
a|19|laminas/0/crowd/nivel1|Where is the apple in the straw? Touch it!|Onde está a mazá na palla? Tócaa!|¿Dónde está la manzana en la paja? ¡Tócala!
a|19|laminas/0/recast/linguaCasa|Yes! The apple! The apple in the straw!|Si! A mazá! A mazá na palla!|¡Sí! ¡La manzana! ¡La manzana en la paja!
a|22|laminas/2/crowd/nivel3|Do you eat apples on the train?|Comes mazás no tren?|¿Comes manzanas en el tren?
a|22|laminas/2/crowd/nivel1|Where is the apple on the train? Touch it!|Onde está a mazá no tren? Tócaa!|¿Dónde está la manzana en el tren? ¡Tócala!
a|12|laminas/1/crowd/nivel2|Can you hop like the boat? Hop, hop, stop!|Podes saltar coma o barco? Hop, hop, para!|¿Puedes saltar como el barco? ¡Hop, hop, para!
a|17|laminas/1/crowd/nivel2|Can you hop like a big drop? Plop, plop!|Podes saltar coma unha pinga grande? Plof, plof!|¿Puedes saltar como una gota grande? ¡Plof, plof!
a|22|laminas/1/crowd/nivel2|Can you hop like the train? Choo, choo, stop!|Podes saltar coma o tren? Chu, chu, para!|¿Puedes saltar como el tren? ¡Chu, chu, para!
b|17|laminas/2/crowd/nivel3|Do you have a box at home?|Tes unha caixa na casa?|¿Tienes una caja en casa?
a|9|laminas/1/crowd/nivel2|Can you walk your wet paws? Pat, pat, pat!|Podes camiñar coas patas molladas? Pat, pat, pat!|¿Puedes caminar con las patas mojadas? ¡Pat, pat, pat!
a|11|laminas/1/crowd/nivel2|Can you swim your fingers like the fish? Swim, swim!|Podes nadar cos dedos coma o peixe? Nada, nada!|¿Puedes nadar con los dedos como el pez? ¡Nada, nada!
a|15|laminas/1/crowd/nivel2|Can you walk your fingers to the stone? Tiptoe!|Podes camiñar cos dedos ata a pedra? De puntiñas!|¿Puedes caminar con los dedos hasta la piedra? ¡De puntillas!
b|2|laminas/1/crowd/nivel1|Where is the water for the hands? Touch it!|Onde está a auga para as mans? Tócaa!|¿Dónde está el agua para las manos? ¡Tócala!
a|8|laminas/1/crowd/nivel2|Can you splash like the thirsty sheep? Splash!|Podes chapotear coma a ovella con sede? Chap!|¿Puedes chapotear como la oveja con sed? ¡Chap!
a|8|laminas/1/recast/silencio|Look! The sheep and Lúa splash! Splash, splash!|Mira! A ovella e Lúa chapotean! Chap, chap!|¡Mira! ¡La oveja y Lúa chapotean! ¡Chap, chap!
a|12|laminas/1/crowd/nivel1|Where is the paper boat? Touch the boat!|Onde está o barco de papel? Toca o barco!|¿Dónde está el barco de papel? ¡Toca el barco!
a|13|laminas/1/crowd/nivel2|Can you fall like the leaf? Down, down, down!|Podes caer coma a folla? Abaixo, abaixo!|¿Puedes caer como la hoja? ¡Abajo, abajo!
b|16|laminas/2/crowd/nivel3|Do you sleep with a cat at home?|Ti dormes cun gato na casa?|¿Tú duermes con un gato en casa?
a|21|laminas/0/crowd/nivel2|Let's knock on the basket! Knock, knock! Tap!|Imos petar na cesta! Toc, toc! Tap!|¡Vamos a llamar a la cesta! ¡Toc, toc! ¡Tap!
a|23|laminas/2/crowd/nivel1|Where is the warm bread? Touch it!|Onde está o pan quente? Tócao!|¿Dónde está el pan caliente? ¡Tócalo!
b|2|laminas/2/crowd/nivel3|Do you wash your hands before you eat?|Lavas as mans antes de comer?|¿Te lavas las manos antes de comer?
b|4|laminas/1/crowd/nivel1|Where is the soap for the baby? Touch it!|Onde está o xabón para o bebé? Tócao!|¿Dónde está el jabón para el bebé? ¡Tócalo!
b|15|laminas/0/crowd/nivel3|Is your dog wet after the bath?|O teu can está mollado despois do baño?|¿Tu perro está mojado después del baño?
b|7|laminas/0/crowd/nivel1|Where is the towel up high? Touch it!|Onde está a toalla no alto? Tócaa!|¿Dónde está la toalla en lo alto? ¡Tócala!
b|3|laminas/0/lua|Oh! Mud on my hands! Wash, wash!|Oh! Barro nas mans! A lavar!|¡Oh! ¡Barro en mis manos! ¡A lavar!
b|8|laminas/0/crowd/nivel1|Where are the bubbles? Touch the bubbles!|Onde están as burbullas? Toca as burbullas!|¿Dónde están las burbujas? ¡Toca las burbujas!
b|3|laminas/2/recast/aproximacion|Yes, wash! Wash the mud off!|Si, lavar! Lava o barro!|¡Sí, lavar! ¡Lava el barro!
b|10|laminas/1/crowd/nivel2|Run like the dog! Run, run... stop!|Corre coma o can! Corre, corre... para!|¡Corre como el perro! Corre, corre... ¡para!
b|8|laminas/0/crowd/nivel2|Rub, rub, rub! Make big bubbles!|Frega, frega, frega! Fai burbullas grandes!|¡Frota, frota, frota! ¡Haz burbujas grandes!
b|8|laminas/0/recast/aproximacion|Yes, rub! Bubbles fly up!|Si, fregar! As burbullas voan!|¡Sí, frotar! ¡Las burbujas vuelan!
b|14|laminas/0/crowd/nivel1|Where is Lúa running? Touch Lúa!|Por onde corre Lúa? Toca a Lúa!|¿Por dónde corre Lúa? ¡Toca a Lúa!
b|22|laminas/0/crowd/nivel1|Where is Lúa at the gate? Touch Lúa!|Onde está Lúa na cancela? Toca a Lúa!|¿Dónde está Lúa en la valla? ¡Toca a Lúa!
b|9|laminas/1/crowd/nivel2|Tiptoe! The cat is sleepy! Shh, shh!|Paseniño! O gato ten sono! Shh, shh!|¡De puntillas! ¡El gato tiene sueño! ¡Shh, shh!
b|13|laminas/1/crowd/nivel2|Tiptoe to the toy dog! Tiptoe, tiptoe!|Paseniño ata o can de trapo! Paseniño!|¡De puntillas hasta el perro de trapo! ¡De puntillas!
b|24|laminas/1/crowd/nivel2|Tiptoe after the ball! Stop, ball!|Paseniño tras a pelota! Para, pelota!|¡De puntillas tras la pelota! ¡Para, pelota!
b|18|laminas/1/crowd/nivel2|Stretch up high to the top of the slide!|Estírate ben alto ata o tobogán!|¡Estírate bien alto hasta el tobogán!
b|16|laminas/0/crowd/nivel1|Where is the cat in the straw? Touch it!|Onde está o gato na palla? Tócao!|¿Dónde está el gato en la paja? ¡Tócalo!
b|11|laminas/0/crowd/nivel1|Where is the dog? Stop, dog! Touch it!|Onde está o can? Para, can! Tócao!|¿Dónde está el perro? ¡Para, perro! ¡Tócalo!
b|15|laminas/0/crowd/nivel1|Where is the wet dog? Touch the dog!|Onde está o can mollado? Toca o can!|¿Dónde está el perro mojado? ¡Toca al perro!
b|19|laminas/0/crowd/nivel1|Where is the snack box? Touch it!|Onde está a caixa da merenda? Tócaa!|¿Dónde está la caja de la merienda? ¡Tócala!
b|20|laminas/1/crowd/nivel1|Where is the box under the blanket? Touch it!|Onde está a caixa baixo a manta? Tócaa!|¿Dónde está la caja bajo la manta? ¡Tócala!
b|23|laminas/0/crowd/nivel1|Clap! Where is the box? Touch the box!|Palmas! Onde está a caixa? Toca a caixa!|¡Palmas! ¿Dónde está la caja? ¡Toca la caja!
b|23|laminas/0/recast/linguaCasa|Yes, a box! Clap, clap, box!|Si, unha caixa! Plas, plas, caixa!|¡Sí, una caja! ¡Plas, plas, caja!
b|18|laminas/0/crowd/nivel1|Where is the ball on the slide? Touch it!|Onde está a pelota no tobogán? Tócaa!|¿Dónde está la pelota en el tobogán? ¡Tócala!
b|21|laminas/0/crowd/nivel1|Where is the ball in the water? Touch it!|Onde está a pelota na auga? Tócaa!|¿Dónde está la pelota en el agua? ¡Tócala!
b|24|laminas/0/crowd/nivel1|Where is the ball rolling? Touch the ball!|Por onde rola a pelota? Toca a pelota!|¿Por dónde rueda la pelota? ¡Toca la pelota!
b|21|laminas/2/recast/aproximacion|Yes, go! Float, ball, float!|Si, vai! Flota, pelota, flota!|¡Sí, va! ¡Flota, pelota, flota!
b|21|laminas/0/recast/aproximacion|Yes, ball! The ball is in the water!|Si, pelota! A pelota está na auga!|¡Sí, pelota! ¡La pelota está en el agua!
c|12|laminas/0/recast/aproximacion|Hungry! Yes, Lúa needs her spoon.|Fame! Si, Lúa precisa a súa culler.|¡Hambre! Sí, Lúa necesita su cuchara.
c|18|laminas/1/recast/aproximacion|Tiptoe! Yes, Lúa carries the tray on tiptoe.|De puntas! Si, Lúa leva a bandexa de puntas.|¡De puntillas! Sí, Lúa lleva la bandeja de puntillas.
d|20|laminas/3/crowd/nivel3|What do you pack in your suitcase for a holiday?|Que metes na maleta para as vacacións?|¿Qué metes en la maleta para las vacaciones?
c|20|laminas/1/crowd/nivel1|Look closely! Which leg is hurt? Touch the dog's leg!|Mira ben! Que pata está ferida? Tócalle a pata ao can!|¡Mira bien! ¿Qué pata está herida? ¡Tócale la pata al perro!
d|11|laminas/0/recast/linguaCasa|Yes, yellow! Mix bright yellow with blue for green.|Si, amarelo! Mestura amarelo vivo con azul para o verde.|¡Sí, amarillo! Mezcla amarillo vivo con azul para el verde.
"""


def filas():
    for linea in TABLA.strip().splitlines():
        f, i, camino, en, gl, es = linea.split("|")
        yield f, int(i), [int(c) if c.isdigit() else c for c in camino.split("/")], en, gl, es


def main() -> int:
    aplicar = "--aplicar" in sys.argv
    datos = {f: json.loads((BIB / f"his_{f}.json").read_text(encoding="utf-8")) for f in "abcd"}
    mal = 0
    for f, i, camino, en, gl, es in filas():
        nodo = datos[f][i]
        for c in camino:
            nodo = nodo[c]
        if aplicar:
            nodo.update(en=en, gl=gl, es=es)
        elif nodo.get("en") != en:
            print(f"FALLO: his_{f}.json#{i}/{'/'.join(map(str, camino))} no dice «{en}»")
            mal += 1
    if aplicar:
        for f, d in datos.items():
            (BIB / f"his_{f}.json").write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("OK: frases propias de la biblioteca" if not mal else f"FALLO: {mal}")
    return 1 if mal else 0


if __name__ == "__main__":
    sys.exit(main())
