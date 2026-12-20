#!/usr/bin/env python3
"""Frases de Lúa de los microcuentos solo con palabras del núcleo de su unidad.

    python3 tools/curriculo/microcuentos_de_su_edad.py

O-20261220-2: las unidades de 2 a 6 perdieron las palabras de fuera de edad
(tools/curriculo/unidades_de_su_edad.py) y lo que dice Lúa en el microcuento
tiene que salir de su núcleo (tools/check_microcuentos.py). Estas son las frases
reescritas, en inglés y con su significado en gallego y castellano para el doble
toque. Cambia registro/frases_lua.json (la fuente) y añade el significado;
después: python3 tools/xera_rexistro_frases.py. Idempotente.
"""
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
LUA = RAIZ / "assets/content/registro/frases_lua.json"
SIG = RAIZ / "assets/content/significados/significados.json"

NOVAS = {
    "frase.lua.2_3.01.2": ("Everybody sit down! Hello, friend!", "Todos sentados! Ola, amigo!", "¡Todos sentados! ¡Hola, amigo!"),
    "frase.lua.2_3.02.2": ("Knee! Shake your hands! Dance!", "Xeonllo! Abanea as mans! Baila!", "¡Rodilla! ¡Sacude las manos! ¡Baila!"),
    "frase.lua.2_3.03.1": ("Crunch your leaves! Crunch!", "Fai renxer as follas! Cranch!", "¡Haz crujir las hojas! ¡Cranch!"),
    "frase.lua.2_3.03.3": ("Crunch, crunch! The ground!", "Cranch, cranch! O chan!", "¡Cranch, cranch! ¡El suelo!"),
    "frase.lua.2_3.04.2": ("Quiet bells… sleep, sleep.", "Campás baixiño… durme, durme.", "Campanas bajito… duerme, duerme."),
    "frase.lua.2_3.04.3": ("Wake up! Wake up! Loud bells!", "Esperta! Esperta! Campás fortes!", "¡Despierta! ¡Despierta! ¡Campanas fuertes!"),
    "frase.lua.2_3.05.1": ("Put on your coat! Your coat!", "Ponte o abrigo! O teu abrigo!", "¡Ponte el abrigo! ¡Tu abrigo!"),
    "frase.lua.2_3.05.2": ("Oh! Your boots! Stomp in the puddles!", "Oh! As túas botas! Pisa nos charcos!", "¡Oh! ¡Tus botas! ¡Pisa en los charcos!"),
    "frase.lua.2_3.06.1": ("Fly like a bird! Fly, fly!", "Voa coma un paxaro! Voa, voa!", "¡Vuela como un pájaro! ¡Vuela, vuela!"),
    "frase.lua.2_3.07.2": ("Red… a circle! Oh, no!", "Vermello… un círculo! Oh, non!", "Rojo… ¡un círculo! ¡Oh, no!"),
    "frase.lua.2_3.07.3": ("A red tomato! A circle!", "Un tomate vermello! Un círculo!", "¡Un tomate rojo! ¡Un círculo!"),
    "frase.lua.2_3.08.2": ("Spring! Big bright flowers!", "Primavera! Flores grandes e brillantes!", "¡Primavera! ¡Flores grandes y brillantes!"),
    "frase.lua.2_3.09.2": ("Rub, wash! Wash your belly!", "Frota, lava! Lava a barriga!", "¡Frota, lava! ¡Lávate la barriga!"),
    "frase.lua.2_3.09.3": ("Dry your toes! Dry, dry!", "Seca os dedos dos pés! Seca, seca!", "¡Sécate los dedos de los pies! ¡Seca, seca!"),
    "frase.lua.2_3.10.3": ("Giant waves! Little fish swimming!", "Ondas xigantes! Peixiños nadando!", "¡Olas gigantes! ¡Pececitos nadando!"),
    "frase.lua.3_4.02.1": ("A leaf! Pick up the leaf!", "Unha folla! Colle a folla!", "¡Una hoja! ¡Recoge la hoja!"),
    "frase.lua.3_4.02.2": ("Blow, blow! The leaf!", "Sopra, sopra! A folla!", "¡Sopla, sopla! ¡La hoja!"),
    "frase.lua.3_4.03.2": ("Roll, roll… the chestnut!", "Rola, rola… a castaña!", "Rueda, rueda… ¡la castaña!"),
    "frase.lua.3_4.04.2": ("Light… light… snow.", "Lixeiro… lixeiro… neve.", "Ligero… ligero… nieve."),
    "frase.lua.3_4.05.1": ("Rain! My umbrella!", "Choiva! O meu paraugas!", "¡Lluvia! ¡Mi paraguas!"),
    "frase.lua.3_4.07.2": ("A small seed! Draw a line!", "Unha semente pequena! Debuxa unha liña!", "¡Una semilla pequeña! ¡Dibuja una línea!"),
    "frase.lua.3_4.08.1": ("A horse! Walk, horse, walk!", "Un cabalo! Camiña, cabalo, camiña!", "¡Un caballo! ¡Camina, caballo, camina!"),
    "frase.lua.3_4.09.1": ("Clap, clap! Clap high!", "Palmas, palmas! Palmas arriba!", "¡Palmas, palmas! ¡Palmas arriba!"),
    "frase.lua.3_4.10.1": ("A boat! A fish! The ocean!", "Un barco! Un peixe! O océano!", "¡Un barco! ¡Un pez! ¡El océano!"),
    "frase.lua.3_4.10.2": ("The ocean! Oh no, the shell!", "O océano! Oh, non, a cuncha!", "¡El océano! ¡Oh, no, la concha!"),
    "frase.lua.4_5.01.1": ("Oh! The bear! Freeze!", "Oh! O oso! Quietos!", "¡Oh! ¡El oso! ¡Quietos!"),
    "frase.lua.4_5.01.2": ("Put your feet into the boots… school!", "Mete os pés nas botas… á escola!", "Mete los pies en las botas… ¡a la escuela!"),
    "frase.lua.4_5.02.1": ("The chestnut! Hide, quick!", "A castaña! Escóndete, rápido!", "¡La castaña! ¡Escóndete, rápido!"),
    "frase.lua.4_5.02.3": ("Climb! Climb quickly!", "Rubir! Rube rápido!", "¡Trepa! ¡Trepa rápido!"),
    "frase.lua.4_5.02.4": ("A chestnut! Careful, careful!", "Unha castaña! Con coidado, con coidado!", "¡Una castaña! ¡Con cuidado, con cuidado!"),
    "frase.lua.4_5.03.1": ("Oh! A chestnut! The mountain!", "Oh! Unha castaña! O monte!", "¡Oh! ¡Una castaña! ¡El monte!"),
    "frase.lua.4_5.03.2": ("Oh no! The chestnut rolls!", "Oh, non! A castaña rola!", "¡Oh, no! ¡La castaña rueda!"),
    "frase.lua.4_5.03.3": ("First we roll, then we dance!", "Primeiro rolamos, despois bailamos!", "¡Primero rodamos, después bailamos!"),
    "frase.lua.4_5.03.4": ("Chestnuts! Dance, village, dance!", "Castañas! Baila, aldea, baila!", "¡Castañas! ¡Baila, aldea, baila!"),
    "frase.lua.4_5.04.2": ("I put on my boots because it is winter!", "Póñome as botas porque é inverno!", "¡Me pongo las botas porque es invierno!"),
    "frase.lua.4_5.04.4": ("A bright sun! Bright, bright!", "Un sol brillante! Brillante, brillante!", "¡Un sol brillante! ¡Brillante, brillante!"),
    "frase.lua.4_5.06.1": ("A clown! A furry clown!", "Un pallaso! Un pallaso peludo!", "¡Un payaso! ¡Un payaso peludo!"),
    "frase.lua.4_5.06.2": ("We walk across the bridge!", "Cruzamos a ponte camiñando!", "¡Cruzamos el puente caminando!"),
    "frase.lua.4_5.06.3": ("Dark… tall… horses!", "Escuros… altos… cabalos!", "Oscuros… altos… ¡caballos!"),
    "frase.lua.4_5.06.4": ("The theatre! Horses, horses!", "O teatro! Cabalos, cabalos!", "¡El teatro! ¡Caballos, caballos!"),
    "frase.lua.4_5.07.3": ("Fly, bee! The red flower!", "Voa, abella! A flor vermella!", "¡Vuela, abeja! ¡La flor roja!"),
    "frase.lua.4_5.07.4": ("Delicious sugar… now sleep, bee.", "Azucre delicioso… agora durme, abella.", "Azúcar delicioso… ahora duerme, abeja."),
    "frase.lua.4_5.08.2": ("Walk, because the sheep is sleeping!", "Camiña, que a ovella está durmindo!", "¡Camina, que la oveja está durmiendo!"),
    "frase.lua.4_5.08.3": ("Deep sleep… the sheep!", "Sono profundo… a ovella!", "Sueño profundo… ¡la oveja!"),
    "frase.lua.4_5.08.4": ("Steady… sleep, sheep, sleep.", "Tranquila… durme, ovella, durme.", "Tranquila… duerme, oveja, duerme."),
    "frase.lua.4_5.09.2": ("Help! Pull, pull!", "Axuda! Tira, tira!", "¡Ayuda! ¡Tira, tira!"),
    "frase.lua.4_5.09.3": ("Whisper… whisper! Help!", "Susurra… susurra! Axuda!", "Susurra… ¡susurra! ¡Ayuda!"),
    "frase.lua.4_5.10.1": ("The sea… and a fish!", "O mar… e un peixe!", "El mar… ¡y un pez!"),
    "frase.lua.4_5.10.2": ("Shake! Fast sea!", "Abanea! Mar rápido!", "¡Sacude! ¡Mar rápido!"),
    "frase.lua.4_5.10.3": ("Fast fish! Shake, shake!", "Peixe rápido! Abanea, abanea!", "¡Pez rápido! ¡Sacude, sacude!"),
    "frase.lua.4_5.10.4": ("The last fish… sleep, fish.", "O último peixe… durme, peixe.", "El último pez… duerme, pez."),
    "frase.lua.5_6.01.2": ("Sit, Lúa! Sit!", "Senta, Lúa! Senta!", "¡Siéntate, Lúa! ¡Siéntate!"),
    "frase.lua.5_6.01.3": ("The coat! My green coat!", "O abrigo! O meu abrigo verde!", "¡El abrigo! ¡Mi abrigo verde!"),
    "frase.lua.5_6.02.1": ("A leaf, a friend! See?", "Unha folla, un amigo! Ves?", "¡Una hoja, un amigo! ¿Ves?"),
    "frase.lua.5_6.02.2": ("A brown leaf! Jump, jump into the boots!", "Unha folla marrón! Salta, salta dentro das botas!", "¡Una hoja marrón! ¡Salta, salta dentro de las botas!"),
    "frase.lua.5_6.02.3": ("Count, friend! See the leaf?", "Conta, amigo! Ves a folla?", "¡Cuenta, amigo! ¿Ves la hoja?"),
    "frase.lua.5_6.02.4": ("Jump, friend! Jump, jump!", "Salta, amigo! Salta, salta!", "¡Salta, amigo! ¡Salta, salta!"),
    "frase.lua.5_6.03.1": ("Oh! Find the chestnut!", "Oh! Atopa a castaña!", "¡Oh! ¡Encuentra la castaña!"),
    "frase.lua.5_6.03.3": ("Round and cold… a chestnut!", "Redonda e fría… unha castaña!", "Redonda y fría… ¡una castaña!"),
    "frase.lua.5_6.03.4": ("Compare the chestnuts! Round, round!", "Compara as castañas! Redondas, redondas!", "¡Compara las castañas! ¡Redondas, redondas!"),
    "frase.lua.5_6.04.1": ("A light! Light, light!", "Unha luz! Luz, luz!", "¡Una luz! ¡Luz, luz!"),
    "frase.lua.5_6.04.2": ("Slow, slow… walk.", "Amodo, amodo… camiña.", "Despacio, despacio… camina."),
    "frase.lua.5_6.04.3": ("We walk across the bridge… left!", "Cruzamos a ponte camiñando… á esquerda!", "Cruzamos el puente caminando… ¡a la izquierda!"),
    "frase.lua.5_6.04.4": ("Here! A light! Far, far!", "Aquí! Unha luz! Lonxe, lonxe!", "¡Aquí! ¡Una luz! ¡Lejos, lejos!"),
    "frase.lua.5_6.05.2": ("Cold water… careful, careful!", "Auga fría… con coidado, con coidado!", "Agua fría… ¡con cuidado, con cuidado!"),
    "frase.lua.5_6.05.3": ("Careful… the blue water!", "Con coidado… a auga azul!", "Con cuidado… ¡el agua azul!"),
    "frase.lua.5_6.06.1": ("A costume! A funny costume!", "Un disfrace! Un disfrace divertido!", "¡Un disfraz! ¡Un disfraz divertido!"),
    "frase.lua.5_6.06.2": ("Left! Low! Same shape!", "Esquerda! Abaixo! A mesma forma!", "¡Izquierda! ¡Abajo! ¡La misma forma!"),
    "frase.lua.5_6.06.3": ("Opposite! Low… low!", "Ao contrario! Abaixo… abaixo!", "¡Al contrario! Abajo… ¡abajo!"),
    "frase.lua.5_6.06.4": ("First a joke, then we eat!", "Primeiro unha broma, despois comemos!", "¡Primero una broma, después comemos!"),
    "frase.lua.5_6.07.1": ("A brown seed… and a small seed!", "Unha semente marrón… e unha semente pequena!", "Una semilla marrón… ¡y una semilla pequeña!"),
    "frase.lua.5_6.07.2": ("Fill it! A big seed!", "Éncheo! Unha semente grande!", "¡Llénalo! ¡Una semilla grande!"),
    "frase.lua.5_6.07.3": ("It is raining! Big seed, small seed!", "Está chovendo! Semente grande, semente pequena!", "¡Está lloviendo! ¡Semilla grande, semilla pequeña!"),
    "frase.lua.5_6.07.4": ("A small seed… now big!", "Unha semente pequena… agora grande!", "Una semilla pequeña… ¡ahora grande!"),
    "frase.lua.5_6.08.1": ("Hide, Lúa! Hide!", "Escóndete, Lúa! Escóndete!", "¡Escóndete, Lúa! ¡Escóndete!"),
    "frase.lua.5_6.08.2": ("Dark! A green snake!", "Escuro! Unha serpe verde!", "¡Oscuro! ¡Una serpiente verde!"),
    "frase.lua.5_6.08.3": ("Hide, snake! Protect!", "Escóndete, serpe! Protexe!", "¡Escóndete, serpiente! ¡Protege!"),
    "frase.lua.5_6.08.4": ("Oh! The snake is alive!", "Oh! A serpe está viva!", "¡Oh! ¡La serpiente está viva!"),
    "frase.lua.5_6.09.1": ("Clap, clap! A pattern!", "Palmas, palmas! Unha secuencia!", "¡Palmas, palmas! ¡Una secuencia!"),
    "frase.lua.5_6.09.2": ("Jump, jump… oh, no! Worried!", "Salta, salta… oh, non! Preocupados!", "Salta, salta… ¡oh, no! ¡Preocupados!"),
    "frase.lua.5_6.09.3": ("First we clap, then we jump!", "Primeiro palmas, despois saltamos!", "¡Primero palmas, después saltamos!"),
    "frase.lua.5_6.09.4": ("A circle! Clap, clap, jump!", "Un círculo! Palmas, palmas, salto!", "¡Un círculo! ¡Palmas, palmas, salto!"),
    "frase.lua.5_6.10.1": ("The sea… the blue sea!", "O mar… o mar azul!", "El mar… ¡el mar azul!"),
    "frase.lua.5_6.10.2": ("Oh, a shell! A white shell!", "Oh, unha cuncha! Unha cuncha branca!", "¡Oh, una concha! ¡Una concha blanca!"),
    "frase.lua.5_6.10.4": ("A white shell… proud!", "Unha cuncha branca… orgullosos!", "Una concha blanca… ¡orgullosos!"),
}


def main() -> int:
    orix = LUA.read_text(encoding="utf-8")
    d = json.loads(orix)
    feitas = 0
    for f in d["frases"]:
        if f["id"] in NOVAS and f["en"] != NOVAS[f["id"]][0]:
            f["en"] = NOVAS[f["id"]][0]
            feitas += 1
    sangria = 2 if '\n  "' in orix[:200] else 1
    LUA.write_text(json.dumps(d, ensure_ascii=False, indent=sangria) + "\n", encoding="utf-8")
    so = SIG.read_text(encoding="utf-8")
    s = json.loads(so)
    for en, gl, es in NOVAS.values():
        s["significados"].setdefault(en, {"gl": gl, "es": es})
    SIG.write_text(json.dumps(s, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{feitas} frases de Lúa reescritas")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
