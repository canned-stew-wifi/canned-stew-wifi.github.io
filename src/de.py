from en import LAB_EN
D="29. Dezember 2026"
N=dict(name="Dosenfleisch & WLAN",lang="de",other="en",othername="English",
 files=dict(home='index.html',buy='kaufen.html',setup='einrichten.html',cb='cb-oder-mesh.html',kit='dose-packen.html',legal='kontakt.html'),
 nav=dict(home='Artikel',kit='Dose packen',buy='Was kaufen',setup='Einrichten'),
 legaltitle="Kontakt und Datenschutz",
 foot="Hier gibt es derzeit keine bezahlten Platzierungen und keine Affiliate-Links. Sollte sich das ändern, steht es direkt am Link.",
 rights="Schriften: Russo One und Golos Text, SIL Open Font License.",
 channel=("YouTube","https://www.youtube.com/channel/UCnDgzGyirsyItuSzji0d_sQ"),
 next="Lies weiter",watch="Zum Video",src="Quellen",
 topics=dict(radio="Funk ohne Netz",ready="Wenn alles ausfällt",odd="Seltsam, aber wahr"),all="Alles",h1="Die Geschichten hinter den Videos, mit allem, was nicht reingepasst hat",read="Lesen",
 kit=("Was kommt in deine Dose?","Vier Fragen, und du bekommst eine Ausrüstung mit Preisen, Shops und einer ehrlichen Liste, was sie nicht kann."))
