# Wort-für-Wort-Erklärungen für texts.json (eigene Inhalte).
# Pro Zeile: Einträge durch " ; " getrennt, je Wort "Grundform|Deutsch|Grammatik|Geschlecht(optional)".
# Die Reihenfolge entspricht den Wörtern der Zeile. Aufruf: python3 tools/gloss_src.py
import json, re, pathlib

W = r"[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż]+"
LOK = "Präposition · Ort → Lokativ"

G = {
"t-ola": [
 "cześć|hallo, tschüss|Gruß, unveränderlich ; Semyon|Semyon|Name ; jutro|morgen|Adverb ; mieć|haben|Präsens, ich ; wolny|frei|Akkusativ Sg. m (= Nominativ, weil unbelebt) · passt zu dzień ; dzień|Tag|Akkusativ Sg. m (= Nominativ, weil unbelebt) · nach mieć|m",
 "może|vielleicht|Adverb (wörtlich: „er/sie kann“) ; pójść|gehen (vollendet)|Futur, wir · vollendeter Aspekt (Paar: iść) ; razem|zusammen|Adverb ; na|auf, zu|Präposition · Richtung → Akkusativ ; rynek|Markt, Marktplatz|Akkusativ Sg. m · nach na (Richtung)|m",
 "spotkać się|sich treffen (vollendet)|Imperativ, wir: „treffen wir uns“ ; się|sich|Reflexivpronomen ; o|um (Uhrzeit)|Präposition · Uhrzeit → Lokativ ; dziesiąta|zehn Uhr|Lokativ Sg. f (godzina dziesiąta) · nach o ; przed|vor|Präposition · Ort → Instrumental ; kawiarnia|Café|Instrumental Sg. f · nach przed|f",
 "potem|danach|Adverb ; móc|können|Präsens, wir ; zjeść|essen, aufessen (vollendet)|Infinitiv · vollendet (Paar: jeść) ; obiad|Mittagessen|Akkusativ Sg. m (= Nominativ, weil unbelebt)|m ; u|bei|Präposition + Genitiv ; mój|mein|Genitiv Sg. f · passt zu babci ; babcia|Oma|Genitiv Sg. f · nach u|f",
 "ona|sie|Pronomen, Nominativ ; robić|machen|Präsens, er/sie ; najlepszy|der beste|Superlativ von dobry · Akkusativ Pl. (Sachform) ; pieróg|Pirogge|Akkusativ Pl. m (= Nominativ) · Einzahl: pieróg|m ; w|in|" + LOK + " ; miasto|Stadt|Lokativ Sg. n · nach w (t wird zu ś: miasto → mieście)|n",
 "dać|geben (vollendet)|Imperativ, du ; ja|ich|Dativ: mi = mir ; znać|kennen|Infinitiv · „daj znać“ = gib Bescheid",
],
"t-mieszkanie": [
 "mieszkać|wohnen|Präsens, ich ; w|in|" + LOK + " ; mały|klein|Lokativ Sg. n · passt zu mieszkaniu ; mieszkanie|Wohnung|Lokativ Sg. n · nach w|n ; w|in|" + LOK + " ; centrum|Zentrum|Lokativ Sg. n (bleibt im Singular unverändert)|n",
 "mieć|haben|Präsens, ich ; jeden|ein, eins|Zahlwort, Akkusativ Sg. m ; pokój|Zimmer|Akkusativ Sg. m (= Nominativ, weil unbelebt) · nach mieć|m ; kuchnia|Küche|Akkusativ Sg. f (-a wird zu -ę) · nach mieć|f ; i|und|Konjunktion ; łazienka|Bad, Badezimmer|Akkusativ Sg. f (-a wird zu -ę)|f",
 "okno|Fenster|Nominativ Sg. n|n ; być|sein|Präsens, er/sie/es ; duży|groß|Nominativ Sg. n · passt zu okno ; więc|also, deshalb|Konjunktion ; w|in|" + LOK + " ; pokój|Zimmer|Lokativ Sg. m · nach w (pokój → pokoju)|m ; być|sein|Präsens, es ; jasno|hell|Adverb: „jest jasno“ = es ist hell",
 "obok|neben|Präposition + Genitiv ; dom|Haus|Genitiv Sg. m · nach obok|m ; być|sein|„jest“ = es gibt, ist ; park|Park|Nominativ Sg. m|m ; i|und|Konjunktion ; sklep|Laden, Geschäft|Nominativ Sg. m|m",
 "sąsiad|Nachbar|Nominativ Pl. (Männerform: sąsiad → sąsiedzi)|m ; być|sein|Präsens, sie (Pl.) ; miły|nett|Nominativ Pl., Männerform ; i|und|Konjunktion ; spokojny|ruhig|Nominativ Pl., Männerform",
 "lubić|mögen|Präsens, ich ; mój|mein|Akkusativ Sg. n · passt zu mieszkanie ; mieszkanie|Wohnung|Akkusativ Sg. n (= Nominativ) · nach lubić|n ; chociaż|obwohl|Konjunktion ; być|sein|Präsens, es ; mały|klein|Nominativ Sg. n",
],
"t-gory": [
 "w|an, in|Präposition · Zeitpunkt → Akkusativ ; zeszły|letzter, vergangener|Akkusativ Sg. m · passt zu weekend ; weekend|Wochenende|Akkusativ Sg. m (= Nominativ) · w + Zeitpunkt|m ; pojechać|(hin)fahren (vollendet)|Vergangenheit, ich (Mann) ; z|mit|Präposition + Instrumental ; kolega|Kollege, Freund|Instrumental Pl. m · nach z|m ; w|in|Präposition · Richtung → Akkusativ ; góra|Berg|Akkusativ Pl. f · w + Richtung|f",
 "w|am|Präposition · Wochentag → Akkusativ ; sobota|Samstag|Akkusativ Sg. f · w + Wochentag|f ; rano|morgens|Adverb ; wyjechać|losfahren, abfahren (vollendet)|Vergangenheit, wir (Männer oder gemischt) ; z|aus|Präposition · Herkunft → Genitiv ; Kraków|Krakau|Genitiv Sg. m · nach z (aus)|m ; pociąg|Zug|Instrumental Sg. m · Verkehrsmittel ohne Präposition: „mit dem Zug“|m",
 "pogoda|Wetter|Nominativ Sg. f|f ; być|sein|Vergangenheit, sie (f) ; piękny|schön|Nominativ Sg. f · passt zu pogoda ; ale|aber|Konjunktion ; w|in|" + LOK + " ; góra|Berg|Lokativ Pl. f · nach w|f ; być|sein|Vergangenheit, es (n) · „było zimno“ = es war kalt ; zimno|kalt|Adverb: „jest zimno“ = es ist kalt",
 "wejść|hineingehen, hinaufsteigen (vollendet)|Vergangenheit, wir ; na|auf|Präposition · Richtung → Akkusativ ; szczyt|Gipfel|Akkusativ Sg. m · nach na (Richtung)|m ; i|und|Konjunktion ; zrobić|machen (vollendet)|Vergangenheit, wir · Paar: robić ; dużo|viel|nach dużo folgt der Genitiv ; zdjęcie|Foto|Genitiv Pl. n · nach dużo|n",
 "wieczór|Abend|Instrumental Sg. als Zeitangabe: wieczorem = am Abend|m ; zjeść|essen (vollendet)|Vergangenheit, wir ; kolacja|Abendessen|Akkusativ Sg. f|f ; w|in|" + LOK + " ; mały|klein|Lokativ Sg. f · passt zu restauracji ; restauracja|Restaurant|Lokativ Sg. f · nach w|f",
 "być|sein|Vergangenheit, ich (Mann) ; zmęczony|müde|Nominativ Sg. m ; ale|aber|Konjunktion ; bardzo|sehr|Adverb ; zadowolony|zufrieden|Nominativ Sg. m",
],
"t-lekarz": [
 "od|seit, von|Präposition + Genitiv ; trzy|drei|Zahlwort, Genitiv ; dzień|Tag|Genitiv Pl. m (dzień → dni) · nach od|m ; boleć|wehtun|Präsens, es · „boli mnie“ = mir tut weh ; ja|ich|Akkusativ: mnie = mich ; gardło|Hals, Rachen|Nominativ Sg. n (Subjekt: der Hals tut weh)|n ; i|und|Konjunktion ; mieć|haben|Präsens, ich ; katar|Schnupfen|Akkusativ Sg. m (= Nominativ)|m",
 "wczoraj|gestern|Adverb ; wieczór|Abend|Instrumental Sg. als Zeitangabe: am Abend|m ; mieć|haben|Vergangenheit, ich (Mann) ; też|auch|Partikel ; gorączka|Fieber|Akkusativ Sg. f · nach mieć|f",
 "rano|morgens|Adverb ; zadzwonić|anrufen (vollendet)|Vergangenheit, ich (Mann) ; do|zu, in|Präposition + Genitiv · „dzwonić do“ = anrufen bei ; przychodnia|Arztpraxis, Ambulanz|Genitiv Sg. f · nach do|f ; i|und|Konjunktion ; umówić się|einen Termin ausmachen (vollendet)|Vergangenheit, ich (Mann) ; się|sich|Reflexivpronomen ; na|für, zu|Präposition · Zweck → Akkusativ ; wizyta|Besuch, Arzttermin|Akkusativ Sg. f · nach na|f",
 "lekarz|Arzt|Nominativ Sg. m|m ; powiedzieć|sagen (vollendet)|Vergangenheit, er ; że|dass|Konjunktion ; to|das (ist)|Pronomen ; tylko|nur|Partikel ; przeziębienie|Erkältung|Nominativ Sg. n (nach „to“)|n",
 "musieć|müssen|Präsens, ich ; pić|trinken|Infinitiv · unvollendet ; dużo|viel|nach dużo folgt der Genitiv ; herbata|Tee|Genitiv Sg. f · nach dużo|f ; i|und|Konjunktion ; odpoczywać|sich ausruhen|Infinitiv · unvollendet (Paar: odpocząć)",
 "do|bis|Präposition + Genitiv ; piątek|Freitag|Genitiv Sg. m · nach do (piątek → piątku)|m ; być|sein|Präsens, ich ; na|auf|Präposition · Zustand → Lokativ ; zwolnienie|Krankschreibung|Lokativ Sg. n · „być na zwolnieniu“ = krankgeschrieben sein|n",
],
"m-woda": [
 "szanowny|geehrt|Vokativ Pl., Männerform (Anrede) ; mieszkaniec|Bewohner|Vokativ Pl. m (Anrede)|m",
 "w|am|Präposition · Wochentag → Akkusativ ; środa|Mittwoch|Akkusativ Sg. f · w + Wochentag|f ; piętnasty|fünfzehnter|Genitiv Sg. m · das Datum steht im Genitiv ; styczeń|Januar|Genitiv Sg. m · Datum: „15. Januar“|m ; od|von, ab|Präposition + Genitiv ; ósma|acht Uhr|Genitiv Sg. f (godzina ósma) · nach od ; do|bis|Präposition + Genitiv ; czternasta|vierzehn Uhr|Genitiv Sg. f · nach do ; nie|nicht, kein|Verneinung ; być|sein|Futur, es: będzie = wird sein · „nie będzie“ = es gibt kein ; woda|Wasser|Genitiv Sg. f · nach Verneinung (nie ma / nie będzie + Genitiv)|f",
 "firma|Firma|Nominativ Sg. f|f ; naprawiać|reparieren|Präsens, er/sie/es · unvollendet (Paar: naprawić) ; rura|Rohr|Akkusativ Pl. f|f ; w|in|" + LOK + " ; piwnica|Keller|Lokativ Sg. f · nach w|f",
 "prosić|bitten|Präsens, wir · „prosimy“ = wir bitten (Sie) ; przygotować|vorbereiten, bereitstellen (vollendet)|Infinitiv ; woda|Wasser|Akkusativ Sg. f|f ; wcześniej|früher, vorher|Adverb (Steigerung von wcześnie)",
 "za|für|Präposition, hier + Akkusativ ; utrudnienie|Behinderung, Unannehmlichkeit|Akkusativ Pl. n · nach za|n ; przepraszać|sich entschuldigen|Präsens, wir ; administracja|Hausverwaltung|Nominativ Sg. f|f",
],
"m-menu": [
 "dzisiaj|heute|Adverb ; polecać|empfehlen|Präsens, wir ; zestaw|Set, Menü|Akkusativ Sg. m (= Nominativ)|m ; obiadowy|Mittags-|Akkusativ Sg. m · passt zu zestaw",
 "na|als, für|Präposition + Akkusativ ; pierwszy|erster|Akkusativ Sg. n · passt zu danie ; danie|Gericht, Gang|Akkusativ Sg. n · nach na|n ; być|sein|„jest“ = es gibt ; zupa|Suppe|Nominativ Sg. f|f ; pomidorowy|Tomaten-|Nominativ Sg. f · passt zu zupa ; z|mit|Präposition + Instrumental ; makaron|Nudeln|Instrumental Sg. m · nach z|m",
 "na|als, für|Präposition + Akkusativ ; drugi|zweiter|Akkusativ Sg. n · passt zu danie ; danie|Gericht, Gang|Akkusativ Sg. n · nach na|n ; mieć|haben|Präsens, wir ; kotlet|Kotelett, Schnitzel|Akkusativ Sg. m (= Nominativ)|m ; schabowy|vom Schweinerücken|Akkusativ Sg. m · „kotlet schabowy“ = Schweineschnitzel ; z|mit|Präposition + Instrumental ; ziemniak|Kartoffel|Instrumental Pl. m · nach z|m ; i|und|Konjunktion ; surówka|Rohkostsalat|Instrumental Sg. f · nach z|f",
 "do|zu|Präposition + Genitiv · „do tego“ = dazu ; to|das|Genitiv Sg. n: tego ; kompot|Kompott (Fruchtgetränk)|Nominativ Sg. m|m ; z|aus|Präposition · Material → Genitiv ; jabłko|Apfel|Genitiv Pl. n · nach z (aus)|n",
 "cały|ganz|Nominativ Sg. m · passt zu zestaw ; zestaw|Set, Menü|Nominativ Sg. m|m ; kosztować|kosten|Präsens, er/sie/es ; trzydzieści|dreißig|Zahlwort ; dwa|zwei|Zahlwort, m ; złoty|Złoty (Währung)|Akkusativ Pl. · nach 2, 3, 4 steht der Nominativ Pl. (złote), ab 5 der Genitiv Pl. (złotych)|m",
 "zestaw|Set, Menü|Akkusativ Sg. m (= Nominativ)|m ; podawać|servieren, reichen|Präsens, wir ; od|von, ab|Präposition + Genitiv ; dwunasta|zwölf Uhr|Genitiv Sg. f · nach od ; do|bis|Präposition + Genitiv ; szesnasta|sechzehn Uhr|Genitiv Sg. f · nach do",
],
"m-pralka": [
 "dzień|Tag|„Dzień dobry“ = Guten Tag|m ; dobry|gut|Nominativ Sg. m ; tu|hier|Adverb ; Anna|Anna|Name ; Kowalska|Kowalska|Name (weibliche Form von Kowalski) ; właścicielka|Eigentümerin, Vermieterin|Nominativ Sg. f|f ; mieszkanie|Wohnung|Genitiv Sg. n: „der Wohnung“|n",
 "dzwonić|anrufen, klingeln|Präsens, ich · unvollendet (Paar: zadzwonić) ; w|in|„w sprawie“ = wegen, bezüglich ; sprawa|Angelegenheit|Lokativ Sg. f · nach w|f ; pralka|Waschmaschine|Genitiv Sg. f · nach „w sprawie“|f",
 "technik|Techniker|Nominativ Sg. m|m ; przyjść|kommen (vollendet)|Futur, er · vollendetes Präsens = Zukunft ; w|am|Präposition · Wochentag → Akkusativ ; czwartek|Donnerstag|Akkusativ Sg. m (= Nominativ)|m ; między|zwischen|Präposition · Ort, Zeit → Instrumental ; dziesiąta|zehn Uhr|Instrumental Sg. f · nach między ; a|und|„między … a …“ = zwischen … und … ; dwunasta|zwölf Uhr|Instrumental Sg. f · nach między",
 "prosić|bitten|Präsens, ich · „Proszę + Infinitiv“ = Bitte … ; być|sein|Infinitiv ; w|in|" + LOK + " ; dom|Haus, Zuhause|Lokativ Sg. m · „w domu“ = zu Hause|m ; albo|oder|Konjunktion ; zostawić|lassen, hinterlassen (vollendet)|Infinitiv ; klucz|Schlüssel|Akkusativ Sg. m (= Nominativ)|m ; u|bei|Präposition + Genitiv ; sąsiadka|Nachbarin|Genitiv Sg. f · nach u|f ; z|aus|Präposition · Herkunft → Genitiv ; mieszkanie|Wohnung|Genitiv Sg. n · nach z|n ; numer|Nummer|Nominativ Sg. m|m ; pięć|fünf|Zahlwort",
 "naprawa|Reparatur|Nominativ Sg. f|f ; być|sein|Präsens, er/sie/es ; za|für|„za darmo“ = kostenlos ; darmo|umsonst|nur in „za darmo“ ; płacić|zahlen|Präsens, ich ; ja|ich|Pronomen, betont am Satzende",
 "jeśli|wenn, falls|Konjunktion ; czwartek|Donnerstag|Nominativ Sg. m|m ; nie|nicht|Verneinung ; pasować|passen|Präsens, er/sie/es ; prosić|bitten|„proszę + Infinitiv“ = bitte … ; do|zu|Präposition + Genitiv · „dzwonić do kogoś“ = jemanden anrufen ; ja|ich|Genitiv: mnie ; zadzwonić|anrufen (vollendet)|Infinitiv ; do|bis|Präposition + Genitiv ; usłyszenie|das Hören|Genitiv Sg. n · „Do usłyszenia!“ = Auf Wiederhören!|n",
],
}
M = {
"m-kawa": "dzień|Tag|„Dzień dobry“ = Guten Tag|m ; dobry|gut|Nominativ Sg. m ; poprosić|bitten (vollendet)|Futur, ich · „Poproszę …“ = Ich hätte gern … ; duży|groß|Akkusativ Sg. f · passt zu kawę ; kawa|Kaffee|Akkusativ Sg. f · nach poproszę|f ; z|mit|Präposition + Instrumental ; mleko|Milch|Instrumental Sg. n · nach z|n ; bez|ohne|Präposition + Genitiv ; cukier|Zucker|Genitiv Sg. m · nach bez|m ; i|und|Konjunktion ; kawałek|Stück|Akkusativ Sg. m (= Nominativ)|m ; szarlotka|Apfelkuchen|Genitiv Sg. f · „ein Stück wovon?“ → Genitiv|f ; na|zum|„na wynos“ = zum Mitnehmen ; wynos|Mitnahme|nur in „na wynos“|m ; prosić|bitten|„proszę“ = bitte",
"m-rower": "dzień|Tag|„Dzień dobry“ = Guten Tag|m ; dobry|gut|Nominativ Sg. m ; pani|Frau (Anrede), Sie|Vokativ Sg. f (= Nominativ)|f ; Anna|Anna|Name, Vokativ (Anrede): Anno! ; w|am|Präposition · Wochentag → Akkusativ ; piątek|Freitag|Akkusativ Sg. m (= Nominativ)|m ; przyjeżdżać|ankommen (mit Fahrzeug)|Präsens, er/sie · unvollendet ; do|zu|Präposition + Genitiv ; ja|ich|Genitiv: mnie · „do mnie“ = zu mir ; koleżanka|Freundin, Kollegin|Nominativ Sg. f|f ; z|aus|Präposition · Herkunft → Genitiv ; Niemcy|Deutschland|Genitiv · Niemcy gibt es nur im Plural|pl ; zostać|bleiben (vollendet)|Futur, er/sie ; u|bei|Präposition + Genitiv ; ja|ich|Genitiv: mnie · „u mnie“ = bei mir ; tydzień|Woche|Akkusativ Sg. m · Zeitdauer|m ; czy|ob (Fragewort)|leitet Ja/Nein-Fragen ein ; móc|können|Präsens, er/sie ; zostawić|lassen (vollendet)|Infinitiv ; rower|Fahrrad|Akkusativ Sg. m (= Nominativ)|m ; w|in|" + LOK + " ; piwnica|Keller|Lokativ Sg. f · nach w|f ; dziękować|danken|Präsens, ich · „dziękuję“ = danke ; i|und|Konjunktion ; pozdrawiać|grüßen|Präsens, ich · „pozdrawiam“ = viele Grüße ; Semyon|Semyon|Name",
"m-lekarz": "od|seit|„od wczoraj“ = seit gestern ; wczoraj|gestern|Adverb ; mój|mein|Nominativ Sg. f · passt zu mama ; mama|Mama|Nominativ Sg. f|f ; mieć|haben|Präsens, er/sie ; silny|stark|Akkusativ Sg. m · passt zu ból ; ból|Schmerz|Akkusativ Sg. m (= Nominativ)|m ; głowa|Kopf|Genitiv Sg. f · „ból głowy“ = Schmerz des Kopfes|f ; i|und|Konjunktion ; być|sein|„jest jej niedobrze“ = ihr ist schlecht ; ona|sie|Dativ: jej = ihr ; niedobrze|schlecht, übel|Adverb ; nie|nicht|Verneinung ; brać|nehmen|Präsens, er/sie · unvollendet ; żaden|kein|Genitiv Pl. · nach Verneinung ; lekarstwo|Medikament|Genitiv Pl. n · nach Verneinung (nie bierze + Genitiv)|n",
}

def parse(s):
    out = []
    for e in s.split(" ; "):
        p = e.split("|"); assert len(p) in (3, 4), e
        out.append(p if len(p) == 4 else p + [""])
    return out

f = pathlib.Path(__file__).parent.parent / "texts.json"
d = json.loads(f.read_text(encoding="utf-8"))
for x in d["texts"]:
    if x["id"] in G:
        gl = []
        for (pl, _), s in zip(x["lines"], G[x["id"]]):
            toks, g = re.findall(W, pl), parse(s)
            assert len(toks) == len(g), (x["id"], pl, toks, [a[0] for a in g])
            gl.append(g)
        assert len(gl) == len(x["lines"]), x["id"]
        x["gl"] = gl
    if x["id"] in M:
        toks, g = re.findall(W, x["model"]), parse(M[x["id"]])
        assert len(toks) == len(g), (x["id"], toks, [a[0] for a in g])
        x["glm"] = g
f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok", sum(len(x.get("gl", [])) for x in d["texts"]), "Zeilen,", sum(1 for x in d["texts"] if "glm" in x), "Mustertexte")
