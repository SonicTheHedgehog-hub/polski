"""Kapitel 2 (A2): 20 eigene Lektionen nach den Themen von „Polski na dobry start“, Module 6–10.
Alle Dialoge selbst geschrieben. Ausführen nach tools/lessons_src.py: python3 tools/lessons_a2.py
Zeilenformat: (Sprecher, polnischer Satz, Wort-für-Wort mit Leerzeichen getrennt, Sinn, Tipp)"""
import json

L = [
 {"id": "c1", "book": "Modul 6", "title": "Która godzina?", "de": "Uhrzeit, um wie viel Uhr", "lines": [
  ("Semyon", "Przepraszam, która jest godzina?", "Entschuldigung, welche ist Stunde?", "Entschuldigung, wie spät ist es?", ""),
  ("Pani", "Jest wpół do dziewiątej.", "ist-es halb zu neunten.", "Es ist halb neun.", "wpół do dziewiątej = halb neun"),
  ("Semyon", "O nie! Spóźnię się do pracy.", "oh nein! verspäte-ich mich zu Arbeit.", "Oh nein! Ich komme zu spät zur Arbeit.", ""),
  ("Pani", "O której zaczyna pan pracę?", "um welcher beginnt Sie Arbeit?", "Um wie viel Uhr fangen Sie an zu arbeiten?", "o której? = um wie viel Uhr?"),
  ("Semyon", "O dziewiątej, a tramwaj jedzie dwadzieścia minut.", "um neunten, und Straßenbahn fährt zwanzig Minuten.", "Um neun, und die Straßenbahn braucht zwanzig Minuten.", ""),
  ("Pani", "To jeszcze pan zdąży. Powodzenia!", "dann noch Sie schafft-es. Viel-Glück!", "Dann schaffen Sie es noch. Viel Glück!", "")],
  "chunks": [("Która jest godzina?", "Wie spät ist es?"), ("Jest wpół do dziewiątej.", "Es ist halb neun."), ("O której?", "Um wie viel Uhr?"), ("o dziewiątej", "um neun"), ("Spóźnię się.", "Ich komme zu spät.")],
  "words": [("godzina", "Stunde; Uhr"), ("wpół do", "halb (vor der Uhrzeit)"), ("spóźnić się", "sich verspäten"), ("zaczynać", "anfangen"), ("minuta", "Minute"), ("zdążyć", "es rechtzeitig schaffen")],
  "qa": [("Ola", "Która jest godzina?", "Wie spät ist es?", "Jest wpół do dziewiątej.", "Es ist halb neun."), ("Ola", "O której zaczynasz pracę?", "Um wie viel Uhr fängst du an zu arbeiten?", "Zaczynam pracę o dziewiątej.", "Ich fange um neun an zu arbeiten.")],
  "grammar": ("Uhrzeit mit Ordnungszahlen", "Die Uhrzeit nennt man mit Ordnungszahlen in weiblicher Form, weil godzina weiblich ist: pierwsza, druga, trzecia … ósma, dziewiąta. Jest ósma = es ist acht. Um wie viel Uhr? O której? Danach steht der Lokativ: o ósmej, o dziewiątej, o dwunastej. Halb: wpół do + Genitiv der nächsten Stunde: wpół do dziewiątej = halb neun. Minuten: dziesięć po ósmej (8:10), za dziesięć dziewiąta (8:50)."),
  "tips": ["Im Alltag sagt man oft einfach die Zahlen: Jest ósma trzydzieści (8:30).", "Wie im Deutschen: wpół do dziewiątej ist halb neun, nicht halb zehn."]},

 {"id": "c2", "book": "Modul 6", "title": "Mój poranek", "de": "Der Morgen: reflexive Verben", "lines": [
  ("Ola", "Jak wygląda twój poranek?", "wie aussieht dein Morgen?", "Wie sieht dein Morgen aus?", ""),
  ("Semyon", "Budzę się o siódmej, ale wstaję dopiero o wpół do ósmej.", "wache-ich mich um siebten, aber stehe-auf-ich erst um halb zu achten.", "Ich wache um sieben auf, aber stehe erst um halb acht auf.", ""),
  ("Ola", "A potem?", "und dann?", "Und dann?", ""),
  ("Semyon", "Potem myję się, ubieram się i robię kawę.", "dann wasche-ich mich, ziehe-an-ich mich und mache-ich Kaffee.", "Dann wasche ich mich, ziehe mich an und mache Kaffee.", ""),
  ("Ola", "Jesz śniadanie w domu?", "isst-du Frühstück in Haus?", "Frühstückst du zu Hause?", ""),
  ("Semyon", "Nie, nie mam czasu. Jem kanapkę w tramwaju.", "nein, nicht habe-ich Zeit. esse-ich Brot in Straßenbahn.", "Nein, ich habe keine Zeit. Ich esse ein belegtes Brot in der Straßenbahn.", "nie mam czasu: nach Verneinung Genitiv"),
  ("Ola", "Ja zawsze jem śniadanie spokojnie!", "ich immer esse Frühstück ruhig!", "Ich frühstücke immer in Ruhe!", "")],
  "chunks": [("Budzę się o siódmej.", "Ich wache um sieben auf."), ("Wstaję o wpół do ósmej.", "Ich stehe um halb acht auf."), ("Myję się i ubieram się.", "Ich wasche mich und ziehe mich an."), ("Nie mam czasu.", "Ich habe keine Zeit."), ("Jem śniadanie.", "Ich frühstücke.")],
  "words": [("poranek", "Morgen (Tageszeit)"), ("budzić się", "aufwachen"), ("wstawać", "aufstehen"), ("myć się", "sich waschen"), ("ubierać się", "sich anziehen"), ("śniadanie", "Frühstück"), ("kanapka", "belegtes Brot")],
  "qa": [("Ola", "O której wstajesz?", "Um wie viel Uhr stehst du auf?", "Wstaję o siódmej.", "Ich stehe um sieben auf."), ("Ola", "Co robisz rano?", "Was machst du morgens?", "Myję się, ubieram się i jem śniadanie.", "Ich wasche mich, ziehe mich an und frühstücke.")],
  "grammar": ("Reflexive Verben mit się", "Viele Alltagsverben haben się (sich): budzić się (aufwachen), myć się (sich waschen), ubierać się (sich anziehen), spóźniać się (sich verspäten). się bleibt immer gleich: myję się, myjesz się, myje się, myjemy się. Es steht gern weit vorne: Potem się myję ist auch richtig. wstawać: wstaję, wstajesz, wstaje, wstajemy, wstajecie, wstają."),
  "tips": ["wstaję ≈ FSTA-je: w vor st klingt wie f.", "jeść ist unregelmäßig: jem, jesz, je, jemy, jecie, jedzą."]},

 {"id": "c3", "book": "Modul 6", "title": "Godziny pracy", "de": "Wochentage und Öffnungszeiten", "lines": [
  ("Semyon", "Dzień dobry, w jakich godzinach pracuje urząd?", "Tag guter, in welchen Stunden arbeitet Amt?", "Guten Tag, wann hat das Amt geöffnet?", ""),
  ("Urzędniczka", "Od poniedziałku do piątku, od ósmej do szesnastej.", "von Montag bis Freitag, von achten bis sechzehnten.", "Montag bis Freitag, von acht bis sechzehn Uhr.", "od … do + Genitiv"),
  ("Semyon", "A w sobotę?", "und am Samstag?", "Und am Samstag?", ""),
  ("Urzędniczka", "W soboty i w niedziele urząd jest zamknięty.", "an Samstagen und an Sonntagen Amt ist geschlossen.", "Samstags und sonntags ist das Amt geschlossen.", ""),
  ("Semyon", "Szkoda. Ja pracuję do siedemnastej.", "schade. ich arbeite bis siebzehnten.", "Schade. Ich arbeite bis siebzehn Uhr.", ""),
  ("Urzędniczka", "We wtorki jesteśmy otwarci do osiemnastej.", "an Dienstagen sind-wir geöffnet bis achtzehnten.", "Dienstags haben wir bis achtzehn Uhr geöffnet.", "we statt w vor w-"),
  ("Semyon", "Świetnie, to przyjdę we wtorek.", "toll, dann komme-ich am Dienstag.", "Toll, dann komme ich am Dienstag.", "")],
  "chunks": [("od poniedziałku do piątku", "von Montag bis Freitag"), ("od ósmej do szesnastej", "von acht bis sechzehn Uhr"), ("w sobotę", "am Samstag"), ("Urząd jest zamknięty.", "Das Amt ist geschlossen."), ("Przyjdę we wtorek.", "Ich komme am Dienstag.")],
  "words": [("urząd", "Amt, Behörde"), ("poniedziałek", "Montag"), ("wtorek", "Dienstag"), ("sobota", "Samstag"), ("niedziela", "Sonntag"), ("zamknięty", "geschlossen"), ("otwarty", "geöffnet")],
  "qa": [("Ola", "W jakich godzinach pracujesz?", "Wann arbeitest du?", "Pracuję od dziewiątej do siedemnastej.", "Ich arbeite von neun bis siebzehn Uhr."), ("Ola", "Kiedy masz wolne?", "Wann hast du frei?", "Mam wolne w sobotę i w niedzielę.", "Ich habe am Samstag und am Sonntag frei.")],
  "grammar": ("Wochentage, od … do …", "poniedziałek, wtorek, środa, czwartek, piątek, sobota, niedziela. Am … heißt w + Akkusativ: w poniedziałek, we wtorek, w środę, w sobotę. Regelmäßig steht im Plural: w soboty (samstags), we wtorki (dienstags). od … do … verlangt den Genitiv: od poniedziałku do piątku, od ósmej do szesnastej."),
  "tips": ["Vor Wörtern mit w- oder f- wird w zu we: we wtorek, we Wrocławiu.", "środa heißt wörtlich „die Mitte“, wie Mittwoch."]},

 {"id": "c4", "book": "Modul 6", "title": "Plany na weekend", "de": "Pläne: die Zukunft", "lines": [
  ("Ola", "Co będziesz robić w weekend?", "was wirst-du machen an Wochenende?", "Was machst du am Wochenende?", ""),
  ("Semyon", "W sobotę będę sprzątać mieszkanie, a potem będę czytać.", "am Samstag werde-ich aufräumen Wohnung, und dann werde-ich lesen.", "Am Samstag räume ich die Wohnung auf, und dann lese ich.", "będę + Infinitiv"),
  ("Ola", "A w niedzielę? Może pojedziemy nad morze?", "und am Sonntag? vielleicht fahren-wir an Meer?", "Und am Sonntag? Fahren wir vielleicht ans Meer?", "nad + Akkusativ: ans Wasser"),
  ("Semyon", "Dobry pomysł! Będzie ładna pogoda?", "gute Idee! wird-sein schönes Wetter?", "Gute Idee! Wird das Wetter schön?", ""),
  ("Ola", "Tak, będzie słonecznie. Weźmiemy rowery.", "ja, wird-sein sonnig. nehmen-wir Fahrräder.", "Ja, es wird sonnig. Wir nehmen die Fahrräder.", ""),
  ("Semyon", "Super. Spotkamy się o dziesiątej na dworcu.", "super. treffen-wir uns um zehnten auf Bahnhof.", "Super. Wir treffen uns um zehn am Bahnhof.", "")],
  "chunks": [("Co będziesz robić w weekend?", "Was machst du am Wochenende?"), ("Będę sprzątać.", "Ich werde aufräumen."), ("Pojedziemy nad morze.", "Wir fahren ans Meer."), ("Będzie ładna pogoda.", "Das Wetter wird schön."), ("Spotkamy się na dworcu.", "Wir treffen uns am Bahnhof.")],
  "words": [("weekend", "Wochenende"), ("sprzątać", "aufräumen, putzen"), ("czytać", "lesen"), ("morze", "Meer"), ("pomysł", "Idee"), ("słonecznie", "sonnig"), ("dworzec", "Bahnhof")],
  "qa": [("Ola", "Co będziesz robić w sobotę?", "Was machst du am Samstag?", "W sobotę będę sprzątać mieszkanie.", "Am Samstag räume ich die Wohnung auf."), ("Ola", "Pojedziemy nad morze?", "Fahren wir ans Meer?", "Tak, dobry pomysł!", "Ja, gute Idee!")],
  "grammar": ("Zukunft: będę + Infinitiv", "Für Handlungen, die dauern oder sich wiederholen (unvollendet), bildet man die Zukunft mit być: będę, będziesz, będzie, będziemy, będziecie, będą + Infinitiv: będę czytać (ich werde lesen). Vollendete Verben haben keine Gegenwart, ihre Präsensform ist schon Zukunft: pojedziemy (wir fahren hin), spotkamy się (wir treffen uns), weźmiemy (wir nehmen)."),
  "tips": ["będę ≈ BEN-de: ę vor d klingt wie „en“.", "Statt będę czytać geht auch będę czytał (Mann) oder będę czytała (Frau)."]},

 {"id": "c5", "book": "Modul 7", "title": "Tramwajem czy autobusem?", "de": "Nach dem Weg fragen, Fahrkarten", "lines": [
  ("Semyon", "Przepraszam, jak dojechać do centrum?", "Entschuldigung, wie hinkommen zu Zentrum?", "Entschuldigung, wie komme ich ins Zentrum?", ""),
  ("Pani", "Najlepiej tramwajem numer osiem albo autobusem sto dwadzieścia.", "am-besten mit-Straßenbahn Nummer acht oder mit-Bus hundert zwanzig.", "Am besten mit der Straßenbahn Nummer acht oder mit dem Bus 120.", "Verkehrsmittel im Instrumental"),
  ("Semyon", "A gdzie jest przystanek?", "und wo ist Haltestelle?", "Und wo ist die Haltestelle?", ""),
  ("Pani", "Tam, po drugiej stronie ulicy.", "dort, auf zweiten Seite Straße.", "Dort, auf der anderen Straßenseite.", ""),
  ("Semyon", "Gdzie mogę kupić bilet?", "wo kann-ich kaufen Fahrkarte?", "Wo kann ich eine Fahrkarte kaufen?", ""),
  ("Pani", "W automacie w tramwaju albo w aplikacji. Musi pan skasować bilet!", "in Automaten in Straßenbahn oder in App. muss Sie entwerten Fahrkarte!", "Am Automaten in der Straßenbahn oder in der App. Sie müssen die Fahrkarte entwerten!", "skasować = entwerten"),
  ("Semyon", "Dziękuję bardzo za pomoc!", "danke sehr für Hilfe!", "Vielen Dank für die Hilfe!", "")],
  "chunks": [("Jak dojechać do centrum?", "Wie komme ich ins Zentrum?"), ("tramwajem numer osiem", "mit der Straßenbahn Nummer acht"), ("po drugiej stronie ulicy", "auf der anderen Straßenseite"), ("Gdzie mogę kupić bilet?", "Wo kann ich eine Fahrkarte kaufen?"), ("Musi pan skasować bilet.", "Sie müssen die Fahrkarte entwerten.")],
  "words": [("dojechać", "hinkommen (mit Fahrzeug)"), ("tramwaj", "Straßenbahn"), ("autobus", "Bus"), ("bilet", "Fahrkarte"), ("automat", "Automat"), ("skasować", "entwerten"), ("pomoc", "Hilfe")],
  "qa": [("Ola", "Jak jeździsz do pracy?", "Wie fährst du zur Arbeit?", "Jeżdżę do pracy tramwajem.", "Ich fahre mit der Straßenbahn zur Arbeit."), ("Pani", "Gdzie jest przystanek?", "Wo ist die Haltestelle?", "Przystanek jest po drugiej stronie ulicy.", "Die Haltestelle ist auf der anderen Straßenseite.")],
  "grammar": ("Instrumental, jechać und jeździć", "Womit? steht ohne Präposition im Instrumental: tramwajem, autobusem, pociągiem, samochodem, rowerem. Zu Fuß: pieszo. jechać ist eine Fahrt jetzt oder einmal: Jadę do centrum. jeździć ist regelmäßig: Jeżdżę do pracy tramwajem (ich fahre immer mit der Straßenbahn). Genauso iść (jetzt) und chodzić (oft): idę, chodzę."),
  "tips": ["skasować heißt entwerten, nicht kassieren.", "po drugiej stronie heißt wörtlich „auf der zweiten Seite“, also gegenüber."]},

 {"id": "c6", "book": "Modul 7", "title": "Na dworcu", "de": "Fahrkarte kaufen, wohin?", "lines": [
  ("Semyon", "Dzień dobry, poproszę bilet do Krakowa na jutro.", "Tag guter, bitte-ich Fahrkarte nach Krakau für morgen.", "Guten Tag, eine Fahrkarte nach Krakau für morgen, bitte.", "do + Genitiv: wohin?"),
  ("Kasjerka", "W jedną stronę czy w obie strony?", "in eine Richtung oder in beide Richtungen?", "Einfach oder hin und zurück?", ""),
  ("Semyon", "W obie strony. Wracam w niedzielę.", "in beide Richtungen. kehre-zurück-ich am Sonntag.", "Hin und zurück. Ich komme am Sonntag zurück.", ""),
  ("Kasjerka", "Pociąg odjeżdża o siódmej dwadzieścia z peronu trzeciego.", "Zug fährt-ab um siebten zwanzig von Bahnsteig dritten.", "Der Zug fährt um 7:20 von Bahnsteig drei ab.", ""),
  ("Semyon", "Ile kosztuje bilet?", "wie-viel kostet Fahrkarte?", "Was kostet die Fahrkarte?", ""),
  ("Kasjerka", "Sto czterdzieści złotych. Płaci pan kartą?", "hundert vierzig Złoty. zahlt Sie mit-Karte?", "140 Złoty. Zahlen Sie mit Karte?", ""),
  ("Semyon", "Tak, kartą. Czy to pociąg bezpośredni?", "ja, mit-Karte. ob das Zug direkter?", "Ja, mit Karte. Ist das ein direkter Zug?", ""),
  ("Kasjerka", "Tak, bez przesiadki. Miłej podróży!", "ja, ohne Umsteigen. angenehmer Reise!", "Ja, ohne Umsteigen. Gute Reise!", "Wünsche im Genitiv")],
  "chunks": [("bilet do Krakowa", "eine Fahrkarte nach Krakau"), ("w obie strony", "hin und zurück"), ("Pociąg odjeżdża o siódmej.", "Der Zug fährt um sieben ab."), ("z peronu trzeciego", "von Bahnsteig drei"), ("Miłej podróży!", "Gute Reise!")],
  "words": [("pociąg", "Zug"), ("peron", "Bahnsteig"), ("odjeżdżać", "abfahren"), ("wracać", "zurückkehren"), ("bezpośredni", "direkt"), ("przesiadka", "Umsteigen"), ("podróż", "Reise")],
  "qa": [("Kasjerka", "Dokąd pan jedzie?", "Wohin fahren Sie?", "Jadę do Krakowa.", "Ich fahre nach Krakau."), ("Kasjerka", "W jedną stronę czy w obie strony?", "Einfach oder hin und zurück?", "W obie strony, poproszę.", "Hin und zurück, bitte.")],
  "grammar": ("do und z + Genitiv", "Wohin in eine Stadt oder ein Land? do + Genitiv: do Krakowa, do Warszawy, do Gdańska, do Polski, do Niemiec. Woher? z + Genitiv: z Berlina, z peronu trzeciego. Ans Meer, in die Berge: nad morze, w góry. Fahrplanzeiten sagt man mit Zahlen: o siódmej dwadzieścia (7:20)."),
  "tips": ["Geld: dwa złote, trzy złote, vier złote, ab fünf złotych: sto czterdzieści złotych.", "bezpośredni ≈ bes-posch-RED-ni."]},

 {"id": "c7", "book": "Modul 7", "title": "Gdzie byłeś wczoraj?", "de": "Die Vergangenheit", "lines": [
  ("Ola", "Gdzie byłeś wczoraj? Dzwoniłam do ciebie trzy razy!", "wo warst-du gestern? rief-an-ich zu dir drei Mal!", "Wo warst du gestern? Ich habe dich dreimal angerufen!", "dzwoniłam: Frau spricht"),
  ("Semyon", "Przepraszam, byłem w Krakowie.", "Entschuldigung, war-ich in Krakau.", "Entschuldigung, ich war in Krakau.", ""),
  ("Ola", "W Krakowie? Co tam robiłeś?", "in Krakau? was dort machtest-du?", "In Krakau? Was hast du dort gemacht?", ""),
  ("Semyon", "Byłem na konferencji. Cały dzień siedziałem na sali.", "war-ich auf Konferenz. ganzen Tag saß-ich in Saal.", "Ich war auf einer Konferenz. Ich saß den ganzen Tag im Saal.", ""),
  ("Ola", "A wieczorem? Byłeś na rynku?", "und abends? warst-du auf Markt?", "Und am Abend? Warst du auf dem Marktplatz?", ""),
  ("Semyon", "Tak, jadłem kolację z kolegami. Telefon był w hotelu.", "ja, aß-ich Abendessen mit Kollegen. Telefon war in Hotel.", "Ja, ich habe mit Kollegen zu Abend gegessen. Das Handy lag im Hotel.", ""),
  ("Ola", "Następnym razem napisz SMS-a!", "nächstes Mal schreib SMS!", "Schreib nächstes Mal eine SMS!", "")],
  "chunks": [("Gdzie byłeś wczoraj?", "Wo warst du gestern?"), ("Byłem w Krakowie.", "Ich war in Krakau."), ("Co tam robiłeś?", "Was hast du dort gemacht?"), ("cały dzień", "den ganzen Tag"), ("następnym razem", "nächstes Mal")],
  "words": [("wczoraj", "gestern"), ("konferencja", "Konferenz"), ("sala", "Saal"), ("siedzieć", "sitzen"), ("hotel", "Hotel"), ("raz", "Mal"), ("napisać", "schreiben (vollendet)")],
  "qa": [("Ola", "Gdzie byłeś wczoraj?", "Wo warst du gestern?", "Wczoraj byłem w pracy.", "Gestern war ich auf der Arbeit."), ("Ola", "Co robiłeś wieczorem?", "Was hast du am Abend gemacht?", "Wieczorem czytałem książkę.", "Am Abend habe ich ein Buch gelesen.")],
  "grammar": ("Die Vergangenheit", "Man nimmt den Infinitiv ohne -ć und hängt -ł- mit Endung an. Mann: byłem, byłeś, był. Frau: byłam, byłaś, była. Es: było. Plural: byliśmy (Männer oder gemischt), byłyśmy (nur Frauen), byli, były. Genauso: robić → robiłem, czytać → czytałem, dzwonić → dzwoniłam. jeść ist unregelmäßig: jadłem, jadłam."),
  "tips": ["Als Frau sagt man: byłam, robiłam, jadłam.", "Bei byliśmy liegt die Betonung auf -li-: by-LI-śmy."]},

 {"id": "c8", "book": "Modul 7", "title": "Mój urlop", "de": "Vom Urlaub erzählen: Aspekt", "lines": [
  ("Ola", "Jak było na urlopie?", "wie war-es auf Urlaub?", "Wie war der Urlaub?", ""),
  ("Semyon", "Wspaniale! Pojechałem z bratem do Zakopanego.", "großartig! fuhr-ich mit Bruder nach Zakopane.", "Großartig! Ich bin mit meinem Bruder nach Zakopane gefahren.", ""),
  ("Ola", "Chodziliście po górach?", "gingt-ihr durch Bergen?", "Seid ihr in den Bergen gewandert?", ""),
  ("Semyon", "Tak, codziennie chodziliśmy po górach, a w czwartek weszliśmy na Giewont.", "ja, täglich gingen-wir durch Bergen, und am Donnerstag stiegen-hinauf-wir auf Giewont.", "Ja, wir sind jeden Tag gewandert, und am Donnerstag sind wir auf den Giewont gestiegen.", "chodziliśmy: oft · weszliśmy: einmal, geschafft"),
  ("Ola", "Zrobiłeś dużo zdjęć?", "machtest-du viel Fotos?", "Hast du viele Fotos gemacht?", ""),
  ("Semyon", "Ponad dwieście! Ale wszystkie są podobne: góry, góry, góry.", "über zweihundert! aber alle sind ähnlich: Berge, Berge, Berge.", "Über zweihundert! Aber alle sind ähnlich: Berge, Berge, Berge.", "")],
  "chunks": [("Jak było na urlopie?", "Wie war der Urlaub?"), ("Pojechałem do Zakopanego.", "Ich bin nach Zakopane gefahren."), ("Chodziliśmy po górach.", "Wir sind in den Bergen gewandert."), ("Weszliśmy na szczyt.", "Wir sind auf den Gipfel gestiegen."), ("Zrobiłem dużo zdjęć.", "Ich habe viele Fotos gemacht.")],
  "words": [("urlop", "Urlaub"), ("wspaniale", "großartig"), ("chodzić po górach", "in den Bergen wandern"), ("codziennie", "täglich"), ("wejść", "hinaufsteigen, hineingehen"), ("podobny", "ähnlich")],
  "qa": [("Ola", "Jak było na urlopie?", "Wie war der Urlaub?", "Było wspaniale!", "Es war großartig!"), ("Ola", "Dokąd pojechałeś?", "Wohin bist du gefahren?", "Pojechałem do Zakopanego.", "Ich bin nach Zakopane gefahren.")],
  "grammar": ("Aspekt in der Vergangenheit", "Unvollendet (robić, chodzić) beschreibt, was dauerte oder sich wiederholte: Codziennie chodziliśmy po górach. Vollendet (zrobić, wejść, pojechać) beschreibt ein Ergebnis: Weszliśmy na Giewont. Zrobiłem dużo zdjęć. Wer nach dem Ergebnis fragt, nimmt vollendet: Zrobiłeś zdjęcia? Wer fragt, womit jemand beschäftigt war, nimmt unvollendet: Co robiłeś?"),
  "tips": ["Zakopane ist ein Adjektiv: do Zakopanego, w Zakopanem.", "po + Lokativ heißt hier „herum, durch“: po górach, po mieście."]},

 {"id": "c9", "book": "Modul 8", "title": "Jaka będzie pogoda?", "de": "Wetter und Temperatur", "lines": [
  ("Ola", "Słyszałeś prognozę pogody na jutro?", "hörtest-du Vorhersage Wetters für morgen?", "Hast du die Wettervorhersage für morgen gehört?", ""),
  ("Semyon", "Tak. Rano będzie pochmurno, a po południu będzie padać deszcz.", "ja. morgens wird-sein bewölkt, und nach Mittag wird fallen Regen.", "Ja. Morgens wird es bewölkt, und am Nachmittag regnet es.", ""),
  ("Ola", "Jaka będzie temperatura?", "welche wird-sein Temperatur?", "Wie warm wird es?", ""),
  ("Semyon", "Tylko pięć stopni. I będzie wiać silny wiatr.", "nur fünf Grad. und wird wehen starker Wind.", "Nur fünf Grad. Und es weht ein starker Wind.", ""),
  ("Ola", "To weź parasol i ciepłą kurtkę!", "dann nimm Regenschirm und warme Jacke!", "Dann nimm einen Regenschirm und eine warme Jacke mit!", ""),
  ("Semyon", "Nie mam ciepłej kurtki. Muszę kupić nową.", "nicht habe-ich warmer Jacke. muss-ich kaufen neue.", "Ich habe keine warme Jacke. Ich muss eine neue kaufen.", "nie mam + Genitiv")],
  "chunks": [("prognoza pogody", "Wettervorhersage"), ("Będzie pochmurno.", "Es wird bewölkt."), ("Będzie padać deszcz.", "Es wird regnen."), ("pięć stopni", "fünf Grad"), ("Weź parasol!", "Nimm einen Regenschirm mit!")],
  "words": [("pogoda", "Wetter"), ("pochmurno", "bewölkt"), ("deszcz", "Regen"), ("padać", "fallen; regnen"), ("stopień", "Grad"), ("wiatr", "Wind"), ("parasol", "Regenschirm")],
  "qa": [("Ola", "Jaka będzie jutro pogoda?", "Wie wird morgen das Wetter?", "Jutro będzie padać deszcz.", "Morgen wird es regnen."), ("Ola", "Jaka jest dzisiaj temperatura?", "Wie warm ist es heute?", "Dzisiaj jest pięć stopni.", "Heute sind es fünf Grad.")],
  "grammar": ("Wetter: es ist, es wird", "Beim Wetter steht oft ein Adverb auf -o: jest zimno (kalt), ciepło (warm), pochmurno (bewölkt), słonecznie (sonnig). Zukunft: będzie zimno. Vergangenheit: było zimno. Regen und Schnee: pada deszcz (es regnet), pada śnieg (es schneit). Temperatur: jeden stopień, dwa stopnie, pięć stopni (ab 5 Genitiv Plural)."),
  "tips": ["Minusgrade: minus pięć stopni.", "weź ist der Imperativ von wziąć (nehmen): Weź parasol!"]},

 {"id": "c10", "book": "Modul 8", "title": "Kupuję kurtkę", "de": "Kleidung, Größe, Steigerung", "lines": [
  ("Sprzedawczyni", "Dzień dobry, w czym mogę pomóc?", "Tag guter, in was kann-ich helfen?", "Guten Tag, womit kann ich helfen?", ""),
  ("Semyon", "Szukam ciepłej kurtki na zimę.", "suche-ich warmer Jacke für Winter.", "Ich suche eine warme Winterjacke.", "szukać + Genitiv"),
  ("Sprzedawczyni", "Jaki rozmiar pan nosi?", "welche Größe Sie trägt?", "Welche Größe tragen Sie?", ""),
  ("Semyon", "Czterdzieści osiem. Czy macie tę kurtkę w kolorze granatowym?", "vierzig acht. ob habt-ihr diese Jacke in Farbe dunkelblauer?", "Achtundvierzig. Haben Sie diese Jacke in Dunkelblau?", ""),
  ("Sprzedawczyni", "Tak, proszę. Przymierzalnia jest tam.", "ja, bitte. Umkleidekabine ist dort.", "Ja, bitte. Die Umkleidekabine ist dort.", ""),
  ("Semyon", "Jest trochę za mała. Ma pani większą?", "ist etwas zu klein. hat Sie größere?", "Sie ist etwas zu klein. Haben Sie eine größere?", ""),
  ("Sprzedawczyni", "Proszę, pięćdziesiąt. Ta jest tańsza, bo jest na promocji.", "bitte, fünfzig. diese ist billiger, weil ist auf Aktion.", "Bitte, Größe fünfzig. Diese ist billiger, weil sie im Angebot ist.", "")],
  "chunks": [("W czym mogę pomóc?", "Womit kann ich helfen?"), ("Szukam ciepłej kurtki.", "Ich suche eine warme Jacke."), ("Jaki rozmiar pan nosi?", "Welche Größe tragen Sie?"), ("Jest za mała.", "Sie ist zu klein."), ("na promocji", "im Angebot")],
  "words": [("kurtka", "Jacke"), ("zima", "Winter"), ("rozmiar", "Größe"), ("nosić", "tragen"), ("kolor", "Farbe"), ("granatowy", "dunkelblau"), ("przymierzalnia", "Umkleidekabine"), ("tańszy", "billiger")],
  "qa": [("Sprzedawczyni", "W czym mogę pomóc?", "Womit kann ich helfen?", "Szukam ciepłej kurtki.", "Ich suche eine warme Jacke."), ("Sprzedawczyni", "Jak leży kurtka?", "Wie sitzt die Jacke?", "Jest trochę za mała.", "Sie ist etwas zu klein.")],
  "grammar": ("Steigerung: größer, billiger", "Mit -szy oder -ejszy: tani → tańszy (billiger), ładny → ładniejszy, ciepły → cieplejszy. Unregelmäßig: duży → większy, mały → mniejszy, dobry → lepszy, zły → gorszy. Am meisten: naj- davor: najtańszy, największy. Zu klein: za mały, za mała. tę ist der Akkusativ von ta: Biorę tę kurtkę."),
  "tips": ["In Polen gelten dieselben Kleidergrößen wie in Deutschland.", "Biorę ją! heißt: Ich nehme sie!"]},

 {"id": "c11", "book": "Modul 8", "title": "Boli mnie głowa", "de": "Krank sein: was tut weh?", "lines": [
  ("Ola", "Co ci jest? Źle wyglądasz.", "was dir ist? schlecht siehst-aus-du.", "Was hast du? Du siehst schlecht aus.", ""),
  ("Semyon", "Boli mnie głowa i gardło. Chyba jestem chory.", "tut-weh mich Kopf und Hals. wohl bin-ich krank.", "Mir tun Kopf und Hals weh. Ich bin wohl krank.", ""),
  ("Ola", "Masz gorączkę?", "hast-du Fieber?", "Hast du Fieber?", ""),
  ("Semyon", "Trzydzieści osiem stopni. Bolą mnie też plecy.", "dreißig acht Grad. tun-weh mich auch Rücken.", "38 Grad. Auch mein Rücken tut weh.", "plecy ist Plural, darum bolą"),
  ("Ola", "Musisz iść do lekarza. Zadzwoń do przychodni!", "musst-du gehen zu Arzt. ruf-an zu Praxis!", "Du musst zum Arzt. Ruf in der Praxis an!", ""),
  ("Semyon", "Masz rację. A teraz idę do łóżka.", "hast-du Recht. und jetzt gehe-ich zu Bett.", "Du hast recht. Und jetzt gehe ich ins Bett.", ""),
  ("Ola", "Pij dużo herbaty z cytryną i miodem.", "trink viel Tee mit Zitrone und Honig.", "Trink viel Tee mit Zitrone und Honig.", "")],
  "chunks": [("Co ci jest?", "Was hast du?"), ("Boli mnie głowa.", "Mir tut der Kopf weh."), ("Bolą mnie plecy.", "Mir tut der Rücken weh."), ("Jestem chory.", "Ich bin krank."), ("Musisz iść do lekarza.", "Du musst zum Arzt.")],
  "words": [("głowa", "Kopf"), ("gardło", "Hals, Rachen"), ("plecy", "Rücken"), ("chory", "krank"), ("gorączka", "Fieber"), ("boleć", "wehtun"), ("cytryna", "Zitrone"), ("miód", "Honig")],
  "qa": [("Ola", "Co cię boli?", "Was tut dir weh?", "Boli mnie głowa.", "Mir tut der Kopf weh."), ("Ola", "Masz gorączkę?", "Hast du Fieber?", "Tak, mam trzydzieści osiem stopni.", "Ja, ich habe 38 Grad.")],
  "grammar": ("boli mnie: mir tut weh", "Was wehtut, ist das Subjekt, die Person steht im Akkusativ: Boli mnie głowa (wörtlich: mich schmerzt der Kopf). Mehrere Dinge oder Pluralwörter: Bolą mnie nogi, bolą mnie plecy. Andere Personen: boli cię (dich), boli go (ihn), boli ją (sie). Fragen: Co cię boli? Co ci jest?"),
  "tips": ["Körperteile: głowa, gardło, brzuch (Bauch), ząb (Zahn), noga (Bein), ręka (Hand, Arm).", "pij ist der Imperativ von pić: Pij dużo wody!"]},

 {"id": "c12", "book": "Modul 8", "title": "U specjalisty", "de": "Beim Facharzt: höfliche Bitten", "lines": [
  ("Lekarz", "Dzień dobry, proszę usiąść. Co panu dolega?", "Tag guter, bitte hinsetzen. was Ihnen fehlt?", "Guten Tag, setzen Sie sich bitte. Was fehlt Ihnen?", "panu: Dativ von pan"),
  ("Semyon", "Od tygodnia boli mnie ucho i źle słyszę.", "seit Woche tut-weh mich Ohr und schlecht höre-ich.", "Seit einer Woche tut mir das Ohr weh und ich höre schlecht.", ""),
  ("Lekarz", "Proszę pokazać. Mhm, to zapalenie ucha.", "bitte zeigen. mhm, das Entzündung Ohrs.", "Zeigen Sie bitte. Mhm, das ist eine Ohrenentzündung.", ""),
  ("Semyon", "Czy to coś poważnego?", "ob das etwas Ernstes?", "Ist das etwas Ernstes?", ""),
  ("Lekarz", "Nie, ale trzeba brać antybiotyk przez siedem dni.", "nein, aber man-muss nehmen Antibiotikum während sieben Tage.", "Nein, aber Sie müssen sieben Tage lang ein Antibiotikum nehmen.", "przez = während, lang"),
  ("Lekarz", "Tu jest recepta. Proszę przyjść na kontrolę za tydzień.", "hier ist Rezept. bitte kommen zu Kontrolle in Woche.", "Hier ist das Rezept. Kommen Sie bitte in einer Woche zur Kontrolle.", ""),
  ("Semyon", "Dobrze. Czy potrzebuję zwolnienia?", "gut. ob brauche-ich Krankschreibung?", "Gut. Brauche ich eine Krankschreibung?", "potrzebować + Genitiv")],
  "chunks": [("Co panu dolega?", "Was fehlt Ihnen?"), ("Źle słyszę.", "Ich höre schlecht."), ("Czy to coś poważnego?", "Ist das etwas Ernstes?"), ("Trzeba brać antybiotyk.", "Man muss ein Antibiotikum nehmen."), ("Proszę przyjść za tydzień.", "Kommen Sie bitte in einer Woche.")],
  "words": [("specjalista", "Facharzt"), ("ucho", "Ohr"), ("słyszeć", "hören"), ("zapalenie", "Entzündung"), ("poważny", "ernst"), ("recepta", "Rezept"), ("kontrola", "Kontrolle"), ("zwolnienie", "Krankschreibung")],
  "qa": [("Lekarz", "Co panu dolega?", "Was fehlt Ihnen?", "Boli mnie ucho.", "Mir tut das Ohr weh."), ("Lekarz", "Od kiedy pana boli?", "Seit wann tut es Ihnen weh?", "Od tygodnia.", "Seit einer Woche.")],
  "grammar": ("Höfliche Bitten: proszę + Infinitiv, trzeba", "Ärzte und Ämter bitten höflich mit proszę + Infinitiv: Proszę usiąść (setzen Sie sich bitte), proszę pokazać, proszę przyjść. trzeba + Infinitiv heißt „man muss“: Trzeba brać lekarstwa. Zeitdauer: przez + Akkusativ: przez siedem dni (sieben Tage lang). In einer Woche: za tydzień. Seit: od + Genitiv: od tygodnia."),
  "tips": ["Zu einer Ärztin oder Patientin: Co pani dolega?", "Die Krankschreibung nennt man oft L4 (el-cztery)."]},

 {"id": "c13", "book": "Modul 9", "title": "Ogłoszenie o pracę", "de": "Stellenanzeigen lesen", "lines": [
  ("Ola", "Zobacz, tu jest ciekawe ogłoszenie o pracę.", "schau, hier ist interessante Anzeige über Arbeit.", "Schau, hier ist eine interessante Stellenanzeige.", ""),
  ("Semyon", "Kogo szukają?", "wen suchen-sie?", "Wen suchen sie?", ""),
  ("Ola", "Firma w Gdyni szuka inżyniera z doświadczeniem.", "Firma in Gdingen sucht Ingenieur mit Erfahrung.", "Eine Firma in Gdynia sucht einen Ingenieur mit Erfahrung.", "szukać + Genitiv"),
  ("Semyon", "Jakie są wymagania?", "welche sind Anforderungen?", "Was sind die Anforderungen?", ""),
  ("Ola", "Trzy lata doświadczenia, prawo jazdy i znajomość języka polskiego.", "drei Jahre Erfahrung, Recht Fahrens und Kenntnis Sprache polnischen.", "Drei Jahre Erfahrung, Führerschein und Polnischkenntnisse.", ""),
  ("Semyon", "Polskiego? To dla mnie motywacja!", "Polnisch? das für mich Motivation!", "Polnisch? Das ist eine Motivation für mich!", ""),
  ("Ola", "Wyślij CV i list motywacyjny do końca miesiąca.", "schick Lebenslauf und Brief motivierenden bis Ende Monats.", "Schick deinen Lebenslauf und ein Anschreiben bis Ende des Monats.", "")],
  "chunks": [("ogłoszenie o pracę", "Stellenanzeige"), ("Firma szuka inżyniera.", "Die Firma sucht einen Ingenieur."), ("z doświadczeniem", "mit Erfahrung"), ("Jakie są wymagania?", "Was sind die Anforderungen?"), ("do końca miesiąca", "bis Ende des Monats")],
  "words": [("ogłoszenie", "Anzeige"), ("doświadczenie", "Erfahrung"), ("wymagania", "Anforderungen"), ("prawo jazdy", "Führerschein"), ("znajomość", "Kenntnis"), ("wysłać", "schicken"), ("list motywacyjny", "Anschreiben")],
  "qa": [("Ola", "Jakiej pracy szukasz?", "Was für eine Arbeit suchst du?", "Szukam pracy jako inżynier.", "Ich suche Arbeit als Ingenieur."), ("Ola", "Masz prawo jazdy?", "Hast du einen Führerschein?", "Tak, mam prawo jazdy.", "Ja, ich habe einen Führerschein.")],
  "grammar": ("Genitiv nach szukać und bei zwei Nomen", "szukać (suchen) verlangt den Genitiv: szukam pracy, szukają inżyniera. Nach Mengen steht der Genitiv: dużo pracy, trzy lata doświadczenia. Folgen zwei Nomen aufeinander, steht das zweite im Genitiv wie unser „des“: prawo jazdy (Recht des Fahrens), znajomość języka (Kenntnis der Sprache), koniec miesiąca."),
  "tips": ["jako heißt „als“: pracuję jako inżynier (danach Nominativ).", "CV spricht man auf Polnisch „si-wi“."]},

 {"id": "c14", "book": "Modul 9", "title": "Co umiesz?", "de": "Fähigkeiten: umieć, znać, wiedzieć", "lines": [
  ("Ola", "Co umiesz robić oprócz pracy inżyniera?", "was kannst-du machen außer Arbeit Ingenieurs?", "Was kannst du außer deiner Arbeit als Ingenieur?", ""),
  ("Semyon", "Umiem dobrze gotować i trochę grać na gitarze.", "kann-ich gut kochen und etwas spielen auf Gitarre.", "Ich kann gut kochen und ein bisschen Gitarre spielen.", "grać na + Lokativ: Instrument"),
  ("Ola", "A jakie języki znasz?", "und welche Sprachen kennst-du?", "Und welche Sprachen sprichst du?", ""),
  ("Semyon", "Znam niemiecki i angielski. A polski znam coraz lepiej!", "kenne-ich Deutsch und Englisch. und Polnisch kenne-ich immer besser!", "Ich spreche Deutsch und Englisch. Und Polnisch immer besser!", ""),
  ("Ola", "Wiesz, że nasza szkoła szuka kogoś do kursu gotowania?", "weißt-du, dass unsere Schule sucht jemanden für Kurs Kochens?", "Weißt du, dass unsere Schule jemanden für einen Kochkurs sucht?", ""),
  ("Semyon", "Nie wiedziałem! Potrafię uczyć, ale nie po polsku.", "nicht wusste-ich! vermag-ich unterrichten, aber nicht auf Polnisch.", "Das wusste ich nicht! Ich kann unterrichten, aber nicht auf Polnisch.", ""),
  ("Ola", "Jeszcze nie. Ale za rok na pewno!", "noch nicht. aber in Jahr auf sicher!", "Noch nicht. Aber in einem Jahr bestimmt!", "")],
  "chunks": [("Co umiesz robić?", "Was kannst du?"), ("Umiem gotować.", "Ich kann kochen."), ("grać na gitarze", "Gitarre spielen"), ("Znam niemiecki.", "Ich spreche Deutsch."), ("coraz lepiej", "immer besser")],
  "words": [("umieć", "können (gelernt)"), ("potrafić", "können, schaffen"), ("znać", "kennen"), ("wiedzieć", "wissen"), ("gotować", "kochen"), ("język", "Sprache"), ("na pewno", "bestimmt")],
  "qa": [("Ola", "Co umiesz robić?", "Was kannst du?", "Umiem dobrze gotować.", "Ich kann gut kochen."), ("Ola", "Jakie języki znasz?", "Welche Sprachen sprichst du?", "Znam niemiecki i angielski.", "Ich spreche Deutsch und Englisch.")],
  "grammar": ("Können und wissen", "umieć: etwas Gelerntes können: umiem pływać (schwimmen). potrafić: es schaffen, fähig sein: potrafię to zrobić. móc: können, weil es möglich oder erlaubt ist: mogę przyjść. znać + Akkusativ: Menschen, Orte, Sprachen kennen: znam Olę, znam polski. wiedzieć: eine Tatsache wissen: wiem, że …, nie wiem, gdzie …"),
  "tips": ["Sprachen: znam polski oder mówię po polsku (ich spreche Polnisch).", "Sport mit w + Akkusativ: grać w piłkę (Fußball spielen)."]},

 {"id": "c15", "book": "Modul 9", "title": "Rozmowa kwalifikacyjna", "de": "Vorstellungsgespräch: seit wann?", "lines": [
  ("Pani Nowak", "Dzień dobry, proszę opowiedzieć coś o sobie.", "Tag guter, bitte erzählen etwas über sich.", "Guten Tag, erzählen Sie bitte etwas über sich.", ""),
  ("Semyon", "Nazywam się Semyon. Od pięciu lat pracuję jako inżynier.", "nenne-ich mich Semyon. seit fünf Jahren arbeite-ich als Ingenieur.", "Ich heiße Semyon. Seit fünf Jahren arbeite ich als Ingenieur.", "od + Genitiv mit Präsens"),
  ("Pani Nowak", "Dlaczego chce pan zmienić pracę?", "warum will Sie wechseln Arbeit?", "Warum möchten Sie die Stelle wechseln?", ""),
  ("Semyon", "Szukam nowych wyzwań. Interesują mnie duże projekty.", "suche-ich neuer Herausforderungen. interessieren mich große Projekte.", "Ich suche neue Herausforderungen. Mich interessieren große Projekte.", ""),
  ("Pani Nowak", "Jakie są pana mocne strony?", "welche sind Ihre starken Seiten?", "Was sind Ihre Stärken?", ""),
  ("Semyon", "Jestem dokładny, lubię pracować w zespole i szybko się uczę.", "bin-ich genau, mag-ich arbeiten in Team und schnell mich lerne-ich.", "Ich bin genau, arbeite gern im Team und lerne schnell.", ""),
  ("Pani Nowak", "Dziękuję. Odezwiemy się w przyszłym tygodniu.", "danke. melden-wir uns in nächster Woche.", "Danke. Wir melden uns nächste Woche.", "")],
  "chunks": [("Proszę opowiedzieć coś o sobie.", "Erzählen Sie bitte etwas über sich."), ("Od pięciu lat pracuję jako inżynier.", "Seit fünf Jahren arbeite ich als Ingenieur."), ("Szukam nowych wyzwań.", "Ich suche neue Herausforderungen."), ("Lubię pracować w zespole.", "Ich arbeite gern im Team."), ("Odezwiemy się.", "Wir melden uns.")],
  "words": [("rozmowa kwalifikacyjna", "Vorstellungsgespräch"), ("opowiedzieć", "erzählen"), ("zmienić", "wechseln, ändern"), ("wyzwanie", "Herausforderung"), ("mocna strona", "Stärke"), ("dokładny", "genau"), ("zespół", "Team")],
  "qa": [("Pani Nowak", "Od kiedy pan pracuje jako inżynier?", "Seit wann arbeiten Sie als Ingenieur?", "Od pięciu lat.", "Seit fünf Jahren."), ("Pani Nowak", "Jakie są pana mocne strony?", "Was sind Ihre Stärken?", "Jestem dokładny i szybko się uczę.", "Ich bin genau und lerne schnell.")],
  "grammar": ("Seit wann? od + Genitiv mit Präsens", "Was seit einer Zeit andauert, steht wie im Deutschen im Präsens: Od pięciu lat pracuję jako inżynier. Die Zeit steht im Genitiv: od roku, od dwóch lat, od pięciu lat, od tygodnia. Im Gespräch spricht man höflich mit pan und pani in der 3. Person: Czy pani …? Jakie są pana mocne strony?"),
  "tips": ["uczyć się heißt lernen, uczyć (ohne się) heißt lehren.", "„Odezwiemy się“ hört man oft am Ende von Gesprächen: Wir melden uns."]},

 {"id": "c16", "book": "Modul 9", "title": "Pierwszy dzień w pracy", "de": "Neue Kollegen: pan, pani und du", "lines": [
  ("Pani Nowak", "Witamy w firmie! To jest pana biurko.", "begrüßen-wir in Firma! das ist Ihr Schreibtisch.", "Willkommen in der Firma! Das ist Ihr Schreibtisch.", ""),
  ("Semyon", "Dziękuję. Kto jeszcze pracuje w tym pokoju?", "danke. wer noch arbeitet in diesem Zimmer?", "Danke. Wer arbeitet noch in diesem Raum?", ""),
  ("Pani Nowak", "Pan Marek i pani Kasia. Proszę się poznać.", "Herr Marek und Frau Kasia. bitte sich kennenlernen.", "Herr Marek und Frau Kasia. Lernen Sie sich bitte kennen.", ""),
  ("Marek", "Cześć, jestem Marek. Mówmy sobie na ty!", "hallo, bin-ich Marek. sagen-wir uns auf du!", "Hallo, ich bin Marek. Lass uns du sagen!", "na ty = per du"),
  ("Semyon", "Chętnie. O której jest przerwa na lunch?", "gern. um welcher ist Pause für Mittagessen?", "Gern. Um wie viel Uhr ist Mittagspause?", ""),
  ("Marek", "O dwunastej. Chodź z nami do stołówki!", "um zwölften. komm mit uns zu Kantine!", "Um zwölf. Komm mit uns in die Kantine!", "")],
  "chunks": [("Witamy w firmie!", "Willkommen in der Firma!"), ("To jest pana biurko.", "Das ist Ihr Schreibtisch."), ("Mówmy sobie na ty!", "Lass uns du sagen!"), ("przerwa na lunch", "Mittagspause"), ("Chodź z nami!", "Komm mit uns!")],
  "words": [("biurko", "Schreibtisch"), ("firma", "Firma"), ("poznać się", "sich kennenlernen"), ("przerwa", "Pause"), ("stołówka", "Kantine"), ("kolega z pracy", "Arbeitskollege")],
  "qa": [("Marek", "Jak ci się podoba pierwszy dzień?", "Wie gefällt dir der erste Tag?", "Bardzo mi się podoba.", "Er gefällt mir sehr."), ("Marek", "Idziesz z nami do stołówki?", "Kommst du mit in die Kantine?", "Tak, chętnie!", "Ja, gern!")],
  "grammar": ("pan, pani und na ty", "Fremde, Ältere und Vorgesetzte spricht man mit pan (Herr) und pani (Frau) an, das Verb steht in der 3. Person: Pan pracuje? Pani wie? Mehrere Personen: państwo. Das Duzen schlägt meist die ältere oder ranghöhere Person vor: Mówmy sobie na ty. Der Imperativ für „wir“ endet auf -my: mówmy, chodźmy, zróbmy."),
  "tips": ["„Witamy“ heißt wörtlich „wir begrüßen“ und bedeutet Willkommen.", "z + Instrumental: z nami (mit uns), z tobą (mit dir)."]},

 {"id": "c17", "book": "Modul 10", "title": "Szkoła w Polsce", "de": "Das Schulsystem, Ordnungszahlen", "lines": [
  ("Semyon", "Ola, jak wygląda szkoła w Polsce?", "Ola, wie aussieht Schule in Polen?", "Ola, wie ist die Schule in Polen aufgebaut?", ""),
  ("Ola", "Dzieci idą do szkoły podstawowej, kiedy mają siedem lat.", "Kinder gehen zu Schule grundlegenden, wenn haben-sie sieben Jahre.", "Kinder kommen in die Grundschule, wenn sie sieben Jahre alt sind.", ""),
  ("Semyon", "Jak długo trwa szkoła podstawowa?", "wie lange dauert Schule grundlegende?", "Wie lange dauert die Grundschule?", ""),
  ("Ola", "Osiem lat. Potem jest liceum, technikum albo szkoła zawodowa.", "acht Jahre. dann ist Lyzeum, Technikum oder Schule berufliche.", "Acht Jahre. Danach gibt es das Lyzeum, das Technikum oder die Berufsschule.", ""),
  ("Semyon", "A matura?", "und Abitur?", "Und das Abitur?", ""),
  ("Ola", "Maturę zdaje się na końcu liceum albo technikum.", "Abitur legt-ab man an Ende Lyzeums oder Technikums.", "Das Abitur macht man am Ende des Lyzeums oder des Technikums.", "zdawać egzamin = eine Prüfung ablegen"),
  ("Semyon", "Uczysz w liceum, prawda?", "unterrichtest-du in Lyzeum, Wahrheit?", "Du unterrichtest am Lyzeum, oder?", ""),
  ("Ola", "Nie, w szkole podstawowej. Uczę w czwartej klasie.", "nein, in Schule grundlegender. unterrichte-ich in vierter Klasse.", "Nein, an der Grundschule. Ich unterrichte in der vierten Klasse.", "")],
  "chunks": [("szkoła podstawowa", "Grundschule"), ("Jak długo trwa?", "Wie lange dauert es?"), ("zdawać maturę", "das Abitur machen"), ("w czwartej klasie", "in der vierten Klasse"), ("…, prawda?", "…, oder? (nicht wahr?)")],
  "words": [("szkoła", "Schule"), ("dziecko", "Kind"), ("trwać", "dauern"), ("liceum", "Lyzeum (Gymnasium)"), ("matura", "Abitur"), ("zdawać", "ablegen (Prüfung)"), ("klasa", "Klasse")],
  "qa": [("Ola", "Ile lat trwa szkoła podstawowa?", "Wie viele Jahre dauert die Grundschule?", "Szkoła podstawowa trwa osiem lat.", "Die Grundschule dauert acht Jahre."), ("Ola", "Gdzie uczysz?", "Wo unterrichtest du?", "Uczę w szkole podstawowej.", "Ich unterrichte an der Grundschule.")],
  "grammar": ("Ordnungszahlen, „man“ mit się", "pierwszy, drugi, trzeci, czwarty, piąty, szósty, siódmy, ósmy. Sie verhalten sich wie Adjektive: pierwsza klasa, w czwartej klasie (Lokativ). „Man“ drückt man mit się aus: zdaje się maturę (man macht das Abitur), mówi się (man sagt). Mit „…, prawda?“ am Satzende fragt man nach Zustimmung."),
  "tips": ["liceum ≈ li-TSE-um, betont auf der vorletzten Silbe.", "Das Schuljahr beginnt Anfang September."]},

 {"id": "c18", "book": "Modul 10", "title": "Pierwszy dzień w szkole", "de": "In der Klasse: der Imperativ", "lines": [
  ("Ola", "Dzień dobry, dzieci! Dzisiaj mamy nowego ucznia.", "Tag guter, Kinder! heute haben-wir neuen Schüler.", "Guten Tag, Kinder! Heute haben wir einen neuen Schüler.", ""),
  ("Tomek", "Cześć, mam na imię Tomek. Jestem z Niemiec.", "hallo, habe-ich auf Namen Tomek. bin-ich aus Deutschland.", "Hallo, ich heiße Tomek. Ich komme aus Deutschland.", ""),
  ("Ola", "Tomku, usiądź obok Zosi. Ona ci pomoże.", "Tomek, setz-dich neben Zosia. sie dir wird-helfen.", "Tomek, setz dich neben Zosia. Sie hilft dir.", "Tomku: Anrede (Vokativ)"),
  ("Tomek", "Proszę pani, gdzie mam powiesić kurtkę?", "bitte Frau, wo soll-ich aufhängen Jacke?", "Frau Lehrerin, wo soll ich meine Jacke aufhängen?", "So sprechen Kinder die Lehrerin an"),
  ("Ola", "W szatni na dole. A teraz otwórzcie zeszyty.", "in Garderobe auf unten. und jetzt öffnet Hefte.", "In der Garderobe unten. Und jetzt öffnet eure Hefte.", ""),
  ("Tomek", "Przepraszam, zapomniałem zeszytu.", "Entschuldigung, vergaß-ich Heft.", "Entschuldigung, ich habe mein Heft vergessen.", "zapomnieć + Genitiv"),
  ("Ola", "Nic nie szkodzi. Dziś dostaniesz kartkę.", "nichts nicht schadet. heute bekommst-du Blatt.", "Macht nichts. Heute bekommst du ein Blatt Papier.", "")],
  "chunks": [("Mam na imię Tomek.", "Ich heiße Tomek."), ("Usiądź obok Zosi.", "Setz dich neben Zosia."), ("Proszę pani!", "Frau Lehrerin! (Anrede)"), ("Otwórzcie zeszyty.", "Öffnet eure Hefte."), ("Nic nie szkodzi.", "Macht nichts.")],
  "words": [("uczeń", "Schüler"), ("usiąść", "sich hinsetzen"), ("obok", "neben"), ("szatnia", "Garderobe"), ("zeszyt", "Heft"), ("zapomnieć", "vergessen"), ("kartka", "Blatt (Papier)")],
  "qa": [("Ola", "Jak masz na imię?", "Wie heißt du?", "Mam na imię Tomek.", "Ich heiße Tomek."), ("Ola", "Skąd jesteś?", "Woher kommst du?", "Jestem z Niemiec.", "Ich komme aus Deutschland.")],
  "grammar": ("Imperativ: du und ihr", "Der Imperativ kommt vom Präsensstamm: usiąść → usiądź (setz dich), otworzyć → otwórz (öffne), pisać → pisz (schreib). Für mehrere Personen hängt man -cie an: usiądźcie, otwórzcie, piszcie. Verneint nimmt man meist das unvollendete Verb: Nie otwieraj! Nie siadaj!"),
  "tips": ["Kinder sagen zur Lehrerin „proszę pani“, zum Lehrer „proszę pana“.", "Niemcy (Deutschland) ist ein Pluralwort: z Niemiec, do Niemiec, w Niemczech."]},

 {"id": "c19", "book": "Modul 10", "title": "Praca domowa", "de": "Hausaufgaben: müssen und können", "lines": [
  ("Mama Tomka", "Tomek, odrobiłeś już lekcje?", "Tomek, erledigtest-du schon Hausaufgaben?", "Tomek, hast du deine Hausaufgaben schon gemacht?", ""),
  ("Tomek", "Jeszcze nie. Muszę napisać wypracowanie po polsku.", "noch nicht. muss-ich schreiben Aufsatz auf Polnisch.", "Noch nicht. Ich muss einen Aufsatz auf Polnisch schreiben.", ""),
  ("Mama Tomka", "Na jaki temat?", "auf welches Thema?", "Zu welchem Thema?", ""),
  ("Tomek", "Mój ulubiony zwierzak. Napiszę o naszym psie.", "mein liebstes Tier. schreibe-ich über unseren Hund.", "Mein Lieblingstier. Ich schreibe über unseren Hund.", "o + Lokativ: o psie"),
  ("Mama Tomka", "Dobrze. Ile zdań musisz napisać?", "gut. wie-viele Sätze musst-du schreiben?", "Gut. Wie viele Sätze musst du schreiben?", ""),
  ("Tomek", "Dziesięć. Wczoraj musiałem nauczyć się wiersza na pamięć.", "zehn. gestern musste-ich lernen mich Gedicht auf Gedächtnis.", "Zehn. Gestern musste ich ein Gedicht auswendig lernen.", ""),
  ("Mama Tomka", "To dzisiaj będzie łatwiej. Potem możesz grać.", "dann heute wird-sein leichter. dann kannst-du spielen.", "Dann ist es heute leichter. Danach darfst du spielen.", "")],
  "chunks": [("odrobić lekcje", "die Hausaufgaben machen"), ("Muszę napisać wypracowanie.", "Ich muss einen Aufsatz schreiben."), ("Na jaki temat?", "Zu welchem Thema?"), ("Musiałem się nauczyć.", "Ich musste lernen."), ("na pamięć", "auswendig")],
  "words": [("praca domowa", "Hausaufgabe"), ("wypracowanie", "Aufsatz"), ("temat", "Thema"), ("ulubiony", "Lieblings-"), ("zwierzak", "Tier (Haustier)"), ("zdanie", "Satz"), ("wiersz", "Gedicht")],
  "qa": [("Mama Tomka", "Odrobiłeś lekcje?", "Hast du die Hausaufgaben gemacht?", "Jeszcze nie, ale zaraz odrobię.", "Noch nicht, aber gleich."), ("Mama Tomka", "Co musisz napisać?", "Was musst du schreiben?", "Muszę napisać wypracowanie.", "Ich muss einen Aufsatz schreiben.")],
  "grammar": ("musieć und móc in allen Zeiten", "musieć (müssen): muszę, musisz, musi, musimy, musicie, muszą. Vergangenheit: musiałem, musiałam. Zukunft: będę musiał, będę musiała. móc (können, dürfen): mogę, możesz, może. Vergangenheit: mogłem, mogłam. Danach immer der Infinitiv: muszę napisać, możesz grać."),
  "tips": ["Hausaufgaben heißen in der Schule oft einfach lekcje: odrabiać lekcje.", "nauczyć się + Genitiv: nauczyć się wiersza (ein Gedicht lernen)."]},

 {"id": "c20", "book": "Modul 10", "title": "Zebranie z rodzicami", "de": "Elternabend: der Konditional", "lines": [
  ("Mama Tomka", "Dzień dobry, pani Olu. Jak sobie radzi Tomek?", "Tag guter, Frau Ola. wie sich zurechtkommt Tomek?", "Guten Tag, Frau Ola. Wie kommt Tomek zurecht?", "pani Olu: höflich mit Vorname"),
  ("Ola", "Bardzo dobrze. Jest pilny i ma dużo kolegów.", "sehr gut. ist-er fleißig und hat viel Freunde.", "Sehr gut. Er ist fleißig und hat viele Freunde.", ""),
  ("Mama Tomka", "A jak mu idzie polski?", "und wie ihm geht Polnisch?", "Und wie läuft es mit Polnisch?", ""),
  ("Ola", "Coraz lepiej, ale ma problemy z pisaniem.", "immer besser, aber hat Probleme mit Schreiben.", "Immer besser, aber er hat Probleme beim Schreiben.", ""),
  ("Mama Tomka", "Chciałabym mu pomóc. Co pani radzi?", "möchte-ich ihm helfen. was Sie rät?", "Ich würde ihm gern helfen. Was raten Sie?", "chciałabym: Frau spricht"),
  ("Ola", "Dobrze by było, gdyby czytał codziennie dziesięć minut.", "gut würde sein, wenn-würde las-er täglich zehn Minuten.", "Es wäre gut, wenn er jeden Tag zehn Minuten lesen würde.", ""),
  ("Mama Tomka", "Świetny pomysł. Będziemy czytać razem!", "toller Einfall. werden-wir lesen zusammen!", "Tolle Idee. Wir werden zusammen lesen!", "")],
  "chunks": [("Jak sobie radzi?", "Wie kommt er zurecht?"), ("Jest pilny.", "Er ist fleißig."), ("Jak mu idzie polski?", "Wie läuft es mit Polnisch?"), ("Chciałabym mu pomóc.", "Ich würde ihm gern helfen."), ("Dobrze by było, gdyby …", "Es wäre gut, wenn …")],
  "words": [("zebranie", "Versammlung, Elternabend"), ("rodzice", "Eltern"), ("radzić sobie", "zurechtkommen"), ("pilny", "fleißig"), ("pisanie", "Schreiben"), ("radzić", "raten"), ("chciałbym", "ich möchte (Mann)")],
  "qa": [("Ola", "Jak sobie radzisz z polskim?", "Wie kommst du mit Polnisch zurecht?", "Coraz lepiej!", "Immer besser!"), ("Ola", "Co chciałbyś robić w weekend?", "Was würdest du am Wochenende gern machen?", "Chciałbym pojechać nad morze.", "Ich würde gern ans Meer fahren.")],
  "grammar": ("Konditional: chciałbym, by, gdyby", "Der Konditional entsteht aus der Vergangenheit + by: chciałbym (Mann), chciałabym (Frau) = ich möchte, ich würde gern. Ebenso: mógłbym (ich könnte), byłoby (es wäre). „Wenn … würde“: gdyby + Vergangenheitsform: gdyby czytał (wenn er lesen würde). Höflich bitten: Czy mógłby pan …? (Könnten Sie …?)"),
  "tips": ["chciałbym ≈ CHTSCHAU-bym, die Betonung bleibt vorne.", "Auch im Café: Chciałbym kawę, poproszę."]},
]

