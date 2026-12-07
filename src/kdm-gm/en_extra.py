MODS = {
"Das Kind schreit tritt nie ein.":"The Child Cries never happens.",
"Das Kind schreit bei W10 = 1 oder 2.":"The Child Cries on d10 = 1 or 2.",
"Der Löwe startet nur 4 Felder entfernt. Seine erste Attacke bekommt +1 Accuracy.":"The lion starts only 4 spaces away. Its first attack gains +1 accuracy.",
"Die Survivors sind in Runde 1 zuerst dran und stellen sich frei auf.":"The survivors go first in round 1 and deploy freely.",
"Terrain: kein Tall Grass. Der Löwe startet an der kurzen Kante.":"Terrain: no tall grass. The lion starts at the short edge.",
"Der Löwe verliert seine erste Activation (er frisst).":"The lion loses its first activation (it is feeding).",
"Vor Runde 1 würfelt Hedda W10: Bei 7+ startet der Löwe knocked down.":"Before round 1 Hedda rolls d10: on 7+ the lion starts knocked down.",
"Der Löwe kann in Runde 1 keine Survivors angreifen, die neben Hedda stehen.":"In round 1 the lion can't attack survivors standing next to Hedda.",
"Nimmt trotzdem jemand die Jugend an, bekommen alle anderen +2 Insanity.":"If anyone accepts youth anyway, all others gain +2 insanity.",
"Erste Attacke jedes Survivors +1 Accuracy.":"Each survivor's first attack +1 accuracy.",
"Der Phoenix hat 1 Lebensjahr-Treffer weniger: Der erste Treffer gibt kein Lebensjahr.":"The Phoenix's first hit gives no year.",
"Der Phoenix startet mit 1 Wunde (eine AI-Karte weniger), bekommt aber +1 Accuracy.":"The Phoenix starts with 1 wound (one AI card fewer) but gains +1 accuracy.",
"Showdown I: Sela startet in der Board-Mitte.":"Showdown I: Sela starts in the middle of the board.",
"Showdown I: Sela startet an der Kante gegenüber Braal, kann in Runde 1 nicht sprechen, hat +1 Evasion.":"Showdown I: Sela starts at the edge opposite Braal, can't speak in round 1, has +1 evasion.",
"Showdown I: W10. Bei 8–10 verliert Braal ihre erste Activation, bei 1–7 bekommt ihre erste Attacke +1 Accuracy.":"Showdown I: d10. On 8–10 Braal loses her first activation, on 1–7 her first attack gains +1 accuracy.",
"Showdown I: Braal startet 2 Felder näher.":"Showdown I: Braal starts 2 spaces closer.",
"Showdown I: Braal ist zuerst dran und bekommt in Runde 1 +1 Movement.":"Showdown I: Braal goes first and gains +1 movement in round 1.",
"Showdown III: Sela startet neben Seer.":"Showdown III: Sela starts next to Seer.",
}

