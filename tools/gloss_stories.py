# Wort-für-Wort-Erklärungen für stories.json (eigene Geschichten). Format wie gloss_src.py.
import json, re, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
W = r"[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż]+"
LOK = "Präposition · Ort → Lokativ"
I = "i|und|Konjunktion"
MOWI = "mówić|sagen|Präsens, er/sie"
SMOK = "smok|Drache|Nominativ Sg. m|m"
SEM = "Semyon|Semyon|Name"
OLA = "Ola|Ola|Name"
DZ = "dzień|Tag|„Dzień dobry“ = Guten Tag|m ; dobry|gut|Nominativ Sg. m"
S = {
"smok": [
 "w|in|" + LOK + " ; Kraków|Krakau|Lokativ Sg. m · nach w (Kraków → Krakowie)|m ; pod|unter|Präposition · Ort → Instrumental ; zamek|Schloss, Burg|Instrumental Sg. m · nach pod (zamek → zamkiem)|m ; mieszkać|wohnen|Präsens, er/sie/es ; " + SMOK,
 SMOK + " ; być|sein|Präsens, er/sie/es ; duży|groß|Nominativ Sg. m · passt zu smok ; " + I + " ; zielony|grün|Nominativ Sg. m",
 "mieć|haben|Präsens, er/sie ; długi|lang|Akkusativ Sg. m · passt zu ogon ; ogon|Schwanz|Akkusativ Sg. m (= Nominativ, weil unbelebt) · nach mieć|m ; " + I + " ; mały|klein|Akkusativ Pl. n · passt zu skrzydła ; skrzydło|Flügel|Akkusativ Pl. n · nach mieć|n",
 "rano|morgens|Adverb ; " + SMOK + " ; być|sein|Präsens, er/sie/es ; zawsze|immer|Adverb ; głodny|hungrig|Nominativ Sg. m · „jest głodny“ = hat Hunger",
 "nie|nicht|Verneinung ; lubić|mögen|Präsens, er/sie ; ryba|Fisch|Genitiv Pl. f · nach Verneinung steht der Genitiv|f ; " + I + " ; nie|nicht|Verneinung ; lubić|mögen|Präsens, er/sie ; mięso|Fleisch|Genitiv Sg. n · nach Verneinung steht der Genitiv|n",
 SMOK + " ; lubić|mögen|Präsens, er/sie ; tylko|nur|Partikel ; pieróg|Pirogge|Akkusativ Pl. m (= Nominativ) · nach lubić|m",
 "pewien|ein gewisser|Genitiv Sg. m · „pewnego dnia“ = eines Tages ; dzień|Tag|Genitiv Sg. m · Zeitangabe „eines Tages“ (dzień → dnia)|m ; " + SMOK + " ; iść|gehen (zu Fuß)|Präsens, er/sie · unvollendet ; do|zu, in|Präposition + Genitiv · Richtung ; miasto|Stadt|Genitiv Sg. n · nach do|n",
 "na|auf|" + LOK + " ; rynek|Markt, Marktplatz|Lokativ Sg. m · nach na (rynek → rynku)|m ; być|sein|„jest“ = es gibt, ist ; dużo|viel|nach dużo folgt der Genitiv ; ludzie|Leute, Menschen|Genitiv Pl. · nach dużo (ludzie → ludzi)|pl",
 "ludzie|Leute, Menschen|Nominativ Pl. (Mehrzahl von człowiek)|pl ; patrzeć|schauen|Präsens, sie (Pl.) · „patrzeć na“ + Akkusativ ; na|auf|Präposition · hier + Akkusativ ; smok|Drache|Akkusativ Sg. m · belebt, darum = Genitiv: smoka|m ; " + I + " ; krzyczeć|schreien|Präsens, sie (Pl.) ; smok|Drache|Nominativ Sg. m (Ausruf)|m ; smok|Drache|Nominativ Sg. m (Ausruf)|m",
 SMOK + " ; być|sein|Präsens, er/sie/es ; smutny|traurig|Nominativ Sg. m ; nie|nicht|Verneinung ; chcieć|wollen|Präsens, er/sie ; nikt|niemand|Genitiv: nikogo · nach Verneinung ; straszyć|erschrecken, Angst machen|Infinitiv · unvollendet",
 "wchodzić|hineingehen|Präsens, er/sie · unvollendet (Paar: wejść) ; do|in, zu|Präposition + Genitiv · Richtung ; mały|klein|Genitiv Sg. f · passt zu restauracji ; restauracja|Restaurant|Genitiv Sg. f · nach do|f",
 "za|hinter|Präposition · Ort → Instrumental ; stół|Tisch|Instrumental Sg. m · nach za (stół → stołem)|m ; stać|stehen|Präsens, er/sie ; starszy|älter|Nominativ Sg. f (Steigerung von stary) · passt zu pani ; pani|Frau, Dame|Nominativ Sg. f|f",
 DZ + " ; " + MOWI + " ; " + SMOK + " ; czy|ob (Fragewort)|leitet Ja/Nein-Fragen ein ; być|sein|Präsens, sie (Pl.) · „czy są …?“ = gibt es …? ; pieróg|Pirogge|Nominativ Pl. m|m",
 "pani|Frau, Dame|Nominativ Sg. f|f ; się|sich|Reflexivpronomen · gehört zu uśmiechać się ; uśmiechać się|lächeln|Präsens, er/sie · unvollendet ; oczywiście|natürlich|Adverb ; ruski|„russisch“: Piroggen mit Kartoffeln und Quark|Nominativ Pl. · „pierogi ruskie“ ; czy|oder (in Fragen)|Konjunktion ; z|mit|Präposition + Instrumental ; mięso|Fleisch|Instrumental Sg. n · nach z|n",
 "ruski|„russisch“: Piroggen mit Kartoffeln und Quark|Nominativ Pl. · „pierogi ruskie“ ; prosić|bitten|„proszę“ = bitte ; dwadzieścia|zwanzig|Zahlwort",
 SMOK + " ; jeść|essen|Präsens, er/sie (je) · unvollendet ; powoli|langsam|Adverb ; pieróg|Pirogge|Nominativ Pl. m|m ; być|sein|Präsens, sie (Pl.) ; ciepły|warm|Nominativ Pl. (Sachform) ; " + I + " ; bardzo|sehr|Adverb ; smaczny|lecker|Nominativ Pl. (Sachform)",
 "ile|wie viel|Fragewort ; płacić|zahlen|Präsens, ich ; pytać|fragen|Präsens, er/sie ; " + SMOK,
 "nic|nichts|Pronomen ; " + MOWI + " ; pani|Frau, Dame|Nominativ Sg. f|f ; ale|aber|Konjunktion ; jutro|morgen|Adverb ; pomóc|helfen (vollendet)|Futur, du · vollendetes Präsens = Zukunft ; ja|ich|Dativ: mi = mir · „pomóc komuś“ + Dativ ; w|in|" + LOK + " ; kuchnia|Küche|Lokativ Sg. f · nach w|f",
 "od|seit, von|Präposition + Genitiv ; ten|dieser|Genitiv Sg. m · passt zu dnia ; dzień|Tag|Genitiv Sg. m · nach od (dzień → dnia)|m ; " + SMOK + " ; pracować|arbeiten|Präsens, er/sie ; w|in|" + LOK + " ; restauracja|Restaurant|Lokativ Sg. f · nach w|f",
 "gotować|kochen|Präsens, er/sie ; woda|Wasser|Akkusativ Sg. f|f ; " + I + " ; piec|backen|Präsens, er/sie (piecze) ; ciasto|Kuchen|Akkusativ Sg. n (= Nominativ)|n ; swój|sein (eigenes)|Instrumental Sg. m · passt zu ogniem ; ogień|Feuer|Instrumental Sg. m · Werkzeug ohne Präposition: „mit seinem Feuer“ (ogień → ogniem)|m",
 "a|und, aber|Konjunktion ; ludzie|Leute, Menschen|Nominativ Pl.|pl ; już|schon · mit nie: nicht mehr|Partikel ; się|sich|Reflexivpronomen · gehört zu bać się ; on|er|Genitiv: go = ihn · „bać się“ + Genitiv ; nie|nicht|Verneinung ; bać się|Angst haben|Präsens, sie (Pl.) · steht mit Genitiv",
 "przychodzić|kommen|Präsens, sie (Pl.) · unvollendet (Paar: przyjść) ; codziennie|täglich|Adverb ; " + I + " ; mówić|sagen|Präsens, sie (Pl.) ; " + DZ + " ; smok|Drache|Vokativ Sg. m (Anrede): smoku!|m",
],
"mieszkanie": [
 SEM + " ; mieć|haben|Präsens, er/sie ; nowy|neu|Akkusativ Sg. n · passt zu mieszkanie ; mieszkanie|Wohnung|Akkusativ Sg. n (= Nominativ) · nach mieć|n ; w|in|" + LOK + " ; Gdańsk|Danzig|Lokativ Sg. m · nach w|m",
 "mieszkanie|Wohnung|Nominativ Sg. n|n ; być|sein|Präsens, er/sie/es ; mały|klein|Nominativ Sg. n ; ale|aber|Konjunktion ; bardzo|sehr|Adverb ; jasny|hell|Nominativ Sg. n",
 "mieć|haben|Präsens, er/sie/es ; dwa|zwei|Zahlwort, m ; pokój|Zimmer|Akkusativ Pl. m · nach dwa|m ; kuchnia|Küche|Akkusativ Sg. f (-a wird zu -ę)|f ; " + I + " ; łazienka|Bad|Akkusativ Sg. f (-a wird zu -ę)|f",
 "okno|Fenster|Nominativ Pl. n|n ; być|sein|Präsens, sie (Pl.) ; duży|groß|Nominativ Pl. (Sachform) ; a|und|Konjunktion ; z|von, aus|Präposition + Genitiv ; balkon|Balkon|Genitiv Sg. m · nach z|m ; widać|man sieht|unpersönlich: „widać“ = man sieht ; morze|Meer|Akkusativ Sg. n (= Nominativ)|n",
 "w|am|Präposition · Wochentag → Akkusativ ; sobota|Samstag|Akkusativ Sg. f · w + Wochentag|f ; przychodzić|kommen|Präsens, er/sie · unvollendet ; " + OLA + " ; " + OLA + " ; to|das (ist)|„X to Y“ = X ist Y ; przyjaciółka|Freundin|Nominativ Sg. f|f ; Semyon|Semyon|Name, Genitiv: Semyona = von Semyon",
 "cześć|hallo|Gruß ; ale|aber · hier: wie!|Ausruf: „Ale ładnie!“ = Wie schön! ; ładnie|schön, hübsch|Adverb ; " + MOWI + " ; " + OLA,
 "dziękować|danken|Präsens, ich · „dziękuję“ = danke ; ale|aber|Konjunktion ; jeszcze|noch|Partikel ; nie|nicht|Verneinung ; mieć|haben|Präsens, ich ; stół|Tisch|Genitiv Sg. m · nach Verneinung (nie mam + Genitiv)|m ; " + MOWI + " ; " + SEM,
 I + " ; nie|nicht|Verneinung ; mieć|haben|Präsens, ich ; krzesło|Stuhl|Genitiv Pl. n · nach Verneinung (krzesło → krzeseł)|n ; mieć|haben|Präsens, ich ; tylko|nur|Partikel ; łóżko|Bett|Akkusativ Sg. n (= Nominativ)|n ; " + I + " ; jeden|ein, eins|Akkusativ Sg. f · passt zu lampę ; lampa|Lampe|Akkusativ Sg. f (-a wird zu -ę)|f",
 OLA + " ; się|sich|Reflexivpronomen · gehört zu śmiać się ; śmiać się|lachen|Präsens, er/sie ; nie|nicht|Verneinung ; mieć|haben|„nie ma“ = es gibt kein ; problem|Problem|Genitiv Sg. m · nach „nie ma“|m ; mój|mein|Nominativ Sg. m · passt zu wujek ; wujek|Onkel|Nominativ Sg. m|m ; mieć|haben|Präsens, er/sie ; stary|alt|Akkusativ Sg. m · passt zu stół ; stół|Tisch|Akkusativ Sg. m (= Nominativ, weil unbelebt)|m",
 "po|nach|Präposition · Zeit → Lokativ ; południe|Mittag|Lokativ Sg. n · „po południu“ = am Nachmittag|n ; jechać|fahren|Präsens, sie (Pl.) · unvollendet ; samochód|Auto|Instrumental Sg. m · Verkehrsmittel ohne Präposition: „mit dem Auto“|m ; do|zu|Präposition + Genitiv ; wujek|Onkel|Genitiv Sg. m · nach do|m",
 "wujek|Onkel|Nominativ Sg. m|m ; mieszkać|wohnen|Präsens, er/sie ; na|auf|" + LOK + " ; wieś|Dorf, Land|Lokativ Sg. f · „na wsi“ = auf dem Land|f ; niedaleko|nicht weit (von)|Präposition + Genitiv ; miasto|Stadt|Genitiv Sg. n · nach niedaleko|n",
 "stół|Tisch|Nominativ Sg. m|m ; być|sein|Präsens, er/sie/es ; ciężki|schwer|Nominativ Sg. m ; ale|aber|Konjunktion ; piękny|schön|Nominativ Sg. m",
 "wujek|Onkel|Nominativ Sg. m|m ; dawać|geben|Präsens, er/sie (daje) · unvollendet ; oni|sie (Pl.)|Dativ: im = ihnen ; też|auch|Partikel ; dwa|zwei|Zahlwort ; krzesło|Stuhl|Akkusativ Pl. n · nach dwa|n ; " + I + " ; szafa|Schrank|Akkusativ Sg. f (-a wird zu -ę)|f",
 "wieczór|Abend|Instrumental Sg. als Zeitangabe: wieczorem = am Abend|m ; wszystko|alles|Pronomen, Nominativ ; stać|stehen|Präsens, er/sie/es ; w|in|" + LOK + " ; mieszkanie|Wohnung|Lokativ Sg. n · nach w|n",
 SEM + " ; gotować|kochen|Präsens, er/sie ; zupa|Suppe|Akkusativ Sg. f (-a wird zu -ę)|f ; a|und|Konjunktion ; " + OLA + " ; kupować|kaufen|Präsens, er/sie · unvollendet (Paar: kupić) ; chleb|Brot|Akkusativ Sg. m (= Nominativ)|m",
 "siedzieć|sitzen|Präsens, sie (Pl.) ; przy|an, bei|Präposition · Ort → Lokativ ; nowy|neu|Lokativ Sg. m · passt zu stole ; stół|Tisch|Lokativ Sg. m · nach przy (stół → stole)|m ; " + I + " ; jeść|essen|Präsens, sie (Pl.) ; kolacja|Abendessen|Akkusativ Sg. f · „jeść kolację“ = zu Abend essen|f",
 "teraz|jetzt|Adverb ; to|das|„to jest …“ = das ist … ; być|sein|Präsens, er/sie/es ; prawdziwy|echt, richtig|Nominativ Sg. m · passt zu dom ; dom|Haus, Zuhause|Nominativ Sg. m|m ; " + MOWI + " ; " + OLA,
 SEM + " ; patrzeć|schauen|Präsens, er/sie · „patrzeć na“ + Akkusativ ; na|auf|Präposition · hier + Akkusativ ; morze|Meer|Akkusativ Sg. n (= Nominativ)|n ; " + I + " ; myśleć|denken|Präsens, er/sie ; tak|ja|Partikel ; być|sein|Präsens, ich ; w|in|" + LOK + " ; dom|Haus, Zuhause|Lokativ Sg. m · „w domu“ = zu Hause|m",
],
"babcia": [
 "w|am|Präposition · Wochentag → Akkusativ ; niedziela|Sonntag|Akkusativ Sg. f · w + Wochentag|f ; " + SEM + " ; jechać|fahren|Präsens, er/sie · unvollendet ; do|zu|Präposition + Genitiv ; babcia|Oma|Genitiv Sg. f · nach do|f ; Ola|Ola|Name, Genitiv: Oli = von Ola",
 "babcia|Oma|Nominativ Sg. f|f ; mieszkać|wohnen|Präsens, er/sie ; w|in|" + LOK + " ; stary|alt|Lokativ Sg. m · passt zu domu ; dom|Haus|Lokativ Sg. m · nach w|m ; z|mit|Präposition + Instrumental ; ogród|Garten|Instrumental Sg. m · nach z|m",
 "w|in|" + LOK + " ; ogród|Garten|Lokativ Sg. m · nach w (ogród → ogrodzie)|m ; być|sein|Präsens, sie (Pl.) · „są“ = es gibt ; jabłoń|Apfelbaum|Nominativ Pl. f|f ; " + I + " ; dużo|viel|nach dużo folgt der Genitiv ; kwiat|Blume|Genitiv Pl. m · nach dużo|m",
 "babcia|Oma|Nominativ Sg. f|f ; czekać|warten|Präsens, er/sie ; przy|an, bei|Präposition · Ort → Lokativ ; drzwi|Tür|Lokativ · drzwi gibt es nur im Plural|pl",
 "witać|begrüßen|Imperativ, ihr: „witajcie!“ = willkommen! ; dziecko|Kind|Vokativ Pl. n (Anrede): dzieci!|n ; zapraszać|einladen|Präsens, ich · „zapraszam“ = bitte, kommt herein ; do|in|Präposition + Genitiv ; środek|Mitte, Inneres|Genitiv Sg. m · „do środka“ = hinein|m",
 "w|in|" + LOK + " ; kuchnia|Küche|Lokativ Sg. f · nach w|f ; pachnieć|duften, riechen|Präsens, es · unpersönlich: „es riecht nach“ + Instrumental ; ciasto|Kuchen|Instrumental Sg. n · nach pachnieć|n ; " + I + " ; kawa|Kaffee|Instrumental Sg. f · nach pachnieć|f",
 "na|auf|" + LOK + " ; stół|Tisch|Lokativ Sg. m · nach na (stół → stole)|m ; być|sein|„jest“ = es gibt ; zupa|Suppe|Nominativ Sg. f|f ; ziemniak|Kartoffel|Nominativ Pl. m|m ; kurczak|Hähnchen|Nominativ Sg. m|m ; " + I + " ; sałatka|Salat|Nominativ Sg. f|f",
 "jeść|essen|Imperativ, ihr: „jedzcie!“ ; jeść|essen|Imperativ, ihr: „jedzcie!“ ; być|sein|Präsens, ihr ; za|zu (zu sehr)|Partikel vor Adjektiv ; chudy|dünn|Nominativ Pl., Männerform (chudy → chudzi) ; " + MOWI + " ; babcia|Oma|Nominativ Sg. f|f",
 SEM + " ; jeść|essen|Präsens, er/sie (je) ; dwa|zwei|Zahlwort, m ; talerz|Teller|Akkusativ Pl. m · nach dwa|m ; zupa|Suppe|Genitiv Sg. f · „zwei Teller wovon?“ → Genitiv|f",
 "potem|danach|Adverb ; jeść|essen|Präsens, er/sie (je) ; kurczak|Hähnchen|Akkusativ Sg. m · belebt, darum = Genitiv: kurczaka|m ; z|mit|Präposition + Instrumental ; ziemniak|Kartoffel|Instrumental Pl. m · nach z|m",
 "jeszcze|noch|Partikel ; trochę|ein bisschen|Adverb ; pytać|fragen|Präsens, er/sie ; babcia|Oma|Nominativ Sg. f|f",
 "dziękować|danken|„dziękuję“ = danke ; już|schon · mit nie: nicht mehr|Partikel ; nie|nicht|Verneinung ; móc|können|Präsens, ich · „już nie mogę“ = ich kann nicht mehr ; " + MOWI + " ; " + SEM,
 "ale|aber|Konjunktion ; babcia|Oma|Nominativ Sg. f|f ; już|schon|Partikel ; kroić|schneiden|Präsens, er/sie ; ciasto|Kuchen|Akkusativ Sg. n (= Nominativ)|n",
 "to|das (ist)|Pronomen ; szarlotka|Apfelkuchen|Nominativ Sg. f|f ; ciasto|Kuchen|Nominativ Sg. n|n ; z|mit|Präposition + Instrumental ; jabłko|Apfel|Instrumental Pl. n · nach z|n ; z|aus|Präposition · Herkunft → Genitiv ; ogród|Garten|Genitiv Sg. m · nach z (aus)|m",
 SEM + " ; jeść|essen|Präsens, er/sie (je) ; kawałek|Stück|Akkusativ Sg. m (= Nominativ)|m ; potem|danach|Adverb ; drugi|zweiter|Akkusativ Sg. m",
 "po|nach|Präposition · Zeit → Lokativ ; obiad|Mittagessen|Lokativ Sg. m · nach po (obiad → obiedzie)|m ; babcia|Oma|Nominativ Sg. f|f ; pokazywać|zeigen|Präsens, er/sie · unvollendet ; stary|alt|Akkusativ Pl. (Sachform) · passt zu zdjęcia ; zdjęcie|Foto|Akkusativ Pl. n|n",
 "tu|hier|Adverb ; być|sein|Präsens, ich ; ja|ich|Pronomen, betont am Satzende ; mieć|haben|Präsens, ich · Alter: „mam … lat“ = ich bin … Jahre alt ; dwadzieścia|zwanzig|Zahlwort ; rok|Jahr|Genitiv Pl. · lat ist der Genitiv Plural zu rok (ab 5 + Genitiv Pl.)|m",
 "pani|Sie (höflich, zu einer Frau)|Nominativ Sg. f · höfliche Anrede|f ; być|sein|Vergangenheit, sie (f) · mit pani = „Sie waren“ ; bardzo|sehr|Adverb ; piękny|schön|Nominativ Sg. f ; " + MOWI + " ; " + SEM,
 "babcia|Oma|Nominativ Sg. f|f ; się|sich|Reflexivpronomen · gehört zu śmiać się ; śmiać się|lachen|Präsens, er/sie ; być|sein|Vergangenheit, ich (Frau) ; być|sein|Präsens, ich ; nadal|immer noch|Adverb",
 "wieczór|Abend|Instrumental Sg. als Zeitangabe: wieczorem = am Abend|m ; " + SEM + " ; wracać|zurückkehren|Präsens, er/sie · unvollendet (Paar: wrócić) ; do|nach, zu|Präposition + Genitiv ; dom|Haus, Zuhause|Genitiv Sg. m · „do domu“ = nach Hause|m ; z|mit|Präposition + Instrumental ; ciasto|Kuchen|Instrumental Sg. n · nach z|n ; w|in|" + LOK + " ; torba|Tasche|Lokativ Sg. f · nach w (torba → torbie)|f",
 "babcia|Oma|Nominativ Sg. f|f ; zawsze|immer|Adverb ; dawać|geben|Präsens, er/sie (daje) · unvollendet ; coś|etwas|Pronomen, Akkusativ ; na|für|Präposition · Zweck → Akkusativ ; droga|Weg|Akkusativ Sg. f · „na drogę“ = für unterwegs|f",
],
"klucze": [
 "być|sein|„jest“ = es ist ; poniedziałek|Montag|Nominativ Sg. m|m ; " + SEM + " ; musieć|müssen|Präsens, er/sie ; iść|gehen (zu Fuß)|Infinitiv · unvollendet ; do|zu|Präposition + Genitiv ; praca|Arbeit|Genitiv Sg. f · „do pracy“ = zur Arbeit|f",
 "ale|aber|Konjunktion ; nie|nicht|Verneinung ; móc|können|Präsens, er/sie ; znaleźć|finden (vollendet)|Infinitiv · vollendet (Paar: znajdować) ; klucz|Schlüssel|Genitiv Pl. m · nach Verneinung (nie może znaleźć + Genitiv)|m",
 "szukać|suchen|Präsens, er/sie · steht mit Genitiv ; w|in|" + LOK + " ; kuchnia|Küche|Lokativ Sg. f · nach w|f ; nie|nicht|Verneinung ; mieć|haben|„nie ma“ = ist nicht da, gibt es nicht",
 "szukać|suchen|Präsens, er/sie ; w|in|" + LOK + " ; łazienka|Bad|Lokativ Sg. f · nach w (łazienka → łazience)|f ; też|auch|Partikel ; nie|nicht|Verneinung ; mieć|haben|„nie ma“ = ist nicht da",
 "patrzeć|schauen|Präsens, er/sie ; pod|unter|Präposition · Ort → Instrumental ; łóżko|Bett|Instrumental Sg. n · nach pod|n ; " + I + " ; za|hinter|Präposition · Ort → Instrumental ; szafa|Schrank|Instrumental Sg. f · nach za|f",
 "być|sein|„jest“ = es ist ; już|schon|Partikel ; ósma|acht Uhr|Nominativ Sg. f (godzina ósma) ; autobus|Bus|Nominativ Sg. m|m ; odjeżdżać|abfahren|Präsens, er/sie/es · unvollendet ; za|in (zeitlich)|Präposition + Akkusativ · „za dziesięć minut“ = in zehn Minuten ; dziesięć|zehn|Zahlwort ; minuta|Minute|Genitiv Pl. f · ab 5 steht der Genitiv Plural|f",
 SEM + " ; dzwonić|anrufen|Präsens, er/sie · „dzwonić do“ + Genitiv ; do|zu|Präposition + Genitiv ; Ola|Ola|Name, Genitiv: Oli",
 OLA + " ; nie|nicht|Verneinung ; mieć|haben|Präsens, ich ; klucz|Schlüssel|Genitiv Pl. m · nach Verneinung|m ; co|was|Fragewort ; mieć|haben|„co mam robić?“ = was soll ich tun? ; robić|machen, tun|Infinitiv · unvollendet",
 "spokojnie|ruhig|Adverb ; gdzie|wo|Fragewort ; być|sein|Vergangenheit, du (Mann) ; wczoraj|gestern|Adverb ; wieczór|Abend|Instrumental Sg. als Zeitangabe: am Abend|m",
 "być|sein|Vergangenheit, ich (Mann) ; w|in|" + LOK + " ; dom|Haus, Zuhause|Lokativ Sg. m · „w domu“ = zu Hause|m ; czytać|lesen|Vergangenheit, ich (Mann) · unvollendet ; książka|Buch|Akkusativ Sg. f (-a wird zu -ę)|f ; na|auf|" + LOK + " ; balkon|Balkon|Lokativ Sg. m · nach na|m",
 "a|und|Konjunktion ; potem|danach|Adverb",
 "potem|danach|Adverb ; zrobić|machen (vollendet)|Vergangenheit, ich (Mann) · Paar: robić ; herbata|Tee|Akkusativ Sg. f (-a wird zu -ę)|f ; " + I + " ; pójść|gehen (vollendet)|Vergangenheit, ich (Mann) ; spać|schlafen|Infinitiv · „pójść spać“ = schlafen gehen",
 "sprawdzić|nachsehen, prüfen (vollendet)|Imperativ, du ; na|auf|" + LOK + " ; balkon|Balkon|Lokativ Sg. m · nach na|m ; " + MOWI + " ; " + OLA,
 SEM + " ; iść|gehen (zu Fuß)|Präsens, er/sie · unvollendet ; na|auf|Präposition · Richtung → Akkusativ ; balkon|Balkon|Akkusativ Sg. m (= Nominativ) · nach na (Richtung)|m",
 "na|auf|" + LOK + " ; mały|klein|Lokativ Sg. m · passt zu stoliku ; stolik|Tischchen|Lokativ Sg. m · nach na (stolik → stoliku)|m ; leżeć|liegen|Präsens, er/sie/es ; książka|Buch|Nominativ Sg. f|f",
 "pod|unter|Präposition · Ort → Instrumental ; książka|Buch|Instrumental Sg. f · nach pod|f ; leżeć|liegen|Präsens, sie (Pl.) ; klucz|Schlüssel|Nominativ Pl. m|m",
 "mieć|haben|Präsens, ich ; one|sie (Pl.)|Akkusativ: je = sie ; dziękować|danken|„dziękuję“ = danke ; być|sein|Präsens, du ; genialny|genial|Nominativ Sg. f (Ola ist eine Frau)",
 SEM + " ; biec|rennen, laufen|Präsens, er/sie (biegnie) ; na|zu, auf|Präposition · Richtung → Akkusativ ; przystanek|Haltestelle|Akkusativ Sg. m (= Nominativ) · nach na (Richtung)|m",
 "autobus|Bus|Nominativ Sg. m|m ; właśnie|gerade|Partikel ; przyjeżdżać|ankommen (mit Fahrzeug)|Präsens, er/sie/es · unvollendet",
 "w|in|" + LOK + " ; autobus|Bus|Lokativ Sg. m · nach w (autobus → autobusie)|m ; " + SEM + " ; się|sich|Reflexivpronomen · gehört zu uśmiechać się ; uśmiechać się|lächeln|Präsens, er/sie ; książka|Buch|Nominativ Sg. f|f ; być|sein|Vergangenheit, sie (f) ; naprawdę|wirklich|Adverb ; dobry|gut|Nominativ Sg. f",
],
}
def parse(s):
    out = []
    for e in s.split(" ; "):
        p = e.split("|"); assert len(p) in (3, 4), e
        out.append(p if len(p) == 4 else p + [""])
    return out
f = pathlib.Path(__file__).parent.parent / "stories.json"
d = json.loads(f.read_text(encoding="utf-8")); bad = 0
for x in d["stories"]:
    gl = []
    for li, ((pl, _), s) in enumerate(zip(x["lines"], S[x["id"]])):
        toks, g = re.findall(W, pl), parse(s)
        if len(toks) != len(g): bad += 1; print(x["id"], li, toks, [a[0] for a in g])
        gl.append(g)
    assert len(gl) == len(x["lines"]), (x["id"], len(gl), len(x["lines"]))
    x["gl"] = gl
assert not bad
f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok", sum(len(x["gl"]) for x in d["stories"]), "Zeilen")
