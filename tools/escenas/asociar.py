"""Tarea 6 de docs/PENDIENTES.md: aprendizaje significativo y asociativo.

En cada escena, un sustantivo queda unido a un verbo (lo que hace o lo que se
hace con él) y a un adjetivo (cómo es), con una frase inglesa que lo dice. Las
palabras salen de la escena o de la lista de su propia semana, con lámina.
Formato: «escena: sustantivo>tipo>palabra|frase inglesa». tools/gen_escenas.py
añade la conexión y una pregunta de tocar la palabra, y falla si la frase no
nombra las dos palabras o si una no tiene lámina.
"""

ASOCIA = """
0_2.setembro.s1: baby>accion>smile|The baby can smile.
0_2.setembro.s1: baby>sensacion>cheerful|A cheerful baby.
0_2.setembro.s2: baby>sensacion>glad|The baby is glad.
0_2.setembro.s3: face>sensacion>happy|A happy face.
0_2.outubro.s1: mouth>accion>yawn|The mouth can yawn.
0_2.outubro.s1: nose>color>rosy|A rosy nose.
0_2.outubro.s2: teddy>accion>hug|Hug the teddy.
0_2.outubro.s3: face>sensacion>wide-eyed|A wide-eyed face.
0_2.outubro.s4: feet>sensacion>wiggly|Wiggly feet.
0_2.novembro.s1: stone>accion>scrunch|Scrunch the stone in your hand.
0_2.novembro.s2: leaf>accion>float down|The leaf can float down.
0_2.novembro.s3: chestnut>accion>share out|Share out the chestnut.
0_2.novembro.s4: box>sensacion>wobbly jelly|A box with wobbly jelly.
0_2.decembro.s1: hands>accion>rub hands|Cold hands? Rub hands.
0_2.decembro.s2: blanket>sensacion>snuggly|A snuggly blanket.
0_2.decembro.s3: light>accion>switch on|Switch on the light.
0_2.decembro.s3: star>sensacion>twinkly|A twinkly star.
0_2.decembro.s4: star>sensacion>sparkly|A sparkly star.
0_2.xaneiro.s1: cat>sensacion>purring|A purring cat.
0_2.xaneiro.s2: sheep>accion>trot|The sheep can trot.
0_2.xaneiro.s2: duck>sensacion>noisy farm|A duck on the noisy farm.
0_2.xaneiro.s3: bird>sensacion>chirpy|A chirpy bird.
0_2.xaneiro.s4: moon>sensacion>dreamy|A dreamy moon.
0_2.febreiro.s2: teddy>sensacion>bouncy|A bouncy teddy.
0_2.febreiro.s3: teddy>accion>peek out|The teddy can peek out.
0_2.febreiro.s3: box>sensacion>hidden away|A teddy hidden away in the box.
0_2.febreiro.s4: bell>sensacion>tinkly|A tinkly bell.
0_2.marzo.s1: ball>accion>toss|Toss the ball.
0_2.marzo.s2: banana>accion>mash|Mash the banana.
0_2.marzo.s3: ball>sensacion>rolling|A rolling ball.
0_2.marzo.s4: apple>accion>smell it|An apple! Smell it.
0_2.abril.s3: seed>sensacion>sprouting|A sprouting seed.
0_2.abril.s4: drum>accion>drum fingers|Drum fingers on the drum.
0_2.maio.s2: towel>accion>pat dry|Pat dry with the towel.
0_2.maio.s3: towel>accion>dry off|Dry off with the towel.
0_2.maio.s4: bubbles>sensacion>floating|Floating bubbles.
0_2.xuno.s1: sea>sensacion>sparkling sea|Look at the sparkling sea.
0_2.xuno.s4: teddy>sensacion>treasured|A treasured teddy.
2_3.setembro.s1: bag>accion>hang up|Hang up the bag.
2_3.setembro.s1: bag>sensacion>neat|A neat bag.
2_3.outubro.s1: legs>sensacion>springy legs|Jump with springy legs.
2_3.outubro.s2: wheel>sensacion>whirling|A whirling wheel.
2_3.outubro.s3: feet>accion>run|Run on your feet.
2_3.outubro.s3: feet>sensacion>slow|Slow feet, slow walk.
2_3.outubro.s4: feet>sensacion>stomping|Stomping feet.
2_3.decembro.s2: cloud>accion>rumble|The grey cloud can rumble.
2_3.decembro.s3: coat>accion>zip up|Zip up the coat.
2_3.decembro.s3: scarf>sensacion>chunky|A chunky scarf.
2_3.xaneiro.s1: bus>sensacion>bumpy ride|A bumpy ride on the bus.
2_3.xaneiro.s2: car>accion>slow down|The car can slow down.
2_3.xaneiro.s3: street>sensacion>busy street|A busy street with a shop.
2_3.xaneiro.s3: bread>accion>buy bread|Buy bread at the shop.
2_3.xaneiro.s4: boat>sensacion>floating boat|A floating boat on the sea.
2_3.febreiro.s1: cat>accion>pounce|The cat can pounce.
2_3.febreiro.s2: monkey>accion>peer|The monkey can peer down from the tree.
2_3.febreiro.s2: tree>sensacion>leafy jungle|A tree in the leafy jungle.
2_3.febreiro.s3: penguin>accion>waddle along|The penguin can waddle along.
2_3.febreiro.s4: duck>accion>flap wings|The duck can flap wings.
2_3.febreiro.s4: horse>sensacion>dressed up|A horse dressed up for the parade.
2_3.marzo.s1: star>accion>trace around|Trace around the star.
2_3.marzo.s2: banana>accion>slice|Slice the banana.
2_3.marzo.s3: ball>sensacion>hollow|A hollow ball.
2_3.marzo.s4: cake>accion>say please|Cake? Say please.
2_3.abril.s2: bird>sensacion>feathered|A feathered bird.
2_3.abril.s3: baby>sensacion>quiet|A quiet baby.
2_3.abril.s4: chick>accion>keep warm|Keep warm, little chick: the hen is here.
2_3.maio.s2: teeth>sensacion>sparkly teeth|Brush for sparkly teeth.
2_3.xuno.s1: boat>sensacion>choppy|A boat on the choppy sea.
2_3.xuno.s3: shell>sensacion>ridged|A ridged shell.
2_3.xuno.s4: friend>accion>wave goodbye|Wave goodbye to a friend.
2_3.xuno.s4: sun>sensacion>sunny day|The sun on a sunny day.
3_4.setembro.s1: door>accion>look up|Look up at the door.
3_4.setembro.s1: backpack>sensacion>new|A new backpack.
3_4.setembro.s2: toy>accion>tidy up|Tidy up the toy.
3_4.setembro.s2: toy>sensacion>safe and sound|The toy is safe and sound.
3_4.setembro.s3: baby>accion>wake up|The baby can wake up.
3_4.setembro.s3: grandma>sensacion>gentle|Grandma is gentle.
3_4.setembro.s4: game>sensacion>funny|A funny game.
3_4.outubro.s1: knees>accion>bounce up and down|Bend your knees and bounce up and down.
3_4.outubro.s1: head>accion>pat-a-cake|Pat-a-cake, then touch your head.
3_4.outubro.s1: toes>tamano>big|Wiggle your big toes.
3_4.outubro.s2: eyes>accion>blink|The eyes can blink.
3_4.outubro.s2: nose>sensacion>tickly|A tickly nose.
3_4.outubro.s3: legs>sensacion>out of breath|Tired legs, out of breath.
3_4.outubro.s4: drum>sensacion>stiff|Stiff arms, then play the drum.
3_4.novembro.s3: rabbit>accion>dig|The rabbit can dig.
3_4.novembro.s3: mouse>sensacion>tiny|A tiny mouse.
3_4.decembro.s1: hands>accion>warm up hands|Warm up hands in the gloves.
3_4.decembro.s3: bed>sensacion>cosy|A cosy bed.
3_4.decembro.s4: cake>accion>cheer|Cake! Let's cheer.
3_4.decembro.s4: present>sensacion>hidden|A hidden present.
3_4.xaneiro.s4: sofa>accion>rest|Rest on the sofa.
3_4.xaneiro.s4: sofa>sensacion>comfy|A comfy sofa.
3_4.febreiro.s1: puppy>sensacion>playful|A playful puppy.
3_4.febreiro.s2: horse>accion>gallop|The horse can gallop.
3_4.febreiro.s2: pig>sensacion>hot and sticky|The pig is hot and sticky.
3_4.febreiro.s3: snake>accion>slither|The snake can slither.
3_4.febreiro.s4: mask>sensacion>magic|A magic mask.
3_4.marzo.s1: crayon>color>pink|A pink crayon.
3_4.marzo.s1: crayon>accion>draw a shape|Draw a shape with a crayon.
3_4.marzo.s3: lemon>accion>squeeze|Squeeze the lemon.
3_4.marzo.s4: guitar>accion>strum|Strum the guitar.
3_4.abril.s1: sun>accion>shine|The sun can shine.
3_4.abril.s3: snail>accion>crawl|The snail can crawl.
3_4.abril.s3: snail>sensacion>slimy|A slimy snail.
3_4.abril.s4: slide>sensacion>free|The slide is free.
3_4.maio.s3: bread>accion>spread|Spread butter on the bread.
3_4.maio.s3: bread>sensacion>salty|Salty bread.
3_4.maio.s4: story>sensacion>great|A great story.
3_4.xuno.s2: spade>accion>dig a hole|Dig a hole with the spade.
3_4.xuno.s2: sand>sensacion>sandy|Sandy feet in the sand.
3_4.xuno.s4: postcard>accion>give a card|Give a card: a postcard for a friend.
3_4.xuno.s4: friend>sensacion>grateful|A grateful friend.
4_5.setembro.s1: rule>sensacion>respectful|Follow the rule: be respectful.
4_5.setembro.s2: block>tamano>tall|A tall block.
4_5.setembro.s4: face>sensacion>happy|A happy face.
4_5.outubro.s4: heart>sensacion>steady beat|The heart has a steady beat.
4_5.novembro.s1: path>accion>hike|Hike up the path.
4_5.novembro.s2: acorn>accion>gather acorns|Gather acorns in the wood.
4_5.decembro.s3: light>accion>light up|The light can light up the town.
4_5.xaneiro.s1: street>accion>turn left|Turn left at the street.
4_5.xaneiro.s1: street>sensacion>crowded|A crowded street.
4_5.xaneiro.s2: ball>accion>climb over|Climb over the ball.
4_5.xaneiro.s3: train>accion>arrive|The train can arrive.
4_5.xaneiro.s3: train>sensacion>late|A late train.
4_5.xaneiro.s4: nurse>sensacion>useful|A nurse is useful.
4_5.febreiro.s1: actor>accion>take a bow|The actor can take a bow.
4_5.febreiro.s2: dragon>accion>fly to the rescue|The dragon can fly to the rescue.
4_5.febreiro.s3: team>sensacion>winning|A winning team.
4_5.febreiro.s4: puppet>sensacion>handmade|A handmade puppet.
4_5.marzo.s2: elephant>accion>show big arms|An elephant? Show big arms.
4_5.marzo.s4: market>sensacion>cheap|A cheap market.
4_5.abril.s2: bird>sensacion>soaring|A soaring bird.
4_5.abril.s3: crab>sensacion>spiny|A spiny crab.
4_5.maio.s3: cloud>accion>condense|Water can condense into a cloud.
4_5.maio.s4: boat>accion>paddle across|Paddle across the lake in the boat.
4_5.maio.s4: river bank>sensacion>muddy bank|The river bank is a muddy bank.
4_5.xuno.s1: boat>sensacion>wooden|A wooden boat.
4_5.xuno.s2: rain>sensacion>lovely|We remember the lovely rain.
4_5.xuno.s3: friend>tamano>big|My friend is big now.
4_5.xuno.s4: beach>sensacion>breezy evening|A breezy evening at the beach.
5_6.setembro.s1: idea>sensacion>thoughtful idea|A thoughtful idea.
5_6.setembro.s3: problem>sensacion>tricky|A tricky problem.
5_6.setembro.s4: plan>accion>make a deal|Make a deal and write a plan.
5_6.setembro.s4: plan>sensacion>agreed|An agreed plan.
5_6.outubro.s1: torch>sensacion>silent room|A torch in a silent room.
5_6.outubro.s2: heart>sensacion>racing heart|Run and you have a racing heart.
5_6.outubro.s3: muscles>sensacion>stretchy|Stretchy muscles.
5_6.novembro.s2: chestnut>sensacion>odd|An odd number of chestnut shells.
5_6.novembro.s4: pumpkin>sensacion>ripest|The ripest pumpkin.
5_6.decembro.s1: moon>sensacion>glowing moon|A glowing moon.
5_6.decembro.s2: rocket>accion>blast off|The rocket can blast off.
5_6.decembro.s3: calendar>accion>mark the date|Mark the date on the calendar.
5_6.decembro.s4: candle>sensacion>glittering|A glittering candle.
5_6.xaneiro.s1: machine>accion>visit|Visit the old machine.
5_6.xaneiro.s3: photo>accion>look at old photos|Look at old photos: a photo of grandpa.
5_6.xaneiro.s3: baby>sensacion>newborn baby|Grandma holds a newborn baby.
5_6.xaneiro.s4: story>accion>retell|Retell the story.
5_6.febreiro.s1: cape>accion>freeze on command|Wear the cape and freeze on command.
5_6.febreiro.s1: costume>sensacion>sparkling costume|A sparkling costume.
5_6.febreiro.s2: leader>sensacion>clear voice|The leader has a clear voice.
5_6.febreiro.s4: wolf>accion>huff and puff|The wolf can huff and puff.
5_6.marzo.s2: wings>sensacion>symmetrical|Symmetrical wings.
5_6.marzo.s3: flower>sensacion>natural|A natural flower.
5_6.marzo.s4: square>accion>rotate a piece|Rotate a piece: now it is a square.
5_6.abril.s2: octopus>accion>dive deep|The octopus can dive deep.
5_6.abril.s2: sea animal>sensacion>long-legged|A long-legged sea animal.
5_6.abril.s3: bottle>accion>recycle|Recycle the bottle.
5_6.abril.s3: planet earth>sensacion>greener|A greener planet earth.
5_6.abril.s4: dolphin>sensacion>acrobatic|An acrobatic dolphin.
5_6.maio.s1: feelings chart>accion>name a feeling|Name a feeling on the feelings chart.
5_6.maio.s2: opinion>sensacion>different opinions|Two friends, different opinions.
5_6.xuno.s4: suitcase>accion>travel|Travel with a suitcase.
5_6.xuno.s4: beach>sensacion>relaxed summer|A relaxed summer at the beach.
# Tiempos por edad (Cambridge): 3 a 4 presente continuo; 4 a 5 pasado;
# 5 a 6 pasado y futuro.
3_4.setembro.s1: teacher>accion>open|The teacher is opening the door.
3_4.setembro.s2: book>accion>close|The teacher is closing the book.
3_4.setembro.s3: river>accion>sail|Grandpa is sailing on the river.
3_4.setembro.s4: friend>accion>help|My friend is helping me.
3_4.outubro.s1: head>accion>touch|I am touching my head.
3_4.outubro.s2: nose>accion>smell|My nose is smelling the flower.
3_4.outubro.s3: arms>accion>carry|My arms are carrying the ball.
3_4.novembro.s1: leaf>accion>fall|The leaf is falling.
3_4.novembro.s2: potato>accion>cook|Dad is cooking a potato.
3_4.novembro.s3: rabbit>accion>dig|Look, the rabbit is digging.
3_4.novembro.s4: squirrel>accion>pick|The squirrel is picking an apple.
3_4.decembro.s3: teddy>accion>sleep|The teddy is sleeping in the bed.
3_4.decembro.s4: party>accion>dance|We are dancing at the party.
3_4.xaneiro.s1: coat>accion>wear|I am wearing a coat.
3_4.xaneiro.s4: sofa>accion>rest|Grandpa is resting on the sofa.
3_4.febreiro.s1: puppy>accion>feed|We are feeding the puppy.
3_4.febreiro.s2: horse>accion>gallop|The horse is galloping.
3_4.febreiro.s3: snake>accion>slither|The snake is slithering.
3_4.febreiro.s4: monster>accion>dance|The monster is dancing in the parade.
3_4.marzo.s1: sun>accion>paint|We are painting a big sun.
3_4.marzo.s2: star>accion>draw|I am drawing a star.
3_4.marzo.s3: lemon>accion>squeeze|Mum is squeezing the lemon.
3_4.marzo.s4: guitar>accion>strum|Dad is strumming the guitar.
3_4.abril.s1: sun>accion>shine|The sun is shining.
3_4.abril.s2: seed>accion>grow|The seed is growing.
3_4.abril.s3: snail>accion>crawl|The snail is crawling.
3_4.abril.s4: slide>accion>climb|I am climbing the slide.
3_4.maio.s1: hands>accion>wash|I am washing my hands.
3_4.maio.s2: bathroom>accion>shower|I am showering in the bathroom.
3_4.maio.s3: bread>accion>eat|We are eating bread.
3_4.maio.s4: book>accion>read|Grandma is reading a book.
3_4.xuno.s2: spade>accion>dig|I am digging in the sand with a spade.
3_4.xuno.s3: fish>accion>swim|The fish are swimming in the sea.
3_4.xuno.s4: friend>accion>smile|My friend is smiling at me.
4_5.maio.s1: boat>accion>float|The paper boat floated on the water.
5_6.setembro.s1: friend>accion>listen|Yesterday we listened to a friend. Tomorrow we will agree on a plan.
5_6.setembro.s2: team>accion>help|Last week the team helped me. Tomorrow I will help the team.
5_6.setembro.s3: problem>accion>solve|Tomorrow we will solve the problem.
5_6.setembro.s4: plan>accion>decide|Tomorrow the team will decide on a plan.
5_6.outubro.s1: torch>accion>see|With a torch we will see in the dark.
5_6.outubro.s2: heart>accion>beat fast|After we run, the heart will beat fast.
5_6.outubro.s3: music>accion>dance|When the music starts, we will dance.
5_6.outubro.s4: bed>accion>sleep|Tonight I will sleep in my bed.
5_6.novembro.s1: scale>accion>balance|Yesterday the scale balanced. Tomorrow we will balance two apples.
5_6.novembro.s2: basket>accion>weigh|We will weigh the basket on the scale.
5_6.novembro.s3: chestnut>accion>count|Tomorrow we will count every chestnut.
5_6.novembro.s4: pumpkin>accion>store|We will store the pumpkin for winter.
5_6.decembro.s1: earth>accion>spin|Yesterday we watched the earth. Tomorrow it will spin again.
5_6.decembro.s2: rocket>accion>blast off|Last week a rocket landed. Tomorrow a new rocket will blast off.
5_6.decembro.s3: calendar>accion>mark the date|Last month we looked at the calendar. Next week we will mark the date.
5_6.decembro.s4: festival>accion>celebrate|Next week we will celebrate the festival.
5_6.xaneiro.s1: statue>accion>visit|Tomorrow we will visit the statue.
5_6.xaneiro.s2: boat>accion>change|Long ago the boat was small; in the future it will change.
5_6.xaneiro.s3: grandma>accion>look at old photos|Tomorrow grandma will look at old photos with me.
5_6.xaneiro.s4: story>accion>retell|Tomorrow you will retell the story.
5_6.febreiro.s1: plane>accion>fly|The plane will fly over the parade.
5_6.febreiro.s2: leader>accion>explain|The leader will explain the game.
5_6.febreiro.s3: singer>accion>sing|The singer will sing a song.
5_6.febreiro.s4: wolf>accion>huff and puff|The wolf will huff and puff.
5_6.marzo.s1: pattern>accion>clap|We will clap the pattern.
5_6.marzo.s2: butterfly>accion>fold|We will fold the paper butterfly.
5_6.marzo.s3: petal>accion>count|Yesterday we counted five petals. Tomorrow we will count again.
5_6.marzo.s4: boat>accion>float|The boat will float to the island.
5_6.abril.s1: beach>accion>protect|We will protect the beach.
5_6.abril.s2: crab>accion>live|The crab will live in the cave.
5_6.abril.s3: plastic>accion>save|We will save energy and recycle plastic.
5_6.abril.s4: dolphin>accion>swim together|The dolphin will swim together with its friends.
5_6.maio.s2: friend>accion>share|Tomorrow I will share the ball with my friend.
5_6.maio.s3: friend>accion>understand|I will listen and understand my friend.
5_6.maio.s4: hands>accion>wash|Before dinner I will wash my hands.
5_6.xuno.s1: train>accion>whistle|The train will whistle.
5_6.xuno.s3: graduation>accion>clap|At the graduation we will clap.
"""


def asociaciones() -> dict[str, list[tuple[str, str, str, str]]]:
    out: dict[str, list[tuple[str, str, str, str]]] = {}
    for linea in ASOCIA.strip().splitlines():
        if not linea.strip() or linea.startswith("#"):
            continue
        esc, resto = linea.split(": ", 1)
        triple, frase = resto.split("|", 1)
        n, tipo, w = triple.split(">")
        out.setdefault(esc, []).append((n, tipo, w, frase))
    return out