CH = {
"lion": [
 {"role":"Leader, carries the lantern","bg":"Ilse led the group out to the stone faces because the child's mother insisted. Now she feels responsible for every death still to come.","voice":"Short orders, never a word too many. She keeps glancing at the lantern.","goal":"Bring everyone home alive. If no survivor is dead at the end of the showdown, Ilse gains +1 courage.","special":["Carry the lantern: only Ilse may pick up the lantern. While she carries it, the glow drops by 2 per round and she can't use two-handed weapons.","Survival actions: Dodge, Encourage."]},
 {"role":"Bundle carrier","bg":"Brann was the mother's companion. Whether the child is his, nobody knows, and he doesn't ask. He hasn't put it down once since the birth.","voice":"Quiet, tender with the child, irritable with everyone else. He hums when he's afraid.","goal":"Never drop the bundle. If Brann still carries it at the end of the showdown, he gains +1 understanding.","special":["The bundle: the carrier can't use two-handed weapons and gains no speed bonuses. Handing it over costs his movement action.","Survival actions: Dodge, Encourage."]},
 {"role":"Ranged fighter","bg":"Hedda was the settlement's midwife before she learned to hunt. She delivered the child and couldn't save the mother. Her hands only shake when she isn't throwing.","voice":"Matter-of-fact, almost cold. She talks about the lion like a birth: breathing, distance, timing.","goal":"Hit the eye. If Hedda deals the lion a critical wound, she gains +1 accuracy for the rest of the showdown.","special":["Survival actions: Dodge, Encourage."]},
 {"role":"Hunter, first hunt","bg":"Oskar is barely old enough to hunt and only came because no one else was left. He has never seen a monster up close.","voice":"Talks too much when he's afraid and not at all when it matters. Wants to impress Ilse.","goal":"Prove yourself. If Oskar hits the lion in a round in which he was knocked down, he gains +1 courage.","special":["Survival actions: Dodge, Encourage."]}
],
"phoenix": [
 {"role":"Spearman, the eldest","bg":"Aldo helped found the settlement and has buried everyone he woke up with. He counts his scars to remember, and forgets anyway.","voice":"Slow, dignified, often lost mid-sentence. Sometimes calls the others by the wrong names.","goal":"Remember. If Aldo is never rewound and never accepts youth, he gains +1 understanding on victory.","special":["Survival actions: Dodge, Encourage, Surge, Dash."]},
 {"role":"Axe fighter","bg":"Mira raised three children, all of whom died before her. She fights because she doesn't know what else to do.","voice":"Dry, bitter, with black humor. Says things twice without noticing.","goal":"Hold the line. If Mira stands next to another living survivor at the end of the showdown, she gains +1 survival.","special":["Survival actions: Dodge, Encourage, Surge, Dash."]},
 {"role":"Knife fighter, believes in the bird","bg":"Tobin was the fastest hunter of his generation. His knees are ruined and he can't bear being slow. He only came because of the rumor.","voice":"Restless, full of hope, talks about the old days. He argues with Greta but likes her.","goal":"Be young again. Tobin may accept youth without the time spiral rising, but only once and only with 2 or more years.","special":["Survival actions: Dodge, Encourage, Surge, Dash."]},
 {"role":"Ranged fighter, skeptic","bg":"Greta believes in nothing she can't touch. She came to protect Tobin from himself, though she would never admit it.","voice":"Mocking, precise, always warns a moment too early. Only calls the Phoenix \"the bird\".","goal":"No one accepts the offer. If no one accepted youth on victory, Greta gains +1 luck.","special":["Survival actions: Dodge, Encourage, Surge, Dash."]}
],
"witch": [
 {"role":"Shield bearer, Sela's protector","bg":"Kael found Sela half frozen at the edge of the light and cut the threads from her lips. He hasn't left her side since.","voice":"Calm, firm, protective to the point of stubbornness. He talks to the witches as if they were people.","goal":"No one touches her. If Sela has no shackle at the end of the showdown, Kael gains +1 courage.","special":["Survival actions: Dodge, Encourage, Surge, Dash."]},
 {"role":"Sword fighter","bg":"Runa doesn't trust Sela. She believes the runaway brought the witches to the settlement, and she may be right. She fights anyway.","voice":"Suspicious, blunt, likes to provoke Sela. In battle she turns quiet and precise.","goal":"Finish it. If Runa lands the final blow on a witch, she gains +1 strength for the rest of the vignette.","special":["Survival actions: Dodge, Encourage, Surge, Dash."]},
 {"role":"Spearman","bg":"Fenn is the only one in the settlement Sela taught to read the lantern signs. He is a little in love with her, and everyone knows except him.","voice":"Friendly, curious, asks the witches questions instead of threatening. Gets angry when someone hurts Sela.","goal":"Understand her. If Fenn stands next to Sela when she speaks for the first time, he gains +1 understanding.","special":["Survival actions: Dodge, Encourage, Surge, Dash."]},
 {"role":"The runaway (White Speaker)","bg":"Sela was a novice of the White Speaker cult until she fled. What she saw there she doesn't tell. Braal was her teacher, Nico her rival, Seer something like a mother.","voice":"Almost mute. Gestures, glances, single words. When she says a whole sentence, the table should go quiet.","goal":"Tell them the truth. If Sela speaks at least once in every act, she gains +1 understanding on victory.","special":["Broken Silence: once per round spend an activation and take 1 bleeding token. Word of Light: remove all blood circles within 2 spaces. Word of Binding: discard a witch's next AI card and draw a new one.","They want her alive: a witch hit gives Sela 1 shackle instead of damage. At 3 shackles she is dragged away.","Survival actions: Dodge, Encourage, Dash (no Surge)."]}
]
}

def wp_en(s):
    return s.replace("Stufe 3","level 3")