ASK='''<section class="ask"><div class="wrap"><h2>Jetzt du</h2><p>Siehst du das anders, oder haben wir das Beste vergessen? Schreib es. Und wenn dein Funkgerät schweigt: welches Gerät, welches Land, und was steht auf dem Display?</p><p><a class="btn" href="https://www.youtube.com/channel/UCnDgzGyirsyItuSzji0d_sQ">Auf YouTube kommentieren</a></p></div></section>'''
P={}
P['home']=dict(title="Dosenfleisch & WLAN",desc="Funk, der ohne Netz läuft, was auf die Festplatte gehört, und Geschichten, die seltsam sind und stimmen.")
P['buy']=dict(title="Welches Mesh-Gerät zuerst kaufen?",desc="Drei Meshtastic-Geräte für den Einstieg mit Preisen und Shops in Deutschland.",img="deck",alt="LoRa-Messenger mit Tastatur",
lead="Kurz gesagt: T1000-E, wenn es einfach laufen soll. Heltec V4, wenn du gern bastelst. T-Deck Plus, wenn du nicht vom Handy abhängen willst.",body=f'''
<p>Eins vorweg, bevor du Geld ausgibst. Ein Mesh-Gerät ist ein Walkie-Talkie für Text: Am anderen Ende muss jemand sein. Gibt es in deiner Stadt schon ein Mesh, reicht ein Kästchen. Wenn du das nicht weißt, nimm zwei und gib das zweite dem Menschen, den du als Erstes erreichen willst.</p>
<div class="picks">
<div class="pick"><h3>SenseCAP T1000-E</h3><b class="big">rund 50 €</b><p>So groß wie eine Scheckkarte, gegen Spritzwasser dicht, GPS und Akku sind drin. Meshtastic ist schon drauf. Ein Display hat er nicht, deine Chats liegen also auf dem Handy.</p><p>Drin steckt der sparsame nRF52. In einem Test hielt eine Platine mit diesem Chip 12 Tage durch, mit einem Akku, den der alte Heltec V3 in 21 Stunden leer hatte.</p><ul><li><a href="https://www.berrybase.de/seeed-sensecap-card-tracker-t1000-e-fuer-meshtastic-lora-863-928-mhz-bluetooth-v5.1-ip65-700-mah">BerryBase</a>, 49,90 €, auf Lager</li>AMZLI(card)</ul></div>
<div class="pick"><h3>Heltec V4</h3><b class="big">ab rund 31 €</b><p>Der jüngere Bruder des V3 aus den Videos: kleines Display, WLAN, stärkerer Sender. Du bekommst eine nackte Platine und eine Antenne. Akku und Gehäuse sind deine Sache.</p><p>Er ist hungrig, also plan eine Powerbank oder ein Netzteil ein.</p><ul><li><a href="https://hexaspot.com/products/heltec-wifi-lora-32-v4">Hexaspot</a>, Niederlande, 30,90 €, Version R8 lieferbar</li><li><a href="https://openelab.de/collections/marken-heltec">OpenELAB</a>, 31,45 bis 39,85 €. Der Versand macht bis 6. Januar Pause</li>AMZLI(board)</ul></div>
<div class="pick"><h3>LilyGO T-Deck Plus</h3><b class="big">rund 99 €</b><p>„Und wo kriegst du in der Apokalypse ein Handy her?“, fragte ein Zuschauer unseres russischen Kanals. Stimmt schon. Der hier hat Display, Tastatur und GPS, du tippst direkt drauf.</p><p>Im Akkutest eines Bastlers hielt ein T-Deck 18 Stunden.</p><ul><li><a href="https://openelab.de/products/lilygo-t-deck-plus">OpenELAB</a>, 98,95 €, 868 MHz, zurzeit nur Vorbestellung</li>AMZLI(deck)</ul></div>
</div>
<p class="note">Preise und Bestand vom {D}, ohne Versand. Das ändert sich ständig, im Zweifel gilt die Seite des Shops. AMZNOTE</p>
<div class="warn"><b>In Deutschland: 868 MHz</b>915 MHz ist für Amerika, und kein Update macht aus dem einen das andere. Steht das Band nicht im Angebot, lass es liegen. T1000-E und Heltec V4 können beides.</div>
<h2>Und der T-Deck Max aus dem Video?</h2>
<p>Ein schönes Ding mit E-Paper-Display, aber als erstes Gerät ein Wagnis. Darauf läuft die Firmware Meck für MeshCore, an Meshtastic wird noch gebaut. Ä, Ö und Ü fehlen auf den Tasten. Kauf ihn, weil er dir gefällt, nicht weil du ihn brauchst.</p>
<h2>Was beim Bestellen gern vergessen wird</h2>
<ul><li><strong>Ein USB-Kabel, das Daten überträgt.</strong> Viele laden nur, dann sieht der Computer die Platine nie. Lässt sich damit eine Datei kopieren, passt es.</li><li><strong>Ein Akku für den Heltec.</strong> Lithium, 3,7 V, zweipoliger Stecker mit 1,25 mm. Vergleich vor dem Einstecken Plus und Minus mit der Beschriftung der Platine, denn nicht jeder Händler belegt den Stecker gleich.</li><li><strong>Ein besserer Platz statt einer besseren Antenne.</strong> Ein billiger Knoten am Dachfenster schlägt einen teuren auf dem Fußboden.</li></ul>
<p>Ist er da? Dann <a href="@setup">richten wir ihn ein</a>.</p>''',
src=[("Heltec V4, technische Daten","https://heltec.org/project/wifi-lora-32-v4"),("T1000-E kommt mit Meshtastic, Hackster (englisch)","https://www.hackster.io/news/seeed-s-new-ruggedized-sensecap-t1000-e-card-tracker-comes-with-meshtastic-pre-loaded-ed4addb953d5"),("USB-Kabel und Antenne, Meshtastic-Doku (englisch)","https://meshtastic.org/docs/getting-started/")])
L=LAB_EN.replace('PFX','de-')
for a,b in [("Will these two hear each other?","Hören sich die beiden?"),("Your node","Dein Knoten"),("The neighbor's","Der vom Nachbarn"),
 ('<option value="US">US</option><option value="EU">EU_868</option>','<option value="EU">EU_868</option><option value="US">US</option>'),
 ('<option>LongFast</option><option selected>LongTurbo</option><option>MediumFast</option>','<option selected>LongFast</option><option>LongTurbo</option><option>MediumFast</option>'),
 ('<option>LongFast</option><option>LongTurbo</option><option>MediumFast</option>','<option>LongFast</option><option>LongTurbo</option><option selected>MediumFast</option>'),
 ("Yes, if they're in range","Ja, wenn sie in Reichweite sind"),("No, not even on the same table","Nein, nicht mal auf demselben Tisch"),
 ("Same region, same preset. As long as nobody renamed the primary channel, they share one frequency.","Gleiche Region, gleiches Preset. Solange niemand den Hauptkanal umbenannt hat, funken sie auf derselben Frequenz."),
 ("Different regions mean different frequencies.","Andere Region, andere Frequenz."),
 ("Same band, but a different speed. To each other they are just noise.","Gleiches Band, aber anderes Tempo. Füreinander sind sie bloß Rauschen."),
 ("LongFast sits on 906.875 MHz, LongTurbo on 908.750. They don't even listen in the same place.","LongFast liegt auf 906,875 MHz, LongTurbo auf 908,750. Sie hören nicht mal an derselben Stelle zu."),
 ("LongTurbo is too wide for the European band, so it isn't allowed there.","LongTurbo ist zu breit für das europäische Band und dort nicht erlaubt.")]:
    assert a in L,a; L=L.replace(a,b)