D = json.load(open("lessons.json", encoding="utf-8"))
keep = [l for l in D["lessons"] if l.get("chapter") != "rodzina"]
out = []
for n in L:
    lines = []
    for who, pl, gl, sense, tip in n["lines"]:
        a, b = pl.split(), gl.split()
        assert len(a) == len(b), (n["id"], pl, len(a), len(b), list(zip(a, b)))
        ln = {"who": who, "t": [[x, y] for x, y in zip(a, b)], "sense": sense}
        if tip: ln["tip"] = tip
        lines.append(ln)
    out.append({"id": n["id"], "chapter": "rodzina", "book": n["book"], "title": n["title"], "de": n["de"], "lines": lines,
                "chunks": [list(c) for c in n["chunks"]], "words": [list(w) for w in n["words"]],
                "qa": [dict(zip(["who", "q", "qde", "a", "ade"], q)) for q in n["qa"]],
                "grammar": {"title": n["grammar"][0], "text": n["grammar"][1]}, "tips": n["tips"]})
assert len(out) == 20 and len({l["id"] for l in out}) == 20
D["lessons"] = keep + out
D["upcoming"]["rodzina"] = []
D["voices"]["speakers"].update({"Marek": "pl-PL-MarekNeural", "Lekarz": "pl-PL-MarekNeural", "Tomek": "pl-PL-MarekNeural", "Pani Nowak": "pl-PL-AgnieszkaNeural", "Mama Tomka": "pl-PL-AgnieszkaNeural"})
json.dump(D, open("lessons.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(D["lessons"]), "Lektionen insgesamt,", len(out), "in Kapitel 2")