P['setup']=dict(title="Meshtastic einrichten: vom Karton bis zur ersten Nachricht",desc="Meshtastic in Deutschland einrichten und herausfinden, warum der Knoten niemanden hört.",img="boards",alt="Zwei Funkplatinen schreiben sich Nachrichten",
lead="Plan für den ersten einen Abend ein und für den zweiten zehn Minuten. Die meisten scheitern gar nicht am Flashen. Sie scheitern an einer Einstellung namens Preset.",body='''
<ol class="steps">
<li><h3>Erst die Antenne, dann der Strom</h3><p>Schraub die Antenne an, bevor du das Kabel einsteckst. Ohne sie kann sich die Platine den eigenen Funkchip grillen. Beim T1000-E sitzt die Antenne innen, da entfällt das.</p></li>
<li><h3>Firmware aufspielen</h3><p>Steht Meshtastic auf der Packung, ist sie schon drauf. Für einen nackten Heltec öffnest du <a href="https://flasher.meshtastic.org">flasher.meshtastic.org</a> in Chrome oder Edge (andere Browser können das nicht), schließt die Platine an und wählst genau dein Modell. V3 und V4 sind zwei verschiedene Einträge.</p><p>Sieht der Computer die Platine nicht, tausch zuerst das Kabel, bevor du irgendetwas anderes änderst.</p></li>
<li><h3>Mit dem Handy koppeln</h3><p>Installier die Meshtastic-App, öffne den Tab „Connect“ und tipp deinen Knoten an. Hat er ein Display, zeigt er eine sechsstellige PIN. Ohne Display ist es 123456, und die solltest du danach ändern, denn die kennt jeder.</p></li>
<li><h3>Region auf EU_868 stellen</h3><p>Vorher sendet das Gerät überhaupt nicht. Wähl nie eine andere Region, nur weil sie mehr Leistung erlaubt. In EU_868 darf ein Knoten höchstens 10 Prozent der Zeit senden, darauf achtet die Firmware selbst.</p></li>
<li><h3>Preset prüfen</h3><p>In den LoRa-Einstellungen steht das Modem-Preset. Es legt fest, wie schnell das Gerät redet, und zwei Knoten mit verschiedenen Presets hören sich nicht. Dazu gleich mehr, denn genau da kommt die Stille her.</p></li>
<li><h3>Sag was</h3><p>Schreib in den Hauptkanal. Ein Häkchen heißt nur, dass irgendein Knoten in der Nähe deine Nachricht wiederholt hat. Willst du sicher sein, dass sie beim Freund ankam, schick eine Direktnachricht: Da bestätigt sein Knoten den Empfang.</p></li>
</ol>
<h2>Alles läuft, und keiner ist da</h2>
<p>Ein neuer Knoten startet in Deutschland auf <strong>LongFast</strong>. Große Netze sind aber längst umgezogen, weil es ihnen dort zu voll wurde: Berlin empfiehlt MediumFast, Hessen funkt auf ShortSlow. Kommst du mit Werkseinstellung nach Berlin, stehst du mitten in der Menge und hörst nichts.</p>
LAB
<p>Finde also zuerst heraus, was bei dir üblich ist. Für <a href="https://codeberg.org/berlinmesh/meshwiki/wiki/Empfohlene-Einstellungen">Berlin</a> und <a href="https://meshhessen.de/">Hessen</a> steht es auf den Seiten der Gruppen, für andere Orte hilft die <a href="https://meshtastic.org/docs/community/local-groups/">Liste der lokalen Gruppen</a>. Ab Firmware 2.8 kann die App auch selbst suchen: „Local Mesh Discovery“ probiert die Presets nacheinander durch und zählt, wer antwortet.</p>
<p>Und lass den Namen des Hauptkanals, wie er ist. Aus ihm berechnet das Gerät seine Frequenz. Wo es mehrere Plätze im Band gibt, ziehst du mit „Familie“ unbemerkt um. Für private Chats legst du einen zweiten Kanal an.</p>
<h2>Immer noch still?</h2>
<table class="stack"><thead><tr><th>Was du siehst</th><th>Was du probierst</th></tr></thead><tbody>
<tr><td>Computer erkennt die Platine nicht</td><td>Anderes Kabel. Dann anderer USB-Anschluss.</td></tr>
<tr><td>Handy findet den Knoten nicht</td><td>Stell dich daneben und schau, ob Bluetooth an ist. Bei Geräten mit Farb-Touchscreen ist es ab Werk aus, schalt es dort im Menü ein.</td></tr>
<tr><td>Nach einer Stunde null Knoten</td><td>Region und Preset mit der Gruppe vor Ort vergleichen. Danach den Knoten ans höchste Fenster stellen.</td></tr>
<tr><td>Alte Knoten in der Liste, keine Antwort</td><td>Die Liste überlebt jede Umstellung. Vielleicht siehst du Leute, die du gar nicht mehr hören kannst.</td></tr>
<tr><td>Zu Hause geht es, im Wald nicht</td><td>Einen der beiden nach oben bringen. Bäume und Hügel schaden diesem Funk viel mehr als Entfernung.</td></tr></tbody></table>
<h2>Falls bei dir MeshCore läuft</h2>
<p>Das ist ein anderes Netz auf denselben Platinen und hört Meshtastic nicht. Du flashst es über <a href="https://flasher.meshcore.io">flasher.meshcore.io</a>, nimmst die Companion-Version für Bluetooth, koppelst sie mit der MeshCore-App und wählst das Preset „EU/UK (Narrow)“: 869,618 MHz, Bandbreite 62,5, SF8, CR8. Dann schickst du ein Flood-Advert, damit die anderen von dir wissen. Ein Repeater muss in Reichweite sein, denn Taschengeräte leiten dort fremde Nachrichten nicht weiter.</p>'''.replace('LAB',L),
src=[("Erste Schritte, Meshtastic-Doku (englisch)","https://meshtastic.org/docs/getting-started/"),("Das lokale Mesh finden, Meshtastic-Doku (englisch)","https://meshtastic.org/docs/getting-started/joining-your-local-mesh/"),("Region und LoRa, Meshtastic-Doku (englisch)","https://meshtastic.org/docs/configuration/radio/lora/"),("Bluetooth-PIN, Meshtastic-Doku (englisch)","https://meshtastic.org/docs/configuration/radio/bluetooth/"),("Preset-Umstellungen in Deutschland, Mesh Dresden","https://meshdresden.eu/meshtastic-preset-umstellungen-in-deutschland/"),("MeshCore in Europa (englisch)","https://meshcoreeurope.org/en/get-started/")])
P['cb']=dict(title="CB-Funk oder Mesh: Kommt drauf an, wo du stehst",desc="CB-Funk oder Meshtastic, mit deutschen Regeln, Geräten und Preisen.",img="cb",alt="CB-Funkgerät neben einer kleinen Mesh-Platine",
lead="CB-Funk ruft in die Dunkelheit: Ist da wer? Mesh steckt den eigenen Leuten einen Zettel zu, wenn du nicht rufen willst.",body='''
<p>Unter jedem Mesh-Video schreibt jemand: „Kauf dir doch ein Funkgerät.“ Da ist was dran. Beim CB-Funk drückst du die Taste und redest, und Fremde antworten. Keine App, keine Firmware, kein Preset. Dafür will er eine große Antenne, eine Autobatterie und Leute, die genau in dem Moment zuhören.</p>
<h2>Die Höhe macht die Arbeit</h2>
<p>So weit dürfen zwei CB-Antennen auseinander sein, bevor der Horizont dazwischenkommt:</p>
<div class="bars"><div>Zwei Autos, Antennen auf 2 m <strong>gut 11 km</strong><i style="width:33%"></i></div><div>Zwei Lkw, 3,5 m <strong>15 km</strong><i style="width:43%"></i></div><div>Dach eines Neunstöckers zum Wochenendhaus <strong>35 km</strong><i style="width:100%"></i></div></div>
<p class="note">Für flaches Land berechnet, nicht gemessen. Gelände und Störungen ziehen noch etwas ab.</p>
<p>Jetzt ein Hügel dazwischen, 40 Meter über der direkten Linie. Rechnerisch kommt CB rund 8-mal schwächer an, Mesh fast 80-mal. Die lange CB-Welle beugt sich drüber, die kurze prallt dagegen. Mesh hat dafür einen anderen Trick: Stell einen Knoten auf den Hügel, und beide Seiten hören ihn.</p>
<h2>Also was jetzt?</h2>
<table class="stack"><thead><tr><th>Wo du bist</th><th>Was du nimmst</th></tr></thead><tbody>
<tr><td>Auf der Autobahn</td><td>CB. Deutsche Fernfahrer sind meist auf Kanal 9 in AM, und das Auto ist die halbe Antenne.</td></tr>
<tr><td>Im Wald, zu Fuß</td><td>Mesh. Ein CB-Handgerät mit kurzer Antenne verliert fast die ganze Leistung, ein hoch aufgehängter Knoten leitet für die ganze Gruppe weiter.</td></tr>
<tr><td>Zwischen Hügeln</td><td>CB aus dem Auto. Mesh, wenn oben ein Knoten stehen kann.</td></tr>
<tr><td>Wochenendhaus und Wohnung</td><td>CB mit Antenne auf beiden Dächern, wenn du eine Stimme hören willst.</td></tr>
<tr><td>In der Stadt</td><td>Mesh, wenn es Knoten gibt. CB geht im Rauschen unter.</td></tr></tbody></table>
<h2>Was der Einstieg kostet</h2>
<p>Das <a href="https://geizhals.de/albrecht-ae6110-a1377085.html">Albrecht AE 6110</a> gibt es ab 59,90 Euro (GeizhalsAMZ(cb)). Es ist klein, kann AM und FM und schaltet auf Wunsch per Stimme auf Senden (VOX). Dazu brauchst du eine Magnetfußantenne fürs Autodach, zum Beispiel die <a href="https://geizhals.de/albrecht-ml-145-mit-magnetfuss-6305-a1975686.html">Albrecht ML-145</a> ab 46,99 Euro (GeizhalsAMZ(whip)). Spar lieber am Gerät als an ihr: Ein billiges Funkgerät an einer guten Antenne schlägt das Gegenteil.</p>
<p class="note">Preise vom 29. Dezember 2026, ohne Versand. AMZNOTE</p>
<div class="warn"><b>Vor dem ersten Funkspruch: SWR messen</b>Das Stehwellenverhältnis (SWR) zeigt, wie viel Leistung von der Antenne zurückkommt. Dafür brauchst du ein Messgerät oder ein Funkgerät mit eingebautem. Miss auf Kanal 1 und 40, im Freien, mit geschlossenen Autotüren. Unter 2 ist sehr gut. Ab 3 nicht senden, das Gerät kann überhitzen.</div>
<h2>Die Regeln in Deutschland</h2>
<p>Keine Prüfung, keine Anmeldung, keine Gebühr. In FM hast du 80 Kanäle mit 4 Watt, in AM die Kanäle 1 bis 40 mit 4 Watt, in SSB ebenfalls 1 bis 40 mit 12 Watt. Zwei Haken gibt es:</p>
<ul><li>Auf den Kanälen 41 bis 80 sind feste Stationen in manchen Landkreisen an der Grenze nicht erlaubt. Und ab 10 Watt EIRP braucht eine feste Station eine Standortbescheinigung.</li><li>Am Steuer darfst du das Mikrofon nicht in der Hand halten. Das kostet 100 Euro und einen Punkt. Mit VOX oder fest montiertem Mikrofon geht es.</li></ul>
<p>Die Kurzfassung gibt es <a href="https://www.youtube.com/watch?v=sjsfmvMl3FM">im Video</a>. Und wenn es Mesh geworden ist: <a href="@buy">Das kannst du kaufen</a>.</p>''',
src=[("CB-Funk, Bundesnetzagentur","https://www.bundesnetzagentur.de/DE/Fachthemen/Telekommunikation/Frequenzen/SpezielleAnwendungen/CB-Funk/start.html"),("Vfg. 88/2026 im Amtsblatt 23/2026 (PDF)","https://www.bundesnetzagentur.de/DE/Allgemeines/Presse/Amtsblatt/Einzeldownloads/Amtsblatt_26_23.pdf?__blob=publicationFile&v=2"),("Kanäle und Regeln am Steuer, 12db.de","https://www.12db.de/cb-funk/"),("SWR messen, Cobra (englisch)","https://support.cobra.com/support/solutions/articles/47001184302-cb-swr"),("Werte zu Hügel und Wald: eigene Rechnung nach ITU-R P.526 und P.833","https://www.itu.int")])
P['legal']=dict(title="Kontakt und Datenschutz",desc="So erreichst du uns, und das speichert diese Seite über dich.",body='''<h2>Kontakt</h2><p><a href="mailto:popolam5050@gmail.com">popolam5050@gmail.com</a></p><h2>Datenschutz</h2><p>Diese Seite gehört zum YouTube-Kanal Dosenfleisch &amp; WLAN. Sie setzt keine Cookies, führt keine Statistik und lädt Schriften und Bilder von der eigenen Adresse.</p><p>Die Seiten liegen bei GitHub Pages. Rufst du eine auf, speichert GitHub aus Sicherheitsgründen deine IP-Adresse. Was damit passiert, steht in der <a href="https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement">Datenschutzerklärung von GitHub</a>.</p><p>Deine Antworten bei „Dose packen“ bleiben in deinem Browser. Links zu Shops, YouTube und anderen Seiten führen von hier weg, dort gelten deren eigene Regeln.</p><p>Links mit dem Zusatz „Anzeige“ führen zu Amazon. Klickst du darauf, erfährt Amazon, dass du von dieser Seite kommst, und kann bei sich Cookies setzen, um einen Kauf zuzuordnen. Mehr dazu steht in der <a href="https://www.amazon.de/gp/help/customer/display.html?nodeId=201909010">Datenschutzerklärung von Amazon</a>.</p>''',src=[])
