# Articles in both languages. Bodies: @key becomes a link to that page.
# add(key, topic, picture, (video en, video de), en=(file,title,teaser,lead,body), de=(...), src=[(en label, de label, url)])
S = {}
def add(k, topic, img, vid, en, de, src): S[k] = dict(topic=topic, img=img, vid=vid, en=en, de=de, src=src)

add('tdeck','radio','deck',('5qT7yMYWVho','N9ZneUXWr88'),
en=('t-deck-max.html','“And where will you find a phone in the apocalypse?”',
"A viewer caught us out with one question. The answer has real keys and an e-paper screen, and it doesn't need a phone.",
"That was a comment under a video of ours about mesh radio. And he had us, because most of those little boxes can't send a word without a phone.",'''
<p>So here's the one that can. The LilyGO T-Deck Max has a keyboard like an old BlackBerry and a screen like an e-reader, with a LoRa radio inside. You type “I'm alive”, press send, and it goes out over the air by itself. No SIM card and no phone.</p>
<p>What goes out sounds like a whistle sliding up the scale. That's LoRa. The radio listens for the slide, not for loudness, so it can still pick your message out when it's quieter than the hiss around it. If your friend is too far off, somebody else's box on a roof or a hill picks it up and passes it on, and the next one does the same. How far that gets you depends on who has put up what near you. We haven't found a proper range test of the Max yet, so we won't promise you miles.</p>
<p>The e-paper is the best part. It only uses power while the picture changes, so a finished page just sits there, readable in full sun. The price for that is speed: a new screen takes almost a second.</p>
<h2>Now the letdowns</h2>
<p>The battery is small, 1,400 mAh. There's a 4G modem in there too, and as long as it's on, the processor never properly sleeps, so in the woods you turn it off first. In the US you won't miss it much anyway: it doesn't work on T-Mobile and barely works on AT&amp;T.</p>
<p>Then there's the antenna. You can screw on a big one, but out of the box the radio uses the small one inside. Until you switch it in the settings, the big one is decoration.</p>
<p>And it speaks MeshCore, through a firmware called Meck. Meshtastic for the Max is still being worked on, so if your friends are on Meshtastic, look at the T-Deck Pro, which looks almost the same, or the <a href="@buy~deck">T-Deck Plus</a>. The two networks can't hear each other, and <a href="@core">that's a story of its own</a>.</p>
<h2>So do you buy one?</h2>
<p>LilyGO asks $109.87, and on December 30 it was sold out there in every version. A day later ameriDroid in the US still had a few, for $149.95. Over there get the 915 MHz one. The band is built into the hardware, no update changes it later, and a cheaper listing for 868 is no bargain.</p>
<p>If this is your first radio and you just want it to work, take something simpler and keep the Max for when you know you like this. <a href="@buy">These three</a> are easier to live with.</p>
<p>“It's a pager!” people write. Well, yes. Except there's no phone company behind it, and you can write back.</p>'''),
de=('t-deck-max.html','„Und wo kriegst du in der Apokalypse ein Handy her?“',
"Ein Zuschauer hat uns mit einer Frage erwischt. Die Antwort hat echte Tasten und ein Display aus E-Paper, und ein Handy braucht sie nicht.",
"Das stand unter einem unserer Videos über Mesh-Funk. Und er hatte recht, denn die meisten dieser Kästchen kriegen ohne Handy kein Wort raus.",'''
<p>Also, hier ist eins, das es kann. Der LilyGO T-Deck Max hat eine Tastatur wie ein alter BlackBerry, ein Display wie ein E-Reader und innen LoRa-Funk. Du tippst „Ich lebe noch“, drückst auf Senden, und das geht ganz allein in die Luft. Ohne SIM-Karte und ohne Handy.</p>
<p>Was da rausgeht, klingt wie ein Pfiff, der die Tonleiter hochrutscht. Das ist LoRa. Der Empfänger achtet auf das Rutschen und nicht auf die Lautstärke, deshalb fischt er deine Nachricht noch heraus, wenn sie leiser ist als das Rauschen ringsum. Ist dein Freund zu weit weg, fängt ein fremdes Kästchen auf einem Dach oder Hügel sie auf und gibt sie weiter, und das nächste macht dasselbe. Wie weit du damit kommst, hängt davon ab, was bei dir in der Gegend steht. Einen ordentlichen Reichweitentest vom Max haben wir noch nicht gefunden, also versprechen wir dir keine Kilometer.</p>
<p>Das E-Paper ist das Schönste daran. Strom braucht es nur, solange sich das Bild ändert. Eine fertige Seite steht einfach da, auch in der prallen Sonne lesbar. Dafür ist es langsam: Ein neues Bild dauert fast eine Sekunde.</p>
<h2>Und jetzt der Ärger</h2>
<p>Der Akku ist klein, 1400 mAh. Drin steckt auch ein 4G-Modem, und solange das läuft, kommt der Prozessor nie richtig zur Ruhe. Im Wald schaltest du es also als Erstes aus.</p>
<p>Dann die Antenne. Eine große kannst du anschrauben, aber ab Werk funkt das Gerät über die kleine innen. Bis du das in den Einstellungen umstellst, ist die große nur Deko.</p>
<p>Ä, Ö und Ü fehlen auf den Tasten. Aus der „Hütte“ macht das Display je nach Schrift eine „Hutte“. Mit Noto Sans werden Umlaute richtig angezeigt, beim Tippen bleibt dir das gute alte „ue“ aus SMS-Zeiten.</p>
<p>Und er spricht MeshCore, über die Firmware Meck. An Meshtastic für den Max wird noch gebaut. Sind deine Freunde dort, schau dir den T-Deck Pro an, der fast genauso aussieht, oder den <a href="@buy~deck">T-Deck Plus</a>. Die beiden Netze hören sich nämlich nicht, und <a href="@core">das ist eine eigene Geschichte</a>.</p>
<h2>Kaufen oder nicht?</h2>
<p>LilyGO verlangt 109,87 Dollar, und am 30. Dezember war er dort in jeder Ausführung ausverkauft, auch im deutschen Lager. Nimm hier die Version mit 868 MHz. Das Band steckt in der Hardware, kein Update ändert es später, und ein billigeres Angebot mit 915 ist kein Schnäppchen.</p>
<p>Ist es dein erstes Funkgerät und soll es einfach laufen, nimm etwas Leichteres und heb dir den Max auf, bis du weißt, dass dir das Spaß macht. <a href="@buy">Diese drei</a> sind unkomplizierter.</p>
<p>„Das ist doch ein Pager!“, schreiben die Leute. Ja, stimmt. Nur ohne Anbieter dahinter, und du kannst zurückschreiben.</p>'''),
src=[('LilyGO T-Deck Max, maker\'s page','LilyGO T-Deck Max, Seite des Herstellers (englisch)','https://lilygo.cc/en-us/products/t-deck-max'),('Meck firmware','Firmware Meck (englisch)','https://github.com/pelgraine/Meck'),('Meshtastic for the Max, work in progress','Meshtastic für den Max, in Arbeit (englisch)','https://github.com/meshtastic/firmware/pull/12632')])

add('mesh','radio','mesh',('JjFoj4F0vrA','WtXEC6iYxMA'),
en=('meshtastic.html','How “I\'m alive” gets out when the towers are down',
"Hurricane Helene cut off 200,000 people. Some of them kept texting on boards the size of a matchbox.",
"In 2024 Hurricane Helene tore up about 1,700 miles of fiber in North Carolina. Two hundred thousand people lost their connection. The ones with a board the size of a matchbox kept writing to each other.",'''
<p>What they had is called Meshtastic. It started in 2020 because a programmer named Kevin Hester wanted to text his friends in places with no signal. The board hooks up to your phone over Bluetooth, and from there a radio called LoRa takes over.</p>
<p>LoRa does something odd with your message. It stretches every bit into a chirp, a whistle that slides across the frequencies. A receiver can pick that pattern out even when the signal is quieter than the hiss around it. You pay for this in speed, so it's a couple of lines of text at a time and no pictures at all.</p>
<h2>The strangers in between</h2>
<p>Your board might reach a mile or three. But every other board that hears the message repeats it, up to seven times over, and so it walks across a city on the backs of people you've never met. In Wichita, Kansas, one group started from nothing and saw more than 700 nodes in 17 months.</p>
<p>The record between two boards is 220 miles, set in Argentina between two towers. Don't plan your evening around that number. Plan around a node in somebody's attic window.</p>
<p>Two things to know before you order. In the US you need the 915 MHz version. And the antenna goes on before the power does, because without one the board can burn out its own radio. The rest is in <a href="@buy">what to buy</a> and <a href="@setup">how to set it up</a>.</p>'''),
de=('meshtastic.html','Wie „Ich lebe noch“ rauskommt, wenn die Masten schweigen',
"Hurrikan Helene schnitt 200.000 Menschen ab. Ein paar davon schrieben weiter, auf Platinen so groß wie eine Streichholzschachtel.",
"2024 riss Hurrikan Helene in North Carolina fast 3000 Kilometer Glasfaser weg. Zweihunderttausend Menschen waren abgeschnitten. Wer eine Platine so groß wie eine Streichholzschachtel hatte, schrieb weiter.",'''
<p>Das Ding heißt Meshtastic. Angefangen hat es 2020, weil ein Programmierer namens Kevin Hester mit seinen Freunden schreiben wollte, wo es kein Netz gibt. Die Platine hängt per Bluetooth am Handy, und ab da übernimmt ein Funk namens LoRa.</p>
<p>LoRa macht etwas Seltsames mit deiner Nachricht. Jedes Bit wird zu einem Zirpen gedehnt, einem Pfiff, der durch die Frequenzen gleitet. Dieses Muster erkennt der Empfänger sogar dann, wenn es leiser ist als das Rauschen drumherum. Bezahlt wird mit Tempo: ein paar Zeilen Text auf einmal, Bilder gar nicht.</p>
<h2>Die Fremden dazwischen</h2>
<p>Deine Platine kommt vielleicht zwei bis fünf Kilometer weit. Aber jede andere, die deine Nachricht hört, wiederholt sie, bis zu siebenmal. So wandert sie durch die Stadt, getragen von Leuten, die du nie getroffen hast. Ein Bastler stellte bei sich einen Knoten auf und sah nach drei Tagen fast 500 andere, verteilt über Hessen und Rheinland-Pfalz.</p>
<p>Der Rekord zwischen zwei Platinen liegt bei 354 Kilometern, aufgestellt in Argentinien zwischen zwei Masten. Mit dieser Zahl solltest du nicht planen. Plan lieber mit einem Knoten am Dachfenster von irgendwem.</p>
<p>Zwei Dinge vor dem Bestellen: In Deutschland brauchst du die Version mit 868 MHz. Und die Antenne kommt dran, bevor Strom drauf ist, sonst kann sich die Platine den eigenen Funk durchbrennen. Der Rest steht bei <a href="@buy">Was kaufen</a> und <a href="@setup">Einrichten</a>.</p>'''),
src=[('Meshtastic','Meshtastic (englisch)','https://meshtastic.org/docs/introduction/'),('Helene and the communications blackout, Benton Institute','Helene und der Ausfall der Netze, Benton Institute (englisch)','https://www.benton.org/headlines/helene-created-unprecedented-communications-blackout-year-later-vulnerabilities-remain'),('Wichita, Flyover Mesh','Knoten in Hessen und Rheinland-Pfalz, 26269.de',{'en':'https://flyovermesh.org/posts/Update-September-2026/','de':'https://26269.de/meshtastic-boomt-kommt-aber-ins-stolpern/'})])

add('core','radio','core',('aqiI7IkUSpo','XOfTrYhUf3U'),
en=('meshtastic-or-meshcore.html','Same board, same table, and they can\'t hear each other',
"Two neighbors buy the same radio. One installs Meshtastic, the other MeshCore, and the air stays silent.",
"Take two identical boards. Put Meshtastic on one and MeshCore on the other, set them side by side, and you get silence. The hardware is the same. The languages aren't.",'''
<p>In Meshtastic a message travels like a rumor. Almost everybody who hears it says it again. With ten of you on a mountain that's perfect, since nobody has to plan anything. In a city with hundreds of nodes everyone is repeating everyone, and your “I'm alive” drowns in the noise.</p>
<p>At the end of 2024 a developer named Scott Powell tried it the other way round and called it MeshCore. There, the boxes in people's pockets keep quiet. Only repeaters pass things on, the nodes on roofs and hills. The first private message goes out in all directions to find your friend. A report comes back saying which roofs it crossed, and the next message takes exactly that road. If the road breaks, the network looks for a new one.</p>
<p>That's also why MeshCore allows up to 64 hops, and Meshtastic stops at seven.</p>
<h2>Which one, then?</h2>
<p>If you're going into the hills with friends, take Meshtastic. There are no repeaters out there, and in Meshtastic your buddy halfway up the trail passes your message along. In MeshCore he won't.</p>
<p>In a city, look at what's already on the roofs before you choose. Around the Pacific Northwest one MeshCore community counts about 3,700 active nodes, and there it would be odd to pick anything else. If you get it wrong, you reflash the same board in the browser in a couple of minutes. <a href="@setup">Here's how</a>.</p>'''),
de=('meshtastic-oder-meshcore.html','Gleiche Platine, gleicher Tisch, und sie hören sich nicht',
"Zwei Nachbarn kaufen dasselbe Gerät. Einer nimmt Meshtastic, der andere MeshCore, und im Äther bleibt es still.",
"Nimm zwei gleiche Platinen. Auf die eine kommt Meshtastic, auf die andere MeshCore. Leg sie nebeneinander, und es herrscht Stille. Die Hardware ist dieselbe, die Sprache nicht.",'''
<p>Bei Meshtastic reist eine Nachricht wie ein Gerücht. Fast jeder, der sie hört, sagt sie weiter. Zu zehnt auf dem Berg ist das genial, weil niemand etwas planen muss. In einer Stadt mit Hunderten Knoten wiederholt jeder jeden, und dein „Ich lebe noch“ geht im Gerede unter.</p>
<p>Ende 2024 drehte ein Entwickler namens Scott Powell das um und nannte es MeshCore. Dort halten die Kästchen in den Taschen den Mund. Weitergeben dürfen nur Repeater, also Knoten auf Dächern und Hügeln. Die erste private Nachricht fliegt in alle Richtungen und sucht deinen Freund. Zurück kommt ein Bericht, über welche Dächer sie lief, und die nächste nimmt genau diesen Weg. Bricht er weg, sucht das Netz einen neuen.</p>
<p>Deshalb erlaubt MeshCore auch bis zu 64 Sprünge, während bei Meshtastic nach sieben Schluss ist.</p>
<h2>Welches also?</h2>
<p>Mit Freunden in die Berge: Meshtastic. Repeater gibt es da oben nicht, aber der Kumpel auf halber Strecke gibt deine Nachricht weiter. Bei MeshCore tut er das nicht.</p>
<p>In der Stadt schaust du zuerst, was schon auf den Dächern steht. Auf der offiziellen Karte von MeshCore lagen Ende Dezember gut 11.000 Markierungen in Deutschland, aber jede Gegend ist anders. Und wenn du danebenliegst, spielst du auf dieselbe Platine im Browser in ein paar Minuten das andere auf. <a href="@setup">So geht das</a>.</p>'''),
src=[('MeshCore map','Karte von MeshCore','https://map.meshcore.io/'),('MeshCore FAQ','MeshCore FAQ (englisch)','https://docs.meshcore.io/faq/'),('How Meshtastic relays messages','Wie Meshtastic Nachrichten weitergibt (englisch)','https://meshtastic.org/docs/overview/mesh-algo/')])

add('ret','radio','ret',('J34otNdoDh8','ChEJNzgxatc'),
en=('reticulum.html','The network that doesn\'t care what it runs on',
"LoRa, a cable, Wi-Fi, a cheap walkie-talkie squealing like an old modem. Reticulum sews them all together.",
"Plug a cheap Baofeng into your phone, press send, and it squeals like a modem from 1996. On the other end the squeal turns back into text. That's one of the calmer things Reticulum can do.",'''
<p>Most mesh networks are married to one kind of radio. Reticulum isn't. If something can carry five bits per second, it'll do: a LoRa board, a cable, Wi-Fi, a walkie-talkie, shortwave. A message can leave a board in the woods, reach your house by radio, hop onto the Wi-Fi there and leave again through a handheld.</p>
<p>The easy way in is the same board people buy for Meshtastic. Flash it, connect it to the Sideband app on Android, and it turns into a radio modem. The phone does the text and the encryption, the board does the air. If you already own one, you don't pay twice.</p>
<h2>The squealing radio</h2>
<p>For the walkie-talkie trick you need a cable called AIOC, about $30, that sits between the radio and your phone or laptop. One enthusiast got around three kilobits per second out of it. A photo would take ages. For writing it's plenty.</p>
<p>Shortwave works too, with a big transceiver, more money and more patience. Those waves bounce off the upper atmosphere and come down thousands of miles away.</p>
<h2>Before you get excited</h2>
<p>Without a phone or a computer the board does nothing at all. It won't talk to the Meshtastic next door. In a city, count on a few miles over LoRa. And on ham frequencies in the US you need a license and a call sign, and you're not allowed to encrypt, which is exactly what Reticulum does by default. So start with LoRa, where neither problem comes up.</p>'''),
de=('reticulum.html','Das Netz, dem egal ist, worüber es läuft',
"LoRa, Kabel, WLAN, ein billiges Funkgerät, das kreischt wie ein altes Modem. Reticulum näht alles zusammen.",
"Steck ein billiges Baofeng ans Handy, drück auf Senden, und es kreischt wie ein Modem von 1996. Am anderen Ende wird aus dem Kreischen wieder Text. Und das ist noch eine der ruhigeren Sachen, die Reticulum kann.",'''
<p>Die meisten Mesh-Netze sind mit einer Sorte Funk verheiratet. Reticulum nicht. Passen fünf Bit pro Sekunde durch, reicht das schon: LoRa-Platine, Kabel, WLAN, Funkgerät, Kurzwelle. Eine Nachricht kann im Wald aus einer Platine kommen, per Funk dein Haus erreichen, dort ins WLAN springen und über ein Handfunkgerät weiterziehen.</p>
<p>Am leichtesten geht es mit derselben Platine, die alle für Meshtastic kaufen. Firmware drauf, mit der App Sideband auf Android verbinden, und sie ist ein Funkmodem. Das Handy macht Text und Verschlüsselung, die Platine die Luft. Hast du schon eine, zahlst du nicht zweimal.</p>
<h2>Das kreischende Funkgerät</h2>
<p>Dafür brauchst du ein Kabel namens AIOC, das zwischen Funkgerät und Handy oder Laptop hängt. Ein Bastler hat so rund drei Kilobit pro Sekunde rausgeholt. Auf ein Foto wartest du ewig, zum Schreiben reicht es locker.</p>
<p>Kurzwelle geht auch, mit großem Transceiver, mehr Geld und mehr Geduld. Diese Wellen prallen oben an der Atmosphäre ab und kommen Tausende Kilometer weiter wieder runter.</p>
<h2>Bevor du loslegst</h2>
<p>Ohne Handy oder Computer macht die Platine gar nichts. Mit dem Meshtastic nebenan redet sie nicht. In der Stadt schafft LoRa ein paar Kilometer. Und auf Amateurfunkfrequenzen brauchst du in Deutschland eine Zulassung mit Rufzeichen, und Verschlüsseln ist dort verboten. Genau das macht Reticulum aber von Haus aus. Fang also mit LoRa an, da hast du beide Probleme nicht.</p>'''),
src=[('Reticulum manual','Handbuch von Reticulum (englisch)','https://reticulum.network/manual/'),('AIOC cable','AIOC-Kabel (englisch)','https://na6d.com/products/aioc-ham-radio-all-in-one-cable'),('Ham rules on encryption, 47 CFR 97.113','Verschlüsselung im Amateurfunk, AFuV § 16',{'en':'https://www.law.cornell.edu/cfr/text/47/97.113','de':'https://www.gesetze-im-internet.de/afuv_2005/__16.html'})])

add('manet','radio','manet',('Kzj_-uXLfRc','hRRF2EsFZKU'),
en=('openmanet.html','Live video in the woods, and no tower for miles',
"Wi-Fi HaLow carries a camera picture 2,000 feet through the trees. Here's what it takes, and where it ends.",
"Somebody is lost in the woods and twenty people are looking. A text every few minutes won't cut it. They need a map with everyone on it, a voice, and a picture from the camera on the other side of the hill.",'''
<p>Your home Wi-Fi gives up behind the second wall. But it has a relative that lives much lower, near 900 MHz, called Wi-Fi HaLow. The waves are longer, so they reach farther and slip through leaves.</p>
<p>OpenMANET is built on that. Each box puts out ordinary Wi-Fi, and your phone joins it like it would any router. Between themselves the boxes talk HaLow and find their own way around. One dies, and the traffic goes through another. Inside there's a Raspberry Pi, a HaLow card and an antenna. Plug in a camera and it streams. The walkie-talkie is a button on a web page.</p>
<h2>How far, honestly</h2>
<p>The author put a node on a cliff and drove around measuring. At 2,000 feet he got 2.8 megabits, enough for video. At about a mile it was 0.37, which is voice, a map and the odd photo. So it's a camp, a farm or a search area. The next town is a job for <a href="@mesh">Meshtastic</a>.</p>
<h2>What it costs to try</h2>
<p>You can skip the soldering. The HaLowLink 2 is a finished router, and OpenMANET supports it (<a href="https://www.mouser.com/ProductDetail/Morse-Micro/MM-HL2-EXT-A-US?qs=6avfeC6zeS5LQxMKRgqmDQ%3D%3D">Mouser</a> had plenty for $129). You need two. The cheaper Heltec dongle only passes the network along: no camera and no walkie-talkie. You can get it one at a time (<a href="https://ameridroid.com/products/wi-fi-halow-dongle-v2-802-11ah-long-range-wireless-network-bridge">ameriDroid</a> for $81.95) or as a set of two (AMZL(halow)).</p><p>If you go for the Heltec, look at the printed model name before you flash anything. It has to say V2. The V1 looks the same, and OpenMANET can kill it.</p><p>And if both ends stay put, say a house and a barn, you don't need any of this. An ordinary <a href="@buy~bridge">Wi-Fi bridge</a> does that job faster.</p>
<p>And be glad you're in the US for this one. Here HaLow has a wide strip, 902 to 928 MHz. Europe got five megahertz and a limit on airtime, so by the chip maker's math a European channel is left with around 70 kilobits. That's a photo. Video won't fit.</p>
<p class="note">Prices checked December 29, 2026. AMZNOTE</p>'''),
de=('openmanet.html','Live-Video im Wald, und kein Mast weit und breit',
"Wi-Fi HaLow trägt ein Kamerabild 600 Meter weit durch die Bäume. In Amerika. Bei uns wird es enger.",
"Jemand hat sich im Wald verlaufen, und zwanzig Leute suchen. Alle paar Minuten ein Text reicht da nicht. Sie brauchen eine Karte, auf der alle zu sehen sind, eine Stimme und ein Bild von der Kamera hinter dem Hügel.",'''
<p>Dein WLAN zu Hause gibt hinter der zweiten Wand auf. Es hat aber einen Verwandten, der viel tiefer wohnt, unter einem Gigahertz: Wi-Fi HaLow. Die Wellen sind länger, kommen weiter und schlüpfen leichter durchs Laub.</p>
<p>Darauf baut OpenMANET auf. Jedes Kästchen macht ganz normales WLAN, und dein Handy verbindet sich wie mit jedem Router. Untereinander reden die Kästchen über HaLow und suchen sich den Weg selbst. Fällt eins aus, läuft es über ein anderes. Drin stecken ein Raspberry Pi, eine HaLow-Karte und eine Antenne. Kamera dran, und das Bild läuft. Das Funkgerät ist ein Knopf auf einer Webseite.</p>
<h2>Wie weit, ganz ehrlich</h2>
<p>Der Entwickler hat einen Knoten auf einen Felsen gestellt und ringsum gemessen. Auf 619 Metern waren es 2,8 Megabit, das reicht für Video. Auf anderthalb Kilometern noch 0,37, also Stimme, Karte und mal ein Foto. Das ist etwas für ein Lager, einen Hof oder ein Suchgebiet. Für den Nachbarort nimmst du <a href="@mesh">Meshtastic</a>.</p>
<h2>Und jetzt tut es weh</h2>
<p>Diese Zahlen kommen aus den USA. Dort hat HaLow 26 Megahertz bekommen, von 902 bis 928. Bei uns sind es fünf, dazu eine Grenze für die Sendezeit. Nach der Rechnung des Chipherstellers bleiben auf einem europäischen Kanal rund 70 Kilobit pro Sekunde. Ein Foto passt da durch, ein Live-Video nicht.</p>
<p>Bestell deshalb keine Karte aus Amerika, auch wenn sie in jeder Bauanleitung steht. Die Seeed-Karte und der Heltec-Stick, die OpenMANET empfiehlt, funken nur auf den amerikanischen Frequenzen. Wie gut das Netz mit europäischer Hardware läuft, hat noch niemand gemessen, den wir gefunden haben. Wer hier Bilder übers Gelände schicken will, fährt mit zwei normalen WLAN-Richtantennen besser. Ein <a href="@buy~bridge">fertiges Paar</a> steht bei Was kaufen.</p>'''),
src=[('OpenMANET hardware list','Hardwareliste von OpenMANET (englisch)','https://openmanet.github.io/docs/hardware'),('Range test','Reichweitentest (englisch)','https://openmanet.github.io/docs/range-testing.html'),('Heltec V2 with OpenMANET, and the V1 warning','Heltec V2 mit OpenMANET (englisch)','https://openmanet.github.io/docs/initial-setup/heltec'),('OpenMANET firmware','Firmware von OpenMANET (englisch)','https://github.com/OpenMANET/firmware'),('HaLow in Europe, answer from Morse Micro','HaLow in Europa, Antwort von Morse Micro (englisch)','https://community.morsemicro.com/t/mm8108-gb-eu-863-868-mhz-origin-of-the-2-8-duty-cycle-and-is-lbt-psa-operation-available/1918')])

add('battery','radio','long',('CMKdgfE9Ooo','KuXRSAq3qHU'),
en=('battery-21-hours-12-days.html','Same battery: 21 hours or 12 days',
"One hobbyist gave two radio boards identical batteries. One was dead by the next evening.",
"A hobbyist handed identical batteries to two radio boards and waited. The Heltec V3, in power saving mode, lasted 21 hours. The RAK made it past 12 days.",'''
<p>They do the same job and run the same Meshtastic. The difference is the brain. The Heltec has an ESP32, a cheap chip that can do Wi-Fi and eats like it. The RAK has an nRF52. It has never heard of Wi-Fi and hardly touches the battery, which is why the solar nodes on people's roofs are built around it.</p>
<p>So the first question when you choose a board isn't range. They all use much the same radio. Ask yourself where it's going to live.</p>
<p>On your desk, next to a socket, the hungry Heltec is great: a screen, a low price, every firmware there is. In a jacket you want the thrifty chip, and the T1000-E has it, in a case the size of a credit card. On a roof you want the thrifty chip and a solar panel. The SenseCAP Solar Node P1-Pro comes as one finished box (AMZ(solar)<a href="https://www.robotshop.com/products/sensecap-solar-node-p1-pro-for-meshtastic-w-gps-battery">RobotShop</a> for $94.78).</p>
<p>And if you want a keyboard and no phone, that's a T-Deck Plus, with an ESP32 and an appetite to match. In one test a T-Deck made it through 18 hours. Take a power bank.</p>
<p>Prices and shops for all of them are <a href="@buy">here</a>. And get two of whatever you pick, because one radio has nobody to talk to.</p>'''),
de=('akku-21-stunden-12-tage.html','Gleicher Akku: 21 Stunden oder 12 Tage',
"Ein Bastler gab zwei Funkplatinen denselben Akku. Eine war am nächsten Abend tot.",
"Ein Bastler gab zwei Funkplatinen gleiche Akkus und wartete. Der Heltec V3 hielt im Sparmodus 21 Stunden durch. Die RAK schaffte mehr als 12 Tage.",'''
<p>Beide machen dieselbe Arbeit, auf beiden läuft Meshtastic. Der Unterschied ist das Gehirn. Im Heltec sitzt ein ESP32, ein billiger Chip, der WLAN kann und auch so frisst. In der RAK sitzt ein nRF52. Der hat von WLAN noch nie gehört und rührt den Akku kaum an. Deshalb steckt er in den Solarknoten auf den Dächern.</p>
<p>Die erste Frage beim Kauf ist also gar nicht die Reichweite. Der Funk ist bei allen fast gleich. Frag dich lieber, wo das Ding wohnen soll.</p>
<p>Auf dem Schreibtisch neben der Steckdose ist der hungrige Heltec super: Display, kleiner Preis, jede Firmware läuft. In der Jacke willst du den sparsamen Chip, und den hat der T1000-E, in einem Gehäuse so groß wie eine Scheckkarte. Aufs Dach gehört der sparsame Chip mit Solarpanel. Den SenseCAP Solar Node P1-Pro gibt es als fertigen Kasten (AMZ(solar)<a href="https://www.berrybase.de/es/seeed-solar-node-p1-pro-lora-outdoor-repeater-gps-akku-868-930mhz-xiao-nrf52840-5w-solar">BerryBase</a>, dort Mitte Dezember 129,90 Euro).</p>
<p>Und wenn du eine Tastatur willst und kein Handy, ist das ein T-Deck Plus, mit ESP32 und entsprechendem Appetit. In einem Test schaffte ein T-Deck 18 Stunden. Nimm eine Powerbank mit.</p>
<p>Preise und Shops für alle stehen <a href="@buy">hier</a>. Und nimm von allem zwei, denn ein einzelnes Funkgerät hat niemanden zum Reden.</p>'''),
src=[('Heltec V4 specifications','Heltec V4, technische Daten (englisch)','https://heltec.org/project/wifi-lora-32-v4'),('SenseCAP Solar Node review, NodakMesh','Test des SenseCAP Solar Node, NodakMesh (englisch)','https://nodakmesh.org/blog/seeed-sensecap-solar-node-p1-pro-review')])

add('hdd','ready','hdd',('bihwZFwmeWM','V4FpdWK5jvo'),
en=('hard-drive.html','What to download while there\'s still an internet',
"All of English Wikipedia is 119 GB. Next to it on the drive: how to fix a phone, a truck and a person.",
"Picture the internet gone tomorrow, for good. What's on your laptop right now? Some memes and three open tabs. Now picture the same evening with all of English Wikipedia in the drawer, pictures included.",'''
<p>It's 119 gigabytes and it opens without a connection in a free app called Kiwix. A Frenchman helped start it in 2006, partly so that his mother in the countryside could read his articles. Later, copies like this were smuggled into North Korea.</p>
<p>Put iFixit next to it, so you can repair the phone, the coffee maker and the drive's own cable. And then the strangest shelf: the US Army has its field manuals out in the open. How to find water, how to read west and east from the shadow of a stick, how to patch a radiator, how to make an antenna from a piece of wire.</p>
<h2>A file won't bandage anybody</h2>
<p>One Ranger regiment taught first aid to every soldier, not only the medics. Out of 419 casualties, not one died of something that could have been stopped before the hospital. They hadn't read about it that morning. They'd practiced. So the drive is the third thing on the shelf, after the fire extinguisher and the first aid kit you've actually opened.</p>
<h2>Three ways to ruin it</h2>
<p>Format the drive as FAT32 and Wikipedia won't fit, because that format stops at 4 GB per file. Use exFAT. Forget the Kiwix app itself, and you'll own 119 gigabytes you can't open, so put the installer on the drive too. And leave it lying there for ten years, and it may not start. At the archive company Iron Mountain, about a fifth of the drives sent in by media companies were dead. Plug yours in once a year and see.</p>
<p>If the drive is going to ride in a backpack or live in the truck, get one in armor. By its maker's own tests the ADATA HD710 Pro sits through an hour under six feet of water and takes a fall from about five feet, as long as the little cover over the port is shut. Inside it's still a spinning disk, not an SSD, so don't knock it around while it's running. AMZ(rug)<a href="https://www.newegg.com/adata-model-ahd710p-2tu31-cbk-2tb/p/N82E16822211160">Newegg</a> for $177.51.</p>
<p>For the drawer at home a plain 2 TB drive will do, and it's cheaper: AMZ(hdd)<a href="https://www.bhphotovideo.com/c/product/1322074-REG/wd_wdbu6y0020bbk_wesn_2tb_elements_portable_hard.html">B&amp;H</a> for $143.99. AMZNOTE</p>'''),
de=('festplatte.html','Was du runterlädst, solange es das Internet noch gibt',
"Die ganze deutsche Wikipedia hat 47 GB. Daneben auf der Platte: wie man ein Handy repariert, einen Laster und einen Menschen.",
"Stell dir vor, das Internet ist morgen weg, für immer. Was liegt jetzt auf deinem Laptop? Ein paar Memes und drei offene Tabs. Und jetzt derselbe Abend, nur mit der ganzen deutschen Wikipedia in der Schublade, samt Bildern.",'''
<p>Das sind 47 Gigabyte, und sie öffnen sich ohne Netz in einem kostenlosen Programm namens Kiwix. Ein Franzose hat es 2006 mit angefangen, auch damit seine Mutter auf dem Land seine Artikel lesen konnte. Später wurden solche Kopien nach Nordkorea geschmuggelt.</p>
<p>Daneben kommt iFixit, damit du das Handy, die Kaffeemaschine und das Kabel der Festplatte reparieren kannst. Und dann das seltsamste Regal: Die US-Armee hat ihre Handbücher offen ins Netz gestellt. Wie du Wasser findest, wie dir der Schatten eines Stocks Westen und Osten zeigt, wie man einen Kühler flickt und aus Draht eine Antenne macht. Leider auf Englisch.</p>
<h2>Eine Datei verbindet niemanden</h2>
<p>Ein Ranger-Regiment brachte Erste Hilfe jedem Soldaten bei, nicht nur den Sanitätern. Von 419 Verwundeten starb keiner an etwas, das man vor dem Krankenhaus hätte verhindern können. Die hatten das nicht am Morgen nachgelesen. Die hatten geübt. Die Festplatte ist also das dritte Ding im Regal, nach dem Feuerlöscher und dem Verbandskasten, den du auch wirklich mal aufgemacht hast.</p>
<h2>Drei Arten, es zu vermasseln</h2>
<p>Formatierst du die Platte mit FAT32, passt die Wikipedia nicht drauf, denn da ist bei 4 GB pro Datei Schluss. Nimm exFAT. Vergisst du Kiwix selbst, besitzt du 47 Gigabyte, die du nicht öffnen kannst, also leg das Installationsprogramm dazu. Und lässt du sie zehn Jahre liegen, springt sie vielleicht nicht mehr an. Beim Archivdienst Iron Mountain war rund ein Fünftel der Platten aus der Medienbranche tot. Steck deine einmal im Jahr an und schau nach.</p>
<p>Fährt die Platte im Rucksack mit oder wohnt sie im Auto, nimm eine im Panzer. Nach den Tests des Herstellers übersteht die ADATA HD710 Pro eine Stunde in zwei Metern Wassertiefe und einen Sturz aus anderthalb Metern, solange die kleine Klappe über dem Anschluss zu ist. Drinnen dreht sich trotzdem eine normale Festplatte, keine SSD. Wirf sie also nicht herum, während sie läuft. AMZ(rug)<a href="https://geizhals.de/adata-hd710-pro-schwarz-2tb-ahd710p-2tu31-cbk-a1702480.html">Geizhals</a> ab 147,15 Euro.</p>
<p>Für die Schublade zu Hause reicht eine einfache Platte mit 2 TB, und die ist günstiger: AMZ(hdd)<a href="https://www.ebay.de/p/22033848358">eBay</a> für rund 129 Euro. AMZNOTE</p>'''),
src=[('Kiwix library: Wikipedia, iFixit and more','Bibliothek von Kiwix: Wikipedia, iFixit und mehr','https://library.kiwix.org'),('Kiwix app','Programm Kiwix','https://get.kiwix.org'),('US Army Survival Manual, Internet Archive','Survival-Handbuch der US-Armee, Internet Archive (englisch)','https://archive.org/details/FM2176USARMYSURVIVALMANUAL'),('File size limit, Kiwix','Grenze der Dateigröße, Kiwix (englisch)','https://get.kiwix.org/en/troubleshooting/')])

add('gps','ready','gps',('s7xEZhoOqAs','2YtGuPU4Hp4'),
en=('gps-spoofing.html','The $80 million yacht that turned and never noticed',
"Everyone on board felt it turn. The screen showed a straight line, and not one alarm went off.",
"In June 2013 an $80 million yacht was sailing from Monaco to Greece. A team from the University of Texas was on board with a briefcase-sized box. They switched it on, and the yacht turned. Everyone felt it. The screen went on showing a straight line, and not one alarm sounded.",'''
<p>It was an experiment, and the team had been invited aboard. What it showed is simple and nasty. A GPS satellite sits 12,500 miles up, and by the time its signal gets down here it's quieter than the noise inside the receiver. Put a small transmitter nearby that speaks in the satellite's voice, only louder, and the receiver believes it.</p>
<p>That's spoofing. Jamming you notice at once, because the signal is gone. A spoofed phone is perfectly happy. It just thinks it's at the airport.</p>
<h2>How to catch it lying</h2>
<p>The dot jumps to another city. Your speed goes wild while you're standing still. The clock is off. When that happens, turn location off, open a map you've downloaded beforehand and find yourself the old way, by street names and house numbers. Organic Maps does this for free and needs no signal.</p>
<h2>Is there anything to replace it?</h2>
<p>Not one single thing. Your phone can work out a rough position from cell towers, give or take 150 to 1,600 feet. It can count your steps: in one test it was 11 feet off after more than 500. The SR-71 spy plane looked at stars through a telescope, in daylight. Europe's Galileo has been signing its open signal since the summer of 2025, so a forgery shows, if your receiver knows how to check.</p>
<p>Each of them can be fooled or gets tired. All of them at once are very hard to fool. If you have Android, go outside with the GPSTest app and count how many satellites your phone hears. It's a strange feeling, knowing how quiet they are.</p>'''),
de=('gps-spoofing.html','Die 80-Millionen-Jacht, die abbog und nichts merkte',
"Alle an Bord spürten die Kurve. Auf dem Bildschirm stand eine gerade Linie, und kein Alarm ging los.",
"Im Juni 2013 fuhr eine Jacht für 80 Millionen Dollar von Monaco nach Griechenland. An Bord war ein Team der Universität Texas mit einem Kasten, so groß wie ein Aktenkoffer. Sie schalteten ihn ein, und die Jacht bog ab. Alle spürten es. Der Bildschirm zeigte weiter eine gerade Linie, und kein einziger Alarm ging los.",'''
<p>Es war ein Versuch, man hatte das Team an Bord eingeladen. Was er zeigte, ist einfach und unangenehm. Ein GPS-Satellit hängt in 20.200 Kilometern Höhe, und bis sein Signal hier unten ist, ist es leiser als das Rauschen im Empfänger selbst. Stell einen kleinen Sender daneben, der mit der Stimme des Satelliten spricht, nur lauter, und der Empfänger glaubt ihm.</p>
<p>Das nennt sich Spoofing. Einen Störsender bemerkst du sofort, weil das Signal weg ist. Ein belogenes Handy ist völlig zufrieden. Es glaubt nur, es sei am Flughafen.</p>
<h2>So ertappst du es</h2>
<p>Der Punkt springt in eine andere Stadt. Das Tempo spielt verrückt, obwohl du stehst. Die Uhr geht falsch. Dann schaltest du den Standort aus, öffnest eine vorher geladene Karte und suchst dich wie früher, über Straßennamen und Hausnummern. Organic Maps macht das kostenlos und ohne Netz.</p>
<h2>Kann das irgendwas ersetzen?</h2>
<p>Allein nichts. Dein Handy kann seinen Ort grob über Funkmasten schätzen, auf 50 bis 500 Meter genau. Es kann deine Schritte zählen: In einem Versuch lag es nach gut 160 Metern nur dreieinhalb daneben. Das Spionageflugzeug SR-71 schaute mit einem Teleskop nach Sternen, am helllichten Tag. Und unser europäisches Galileo unterschreibt sein offenes Signal seit Sommer 2025, sodass eine Fälschung auffällt, wenn dein Empfänger das prüfen kann.</p>
<p>Jeden einzelnen davon kann man täuschen, oder er wird müde. Alle zusammen kaum. Hast du Android, geh mal mit der App GPSTest raus und zähl, wie viele Satelliten dein Handy hört. Es ist ein seltsames Gefühl, wenn man weiß, wie leise sie sind.</p>'''),
src=[('Spoofing a superyacht at sea, University of Texas','Der Versuch mit der Jacht, University of Texas (englisch)','https://news.utexas.edu/2013/07/30/spoofing-a-superyacht-at-sea/'),('Signed Galileo signal, European Commission','Signiertes Signal von Galileo, EU-Kommission (englisch)','https://defence-industry-space.ec.europa.eu/observer-how-galileo-osnma-helps-counter-gnss-spoofing-2025-09-08_en'),('Organic Maps','Organic Maps','https://organicmaps.app/'),('GPSTest for Android','GPSTest für Android (englisch)','https://github.com/barbeau/gpstest')])

add('rugged','ready','rugged',('gIqN4Wh6pGg','zY0S2Aq8n3k'),
en=('rugged-phone.html','“Waiting for the model with shoulder straps”',
"Everybody laughs at the brick phone. Five men sitting on an upturned boat had one phone between them that still worked.",
"We went reading the comments under a review of a rugged phone. People want the next one with shoulder straps, a built-in scooter and a bottle opener. Somebody plans to build a cabin out of them.",'''
<p>Between the jokes sit the people who live with these things. One man has carried 640 grams, almost a pound and a half, for three years, and says other phones feel like toys now.</p>
<p>And then there are the five fishermen in the Baltic Sea in November 2023. The boat flipped half a mile from shore. They were sitting on the hull in freezing water with one working phone between them. They called for help, and in less than an hour everyone was off. Maybe it was an ordinary phone and they were lucky. I wouldn't put my money on luck.</p>
<h2>What the money is for</h2>
<p>There's a metal frame inside, and a rim that stands a millimeter or two above the glass, so the rim takes the hit. The proud “26 drops” on the box needs a second look, since the military standard lets the maker spread those drops over five phones.</p>
<p>With water, bigger isn't better. IP69 means a hot water jet. For falling into a lake you want IP68, and even that is tested in fresh water, so rinse the phone after the sea.</p>
<p>If you go where there's no signal, look at what still works then: a real walkie-talkie with an antenna socket, LoRa, or satellite texting. In February 2026 an avalanche hit a ski group near Lake Tahoe, and a guide texted with rescuers for four hours by satellite, from a phone. Six survivors were found.</p>
<p>“Fifty grand for a picnic is nonsense,” a viewer wrote, in rubles. For a picnic, sure. Would you carry a brick like that?</p>'''),
de=('outdoor-handy.html','„Ich warte auf das Modell mit Schultergurten“',
"Über das Ziegelstein-Handy lachen alle. Fünf Männer auf einem gekenterten Boot hatten zusammen ein Telefon, das noch ging.",
"Wir haben die Kommentare unter dem Test eines Outdoor-Handys gelesen. Das nächste soll bitte Schultergurte haben, einen eingebauten Roller und einen Flaschenöffner. Einer will sich aus den Dingern ein Wochenendhaus mauern.",'''
<p>Zwischen den Witzen sitzen die Leute, die damit leben. Einer schleppt seit drei Jahren 640 Gramm mit sich herum und sagt, andere Handys fühlen sich für ihn an wie Spielzeug.</p>
<p>Und dann sind da die fünf Angler auf der Ostsee, November 2023. Das Boot kentert einen Kilometer vor der Küste. Sie sitzen auf dem Rumpf im eiskalten Wasser, und zusammen haben sie ein Handy, das noch geht. Damit rufen sie Hilfe, und in weniger als einer Stunde sind alle geborgen. Vielleicht war es ein ganz normales Telefon, und sie hatten Glück. Auf Glück würde ich nicht setzen.</p>
<h2>Wofür du zahlst</h2>
<p>Innen sitzt ein Metallrahmen, und außen steht ein Rand ein, zwei Millimeter über dem Glas, damit es ihn trifft und nicht das Display. Beim stolzen Aufdruck „26 Stürze“ lohnt ein zweiter Blick: Nach dem Militärstandard darf der Hersteller die auf fünf Handys verteilen.</p>
<p>Beim Wasser ist die größere Zahl nicht die bessere. IP69 heißt Strahlwasser. Für den Sturz in den See brauchst du IP68, und selbst das wird in Süßwasser geprüft. Nach dem Meer also abspülen.</p>
<p>Gehst du dahin, wo kein Netz ist, schau, was dann noch läuft: ein echtes Funkgerät mit Antennenbuchse, LoRa oder Nachrichten per Satellit. Im Februar 2026 traf am Lake Tahoe eine Lawine eine Skigruppe. Vier Stunden lang schrieb ein Guide per Satellit mit den Rettern, vom Smartphone aus. Sechs Überlebende wurden gefunden.</p>
<p>„Für ein Picknick kompletter Blödsinn“, schreibt einer. Fürs Picknick, klar. Würdest du so einen Ziegel tragen?</p>'''),
src=[('Avalanche near Lake Tahoe, Yahoo News','Lawine am Lake Tahoe, Yahoo News (englisch)','https://ca.news.yahoo.com/avalanche-survivors-used-obscure-iphone-190024792.html'),('Rescue in the Baltic Sea, Vesti (Russian)','Rettung auf der Ostsee, Vesti (russisch)','https://www.vesti.ru/article/3678170')])

add('fido','ready','fido',('L0Cly3jHvGw','kPDnrtfh_Yc'),
en=('fidonet.html','The network that ran without the internet',
"Night after night, home computers called each other and swapped bundles of mail. You can build that again on an old laptop.",
"In 1984 a man in San Francisco named Tom Jennings wanted to write to a friend in Baltimore without going broke. The first minute of a call cost the most. So the day's letters went into one bundle, and at night his computer dialed the other one and handed it over.",'''
<p>That grew into FidoNet. By the end of 1995 it had almost 40,000 nodes around the world. There was even a mail hour at night, when a node with a single phone line shut out its human visitors and took nothing but mail.</p>
<p>The lovely thing about Fido is that it never cared how the bundle travels. It only has to get to the next computer every now and then. A cable will do. So will Wi-Fi, a walkie-talkie, or a drive in a backpack.</p>
<h2>So let's do it again</h2>
<p>An old laptop with Linux and 2 GB of memory is enough. Install BinktermPHP and your neighbors open mail and a forum in the browser. Next door goes by network cable, up to 300 feet. Across town two directional Wi-Fi antennas on two roofs manage about six miles, if nothing stands between them. For shorter hops there are <a href="@buy~bridge">finished pairs</a>. Add Syncthing and a shared folder shows up at everyone's place. Add a game server and you've got a LAN party the size of a village.</p>
<p>When the fast roads are gone, there are slow ones. I ran 50 letters through a simulated line at 1,200 bits per second, and they were across in 80 seconds. A 50 GB game down the same line would take ten years, so for that you use the bicycle. A terabyte in a backpack still beats everything.</p>
<h2>The fine print</h2>
<p>It will take more than one evening. You have to download everything while there's an internet to download from. And whoever runs the node can read the mail that passes through, so pick your sysop well.</p>'''),
de=('fidonet.html','Das Netz, das ohne Internet lief',
"Nacht für Nacht riefen sich Heimcomputer an und tauschten Postpakete. Auf einem alten Laptop geht das wieder.",
"1984 wollte ein Mann in San Francisco namens Tom Jennings einem Freund in Baltimore schreiben, ohne daran pleitezugehen. Die erste Minute eines Anrufs war die teuerste. Also kamen die Briefe des Tages in ein Paket, und nachts wählte sein Computer den anderen an und übergab es.",'''
<p>Daraus wurde das FidoNet. Ende 1995 hatte es weltweit fast 40.000 Knoten. Es gab sogar eine Poststunde in der Nacht: Dann warf ein Knoten mit nur einer Telefonleitung die Menschen raus und nahm nichts als Post an.</p>
<p>Das Schöne an Fido: Ihm war immer egal, wie das Paket reist. Es muss nur ab und zu beim nächsten Computer ankommen. Kabel geht. WLAN, Funkgerät oder eine Festplatte im Rucksack auch.</p>
<h2>Also bauen wir es noch mal</h2>
<p>Ein alter Laptop mit Linux und 2 GB Speicher reicht. Du installierst BinktermPHP, und die Nachbarn öffnen Post und Forum im Browser. Ins Haus nebenan geht es per Netzwerkkabel, bis 100 Meter. Ans andere Ende vom Dorf kommen zwei WLAN-Richtantennen auf zwei Dächern, rund zehn Kilometer, wenn nichts dazwischen steht. Für kürzere Strecken gibt es <a href="@buy~bridge">fertige Paare</a>. Mit Syncthing taucht ein gemeinsamer Ordner bei allen auf. Mit einem Spieleserver hast du eine LAN-Party, so groß wie das Dorf.</p>
<p>Sind die schnellen Straßen weg, bleiben die langsamen. Ich habe 50 Briefe durch eine simulierte Leitung mit 1200 Bit pro Sekunde geschickt, nach 80 Sekunden waren sie drüben. Ein Spiel mit 50 GB bräuchte auf derselben Leitung zehn Jahre. Dafür nimmst du das Fahrrad. Ein Terabyte im Rucksack schlägt immer noch alles.</p>
<h2>Das Kleingedruckte</h2>
<p>An einem Abend ist das nicht erledigt. Du musst alles laden, solange es ein Internet zum Laden gibt. Und wer den Knoten betreibt, kann die Post lesen, die durchläuft. Such dir deinen Sysop also gut aus.</p>'''),
src=[('FidoNet, Wikipedia','FidoNet, Wikipedia (englisch)','https://en.wikipedia.org/wiki/FidoNet'),('BinktermPHP','BinktermPHP (englisch)','https://github.com/awehttam/binkterm-php'),('How to install it','Installation (englisch)','https://github.com/awehttam/binkterm-php/blob/main/docs/INSTALL.md'),('FidoNet policy: the sysop may read mail','Regeln des FidoNet: Der Sysop darf mitlesen (englisch)','https://realitycheckbbs.org/policy4.txt')])

add('cell','odd','cell',('WSU49XeQkLg','IeRmdNY78iU'),
en=('wifi-vs-tower.html','Wi-Fi dies behind a wall. The tower hears you from 20 miles',
"Your phone answers that tower with about as much power as your router. So who's doing the work?",
"Your Wi-Fi gives up two rooms away. The same phone, in the same hand, holds on to a tower 20 miles off, and answers it with 200 milliwatts. Your router has around a hundred.",'''
<p>So power isn't the secret, at least not on the way back. Part of it is the frequency. Wi-Fi sits at 2.4 gigahertz, almost exactly where your microwave oven works, and water swallows that very well. You're about 60 percent water. That's why earbuds lose a phone in your back pocket: you're standing in the way.</p>
<p>Carriers pay billions for something lower, from 600 to 900 megahertz. Those waves bend around hills and walk through houses. Nobody else is allowed on them, either, while your Wi-Fi shares its corner with every neighbor in the building.</p>
<h2>The big ear</h2>
<p>The rest is listening. The panel on the mast is a long row of antennas that gathers your whisper like a lens and makes it about fifty times stronger. It hangs 130 feet up, over the roofs. And at the edge of coverage your phone starts talking slowly and repeats itself, like you do with your grandmother on a bad line.</p>
<p>There's one limit no antenna can fix. In old GSM a phone had to answer inside a tiny slot of time. Beyond 22 miles the answer came too late, even at the speed of light, and there was no call, no matter how strong the signal was.</p>
<h2>Try it in your kitchen</h2>
<p>On Android open Settings, About phone, SIM status. You'll see a number like −90 dBm. Minus 50 means you're under the tower, minus 120 is the very edge. Every 10 is ten times less power. Now walk from the window to the bathroom and watch what your walls eat.</p>'''),
de=('wlan-und-funkmast.html','WLAN stirbt hinter der Wand. Der Mast hört dich auf 30 Kilometer',
"Dein Handy antwortet dem Mast mit kaum mehr Leistung als dein Router. Wer macht da also die Arbeit?",
"Dein WLAN gibt zwei Zimmer weiter auf. Dasselbe Handy in derselben Hand hält sich an einem Mast fest, der 30 Kilometer weg ist, und antwortet ihm mit 200 Milliwatt. Dein Router darf 100.",'''
<p>An der Leistung liegt es also nicht, zumindest nicht auf dem Rückweg. Ein Teil ist die Frequenz. WLAN sitzt bei 2,4 Gigahertz, fast genau da, wo auch deine Mikrowelle arbeitet, und Wasser schluckt das ausgezeichnet. Du bestehst zu rund 60 Prozent aus Wasser. Deshalb verlieren Kopfhörer das Handy in der Gesäßtasche: Du stehst im Weg.</p>
<p>Mobilfunker zahlen Milliarden für etwas Tieferes, von 700 bis 900 Megahertz. Diese Wellen biegen sich um Hügel und gehen durch Häuser. Und außer ihnen darf da niemand hin, während sich dein WLAN seine Ecke mit dem ganzen Haus teilt.</p>
<h2>Das große Ohr</h2>
<p>Der Rest ist Zuhören. Die Platte am Mast ist eine lange Reihe von Antennen, die dein Flüstern wie eine Linse sammelt und rund fünfzigmal stärker macht. Sie hängt vierzig Meter hoch, über den Dächern. Und am Rand des Netzes redet dein Handy langsam und wiederholt sich, so wie du mit deiner Oma bei schlechter Verbindung.</p>
<p>Eine Grenze repariert keine Antenne. Im alten GSM musste das Handy in einem winzigen Zeitfenster antworten. Ab 35 Kilometern kam die Antwort zu spät, trotz Lichtgeschwindigkeit, und es gab kein Gespräch, egal wie stark das Signal war.</p>
<h2>Probier es in deiner Küche</h2>
<p>Auf Android: Einstellungen, Über das Telefon, SIM-Status. Da steht eine Zahl wie −90 dBm. Minus 50 heißt, du stehst unterm Mast, minus 120 ist der äußerste Rand. Alle 10 Schritte ist es zehnmal weniger Leistung. Und jetzt geh vom Fenster ins Bad und schau, was deine Wände fressen.</p>'''),
src=[('Cell tower map, CellMapper','Karte der Funkmasten, CellMapper','https://www.cellmapper.net/'),('GSM and the 35 km limit, Wikipedia','GSM und die Grenze von 35 km, Wikipedia (englisch)','https://en.wikipedia.org/wiki/Timing_advance')])

add('orbit','odd','orbit',('',''),
en=('orbit.html','The space station had to dodge a rocket from 2005',
"Three and a half minutes of thrust to get out of the way of old junk. And there's more of it every year.",
"On April 30, 2025, a cargo ship docked to the space station fired its engines for three and a half minutes and pushed the whole thing higher. A piece of a Chinese rocket from 2005 was on its way. Without the push it would have passed about 2,000 feet from the crew.",'''
<p>Some of this junk was made on purpose. In 2007 China shot down its own weather satellite, and more than 3,000 pieces stayed up there. In 2021 Russia blew up one of its old satellites, another 1,500, and the crew of the station climbed into their docked ships in case they had to leave. Things meet at around six miles per second up there. At that speed a loose bolt is a cannonball.</p>
<p>Dodging doesn't always work. In November 2025 a Chinese crew found a crack in the window of their ship just before going home. They came back in a different one.</p>
<h2>Junk that makes junk</h2>
<p>A piece hits a satellite, the satellite turns into hundreds of pieces, and each one goes looking for the next. It's called Kessler syndrome. The European Space Agency writes that the debris would keep growing even if nobody ever launched anything again.</p>
<p>What keeps it quiet for now is steering. Starlink satellites alone move out of the way more than 350,000 times a year. Researchers asked what would happen if all satellites lost control at the same moment. Their first answer was a serious collision in less than three days.</p>
<p>The sky isn't closed. But it's held open by somebody turning the wheel, around the clock.</p>'''),
de=('orbit.html','Die Raumstation musste einer Rakete von 2005 ausweichen',
"Dreieinhalb Minuten Schub, um altem Schrott aus dem Weg zu gehen. Und davon wird es jedes Jahr mehr.",
"Am 30. April 2025 zündete ein angedockter Frachter dreieinhalb Minuten lang seine Triebwerke und schob die ganze Raumstation höher. Ein Stück einer chinesischen Rakete von 2005 war unterwegs. Ohne den Schub wäre es rund 650 Meter an der Crew vorbeigeflogen.",'''
<p>Einen Teil von diesem Schrott hat man mit Absicht gemacht. 2007 schoss China seinen eigenen Wettersatelliten ab, mehr als 3000 Trümmer blieben oben. 2021 sprengte Russland einen alten Satelliten, noch mal 1500, und die Crew der Station stieg in ihre angedockten Schiffe, falls sie schnell wegmuss. Da oben trifft man sich mit rund zehn Kilometern pro Sekunde. Bei dem Tempo ist eine lose Schraube eine Kanonenkugel.</p>
<p>Ausweichen klappt nicht immer. Im November 2025 fand eine chinesische Crew kurz vor dem Heimflug einen Riss im Fenster ihres Schiffs. Zurück kamen sie mit einem anderen.</p>
<h2>Schrott, der Schrott macht</h2>
<p>Ein Trümmer trifft einen Satelliten, der zerfällt in Hunderte Stücke, und jedes davon sucht sich das nächste Ziel. Das heißt Kessler-Syndrom. Die europäische Raumfahrtagentur ESA schreibt, dass der Schrott weiter zunähme, selbst wenn nie wieder jemand etwas startet.</p>
<p>Dass es noch ruhig ist, liegt am Lenken. Allein die Starlink-Satelliten weichen mehr als 350.000 Mal im Jahr aus. Forscher haben gefragt, was passiert, wenn alle Satelliten im selben Moment die Steuerung verlieren. Ihre erste Antwort: der erste schwere Zusammenstoß nach weniger als drei Tagen.</p>
<p>Der Himmel ist nicht zu. Aber offen ist er nur, weil rund um die Uhr jemand am Lenkrad dreht.</p>'''),
src=[('ESA Space Environment Report 2026','ESA Space Environment Report 2026 (englisch)','https://www.esa.int/Space_Safety/Space_Debris/ESA_Space_Environment_Report_2026'),('An Orbital House of Cards, the collision study','An Orbital House of Cards, die Studie (englisch)','https://arxiv.org/abs/2512.09643')])

add('week','odd','week',('',''),
en=('seven-days.html','Why Mars comes after the Moon',
"Sunday, Monday, Tuesday: the days follow a star with seven points, and you can trace it with your finger.",
"Say it slowly: Saturday, Sunday, Monday. Saturn, Sun, Moon. Without a telescope you can see seven things wander across the stars, and each of them got a day.",'''
<p>The Romans had Mars for Tuesday, Mercury for Wednesday, Jupiter for Thursday and Venus for Friday. English swapped four of them for the Germanic gods Tiw, Woden, Thor and Frigg. French still has Mars in <em>mardi</em>.</p>
<p>But why does Mars come after the Moon? That isn't how they stand in the sky. In antiquity they were lined up by speed: Saturn, Jupiter, Mars, Sun, Venus, Mercury, Moon.</p>
<h2>The trick is in the leftovers</h2>
<p>In that order the seven took turns ruling the hours, and a day was named after whoever had its first hour. A day has 24 hours. Seven goes into that three times, with three left over. So each morning the crown skips two of them: from the Sun over Venus and Mercury to the Moon, from the Moon over Saturn and Jupiter to Mars. Draw the jumps in a circle and you get the star in the picture. The Roman historian Cassius Dio wrote this explanation down around 1,800 years ago.</p>
<h2>People have tried to get rid of it</h2>
<p>France switched to ten-day weeks in 1793. The Soviet Union went to five days in 1929, with days off handed out by color, so a husband and wife could end up never having the same one. Neither stuck. The seven days were back in 1806 in France and in 1940 in the USSR.</p>'''),
de=('sieben-tage.html','Warum nach dem Mond der Mars kommt',
"Sonntag, Montag, Dienstag: Die Tage folgen einem Stern mit sieben Zacken. Du kannst ihn mit dem Finger nachfahren.",
"Sonntag, Montag. Sonne, Mond. Ohne Fernrohr sieht man sieben Dinge, die über die Sterne wandern, und jedes hat einen Tag bekommen.",'''
<p>Bei den Römern gehörte der Dienstag dem Mars, der Mittwoch dem Merkur, der Donnerstag dem Jupiter, der Freitag der Venus und der Samstag dem Saturn. Die Germanen setzten ihre eigenen Götter ein, deshalb steckt im Donnerstag Donar und im Freitag Frija. Der Mittwoch verlor seinen Gott ganz und ist seither bloß die Mitte der Woche. Im Französischen sitzt der Mars immer noch in <em>mardi</em>.</p>
<p>Aber warum kommt der Mars nach dem Mond? Am Himmel stehen sie nicht so. In der Antike reihte man sie nach Tempo auf: Saturn, Jupiter, Mars, Sonne, Venus, Merkur, Mond.</p>
<h2>Der Trick steckt im Rest</h2>
<p>In dieser Reihenfolge regierten die sieben abwechselnd die Stunden, und ein Tag hieß nach dem, der die erste hatte. Der Tag hat 24 Stunden. Die Sieben passt dreimal hinein, drei bleiben übrig. Also springt die Krone jeden Morgen über zwei hinweg: von der Sonne über Venus und Merkur zum Mond, vom Mond über Saturn und Jupiter zum Mars. Zeichnest du die Sprünge in einen Kreis, kommt der Stern aus dem Bild heraus. Aufgeschrieben hat diese Erklärung der römische Historiker Cassius Dio, vor rund 1800 Jahren.</p>
<h2>Abschaffen wollte man sie auch</h2>
<p>Frankreich stellte 1793 auf Wochen mit zehn Tagen um. Die Sowjetunion ging 1929 auf fünf, und die freien Tage wurden nach Farben verteilt. So konnte es passieren, dass Mann und Frau nie gleichzeitig frei hatten. Gehalten hat beides nicht. In Frankreich waren die sieben Tage 1806 zurück, in der Sowjetunion 1940.</p>'''),
src=[('Planetary hours, Wikipedia','Planetenstunden, Wikipedia (englisch)','https://en.wikipedia.org/wiki/Planetary_hours'),('French Republican calendar, World History Encyclopedia','Der Revolutionskalender, World History Encyclopedia (englisch)','https://www.worldhistory.org/French_Republican_Calendar/0/')])

add('clock','odd','clock',('',''),
en=('ten-hour-day.html','Noon at five o\'clock',
"Revolutionary France cut the day into ten hours. There's a clock here that shows what time it would be right now.",
"In 1793 France had just got rid of its king and was looking for the next thing to fix. The clock was next. Ten hours in a day, a hundred minutes in an hour, a hundred seconds in a minute. Noon came at five.",'''
DCLOCK
<p>On paper it was beautiful. In life you had to buy a new watch, and the new hour lasted 2 hours and 24 of the old minutes, so nobody could say when lunch was. In 1795, after less than two years, the new time stopped being compulsory.</p>
<h2>So who gave us 24?</h2>
<p>The Egyptians split the daylight into 12 parts with a shadow and the night into 12 with rising stars. Why twelve, nobody knows for sure. One idea is that you can count it on one hand: use your thumb to tap the three joints on each of the other four fingers.</p>
<p>The sixty in our minutes comes from Sumer and Babylon. Sixty splits cleanly by 2, 3, 4, 5 and 6, which is handy when you have to share grain and don't own a calculator.</p>
<h2>Rubber hours</h2>
<p>For most of history an hour had no fixed length. A daylight hour was long in summer and short in winter. Mechanical clocks ironed that out in the 14th century, because a gear doesn't know what season it is.</p>
<p>Even the Earth doesn't keep to 24. Measured against the stars it turns once in 23 hours and 56 minutes. And 1.4 billion years ago a day was only a little over 18 hours long.</p>'''),
de=('zehn-stunden.html','Mittag um fünf',
"Das revolutionäre Frankreich teilte den Tag in zehn Stunden. Hier läuft eine Uhr, die zeigt, wie spät es jetzt wäre.",
"1793 war Frankreich gerade seinen König losgeworden und suchte das Nächste, was man reparieren könnte. Die Uhr war dran. Zehn Stunden am Tag, hundert Minuten in der Stunde, hundert Sekunden in der Minute. Mittag war um fünf.",'''
DCLOCK
<p>Auf dem Papier war das wunderschön. Im Leben brauchtest du eine neue Uhr, und die neue Stunde dauerte 2 Stunden und 24 alte Minuten, also konnte keiner mehr sagen, wann es Essen gibt. 1795, nach nicht einmal zwei Jahren, war die neue Zeit keine Pflicht mehr.</p>
<h2>Und wer hat uns die 24 eingebrockt?</h2>
<p>Die Ägypter teilten den Tag mit einem Schatten in 12 Teile und die Nacht mit aufgehenden Sternen in weitere 12. Warum zwölf, weiß niemand genau. Eine Idee ist, dass man es an einer Hand abzählen kann: Der Daumen tippt an den anderen vier Fingern die je drei Glieder ab.</p>
<p>Die sechzig in unseren Minuten kommt aus Sumer und Babylon. Sechzig lässt sich glatt durch 2, 3, 4, 5 und 6 teilen. Das ist praktisch, wenn man Getreide verteilen muss und keinen Taschenrechner hat.</p>
<h2>Stunden aus Gummi</h2>
<p>Die längste Zeit war eine Stunde gar nicht festgelegt. Im Sommer war die Tagesstunde lang, im Winter kurz. Glattgebügelt haben das die mechanischen Uhren im 14. Jahrhundert, denn ein Zahnrad weiß nicht, welche Jahreszeit ist.</p>
<p>Und selbst die Erde hält sich nicht an die 24. Gegen die Sterne gemessen dreht sie sich in 23 Stunden und 56 Minuten einmal herum. Vor 1,4 Milliarden Jahren dauerte ein Tag nur gut 18 Stunden.</p>'''),
src=[('Decimal time, MacTutor, University of St Andrews','Dezimalzeit, MacTutor, University of St Andrews (englisch)','https://mathshistory.st-andrews.ac.uk/HistTopics/Decimal_time.html'),('How the French made a 10-hour day, Mental Floss','Wie die Franzosen den Zehn-Stunden-Tag machten, Mental Floss (englisch)','https://www.mentalfloss.com/history/decimal-time-how-french-made-10-hour-day')])

add('oct','odd','oct',('',''),
en=('missing-days.html','They went to bed on the 4th and woke up on the 15th',
"Ten days of October 1582 never happened. The culprit was eleven minutes a year.",
"In Italy and Spain people went to bed on October 4, 1582, and got up on October 15. Nobody had overslept. Eleven minutes had been piling up for sixteen centuries.",'''
<p>A year lasts 365 days, 5 hours, 48 minutes and 45 seconds. Julius Caesar rounded the tail up to six hours and added a day every four years. Close, but a little too generous. The calendar slipped by about 11 minutes a year, which makes a full day every 128 years. By the 16th century spring was arriving ten days early, and the church, which counts Easter from the start of spring, had a problem.</p>
<p>Pope Gregory XIII crossed out the ten days and fixed the rule: a year that divides by 100 is a leap year only if it also divides by 400. That's why 2000 had a February 29 and 2100 won't.</p>
<h2>America lost eleven</h2>
<p>Britain wasn't going to take orders from a pope, so it held out until 1752. By then the gap had grown by another day. In London, Boston and Philadelphia, September 2 was followed by September 14. George Washington was born on February 11 by the old calendar. We celebrate him on the 22nd.</p>
<h2>And 365 isn't forever either</h2>
<p>The Moon drags the tides around and slowly brakes the Earth, so days get longer. The paleontologist John Wells counted the daily growth lines on corals almost 400 million years old and found about 400 of them to a year. There were more days back then, and each was about 22 hours long.</p>'''),
de=('verlorene-tage.html','Am 4. ins Bett, am 15. aufgewacht',
"Zehn Tage im Oktober 1582 hat es nie gegeben. Schuld waren elf Minuten im Jahr.",
"In Italien und Spanien gingen die Leute am 4. Oktober 1582 schlafen und standen am 15. auf. Verschlafen hatte niemand. Elf Minuten hatten sich sechzehn Jahrhunderte lang aufgestaut.",'''
<p>Ein Jahr dauert 365 Tage, 5 Stunden, 48 Minuten und 45 Sekunden. Julius Cäsar rundete den Schwanz auf sechs Stunden auf und gab alle vier Jahre einen Tag dazu. Knapp daneben, etwas zu großzügig. Der Kalender rutschte jedes Jahr um rund 11 Minuten weg, das macht in 128 Jahren einen ganzen Tag. Im 16. Jahrhundert kam der Frühling zehn Tage zu früh, und die Kirche, die von da aus Ostern berechnet, hatte ein Problem.</p>
<p>Papst Gregor XIII. strich die zehn Tage und besserte die Regel nach: Ein Jahr, das durch 100 teilbar ist, wird nur dann Schaltjahr, wenn es auch durch 400 geht. Darum hatte 2000 einen 29. Februar, und 2100 bekommt keinen.</p>
<h2>In Deutschland galten zwei Kalender</h2>
<p>Katholische Gebiete stellten schon in den 1580ern um. Die evangelischen wollten sich vom Papst nichts sagen lassen und blieben beim alten Kalender, über hundert Jahre lang. Wer von einem Ort in den nächsten ging, konnte zehn Tage in die Zukunft laufen. Erst 1700 zogen die meisten evangelischen Länder nach: Auf den 18. Februar folgte der 1. März.</p>
<h2>Und auch 365 bleibt nicht</h2>
<p>Der Mond zieht die Gezeiten um die Erde und bremst sie dabei langsam, also werden die Tage länger. Der Paläontologe John Wells zählte an fast 400 Millionen Jahre alten Korallen die täglichen Wachstumslinien und kam auf rund 400 im Jahr. Damals gab es mehr Tage, und jeder dauerte etwa 22 Stunden.</p>'''),
src=[('Adoption of the Gregorian calendar, Wikipedia','Einführung des gregorianischen Kalenders, Wikipedia (englisch)','https://en.wikipedia.org/wiki/Adoption_of_the_Gregorian_calendar'),('Errors in the Julian calendar, MacTutor','Fehler im julianischen Kalender, MacTutor (englisch)','https://mathshistory.st-andrews.ac.uk/Extras/JulianErrors/')])

# Answers to what viewers of the English and German channels asked (comments collected December 29, 2026)
add('ask','radio','ask',('',''),
en=('your-questions.html','“How the heck do I do this with little to no knowledge of computers?”',
"You asked under the videos, and we mostly kept quiet. Here are the answers, starting with the bill.",
"Somebody wrote that under one of our videos, and seven people pressed like. We never answered. So here it is, along with everything else you've been asking.",'''
<p>You do it by not buying a bare board. Get a radio that comes finished, like the T1000-E: it's a sealed card with Meshtastic already on it. You install the app, tap the card's name, choose your country, and you're done. No flashing, no soldering, no command line. <a href="@setup">The setup page</a> walks you through it.</p>
<h2>“What do I need and how much would I have to pay for it?”</h2>
<p>Someone in the comments guessed two or three hundred dollars. For a first try it's far less. Two of those cards come to about $80, and the phone you already have does the rest. There's no subscription, because there's no company in the middle to send you one. And no, it doesn't have to be Amazon: <a href="@buy">the shops are here</a>.</p>
<p>Both of you need a radio, though. A normal phone can't hear this network, so a message to somebody without a box goes nowhere.</p>
<h2>“Nothing near me”</h2>
<p>Sixty-one people liked that comment. And it's the honest weak spot: with no other nodes around, there's nobody to carry your message across town. So don't start with the town. Start with one person you'd want to reach when the phones are out, and give them the second box. If your houses are too far apart, a third one goes up high, somewhere between you.</p>
<p>Before you decide you're alone, put the node in your highest window for a day and check that it uses the same preset as <a href="https://meshtastic.org/docs/community/local-groups/">the group closest to you</a>. With the wrong preset a busy city looks just as empty as a desert.</p>
<h2>Can you write to one person, and can the others read it?</h2>
<p>There are no numbers. Everyone shows up in a list under the name they picked, and you tap the one you want. A direct message is locked with that person's own key, so the boxes in between pass it along without being able to open it.</p>
<p>The public channel is another matter. Its key is printed in the manual, so treat it like talking on a bus. For your family, make a separate channel with its own key.</p>
<h2>Meshtastic and MeshCore on one board?</h2>
<p>One at a time. There's a single radio on the board, and the two networks talk in different ways. Tinkerers have built launchers that let you pick a firmware when the device starts, but while you're in one network you're deaf to the other. If you want both at once, it takes two boards, and people do put two in one case. <a href="@core">How to choose between them</a> is its own story.</p>
<h2>And isn't this just an ESP32?</h2>
<p>Partly. The ESP32 is the brain, and you'll find it in light bulbs. What makes the difference is the second chip next to it, the LoRa radio. The brain costs a few dollars and reaches as far as your Wi-Fi does. The radio is what gets a sentence across the valley.</p>
<p>Two questions were too big to squeeze in here: <a href="@law">whether you're allowed to do this</a> and <a href="@power">what's left of it when the power goes out</a>.</p>'''),
de=('eure-fragen.html','„Wozu braucht man es?“',
"Ihr habt unter den Videos gefragt, und wir haben meistens geschwiegen. Hier kommen die Antworten.",
"Das stand unter einem unserer Videos, und die Frage ist gut. Also holen wir die Antwort hier nach, zusammen mit allem anderen, was ihr wissen wolltet.",'''
<p>Man braucht es für den Tag, an dem das Handy zwar noch leuchtet, aber oben kein Netz mehr steht. Oder für die Hütte, wo nie eins war. Dann schreibst du einem Menschen „Bin gut angekommen“, und der Satz geht von deinem Kästchen direkt zu seinem, ohne Mast, ohne Internet und ohne Anbieter. An allen anderen Tagen ist es ein ziemlich nettes Hobby.</p>
<h2>„Woher bekommt man das?“</h2>
<p>Wir haben damals nur „Amazon oder eBay“ geantwortet. Das geht besser: Es gibt Shops in Deutschland und den Niederlanden, die so etwas auf Lager haben, und <a href="@buy">hier stehen sie mit Preisen</a>. Für den Anfang reichen zwei T1000-E für zusammen rund 100 Euro. Das ist eine fertige Karte, auf der Meshtastic schon drauf ist. Du musst nichts löten und nichts aufspielen.</p>
<p>Ein Abo gibt es nicht, denn in der Mitte sitzt niemand, der dir eine Rechnung schicken könnte. Nur brauchen beide so ein Kästchen. Ein normales Handy hört dieses Netz nicht.</p>
<h2>Und wenn in der Nähe keiner ist?</h2>
<p>Das ist die ehrliche Schwachstelle: Ohne andere Knoten trägt niemand deine Nachricht durch den Ort. Fang deshalb nicht mit dem Ort an. Fang mit dem einen Menschen an, den du erreichen willst, wenn die Telefone schweigen, und gib ihm das zweite Kästchen. Wohnt ihr zu weit auseinander, kommt ein drittes möglichst weit oben dazwischen.</p>
<p>Bevor du dich für allein hältst, leg den Knoten einen Tag ins höchste Fenster und schau nach, welches Preset <a href="https://meshtastic.org/docs/community/local-groups/">die nächste Gruppe</a> benutzt. In Berlin ist es MediumFast, in Hessen ShortSlow. Mit dem falschen sieht eine volle Stadt genauso leer aus wie die Lüneburger Heide.</p>
<h2>Kann man einem Einzelnen schreiben, und liest da jemand mit?</h2>
<p>Nummern gibt es nicht. Alle stehen mit dem Namen in der Liste, den sie sich gegeben haben, und du tippst den richtigen an. Eine Direktnachricht ist mit dem Schlüssel dieses einen Menschen verschlossen. Die Kästchen dazwischen reichen sie weiter und können sie nicht öffnen.</p>
<p>Im öffentlichen Kanal ist das anders. Dessen Schlüssel steht in der Anleitung, also rede dort wie in der Straßenbahn. Für die Familie legst du einen eigenen Kanal mit eigenem Schlüssel an.</p>
<h2>Meshtastic und MeshCore auf einer Platine?</h2>
<p>Nur nacheinander. Auf der Platine sitzt ein einziges Funkteil, und die beiden Netze sprechen verschieden. Bastler haben zwar Startmenüs gebaut, in denen du beim Einschalten die Firmware wählst, aber solange du im einen Netz bist, bist du für das andere taub. Wer beides gleichzeitig will, nimmt zwei Platinen, gern im selben Gehäuse. <a href="@core">Welches von beiden zu dir passt</a>, ist eine eigene Geschichte.</p>
<h2>Kann ich damit die Kamera auf dem Acker anschauen?</h2>
<p>Nein. Ein Video passt durch dieses Netz nicht durch, nicht einmal ein ruckeliges. Ein Messwert vom Wassertank passt wunderbar. Für Bilder gibt es <a href="@manet">etwas anderes</a>, mit eigenen Haken.</p>
<p>Zwei Fragen waren zu groß für diese Seite: <a href="@law">ob man das überhaupt darf</a> und <a href="@power">was davon übrig bleibt, wenn der Strom weg ist</a>.</p>'''),
src=[('Encryption, Meshtastic docs','Verschlüsselung, Meshtastic (englisch)','https://meshtastic.org/docs/overview/encryption'),('Local groups','Örtliche Gruppen (englisch)','https://meshtastic.org/docs/community/local-groups/'),('A launcher that picks the firmware at start, DualMeck','Startmenü für zwei Firmwares, DualMeck (englisch)','https://github.com/pelgraine/Meck-P4/discussions/14')])

add('law','radio','law',('',''),
en=('is-it-legal.html','Is this even legal?',
"No license for the little box. But there's one rule about width that has split American meshes in two.",
"You buy a small transmitter online, screw on an antenna and start sending encrypted messages to strangers. It feels like something you should have asked permission for.",'''
<p>You didn't have to. The boxes from our videos work between 902 and 928 MHz, a strip that in the US is open to everybody. No license, no call sign, no fee, and encryption is fine. Meshtastic caps itself at one watt there, which is the limit for this kind of radio.</p>
<h2>The argument about width</h2>
<p>Then somebody read the rule again. For radios like these it says the signal has to be at least 500 kHz wide. Meshtastic's old default, LongFast, is 250. MeshCore's American default is 62.5.</p>
<p>Whether the rule really hits these networks is something people have been arguing about since the fall of 2025. As of late 2026 the FCC hadn't said a word about it, and nobody was known to have been fined. Meshtastic didn't wait: since firmware 2.8 a new radio in the US starts on LongTurbo, which is 500 wide. MeshCore still recommends 62.5, and Philadelphia's group published its own 500 kHz version.</p>
<p>So now there are streets where the old boxes and the new ones can't hear each other. We can't settle the legal side for you. If you want to be on the safe side of the rule, that's 500 kHz. If you want to be heard, it's whatever your neighbors run. Ask them which way they're going before you pick. <a href="@setup">Here's where that setting lives</a>.</p>
<h2>Where encryption is off limits</h2>
<p>A few of you caught us on this one under the Reticulum video, and you were right to. On ham frequencies you need a license, you give your call sign, and you're not allowed to hide what a message says. Reticulum hides everything by default. So the trick with the squealing walkie-talkie doesn't belong on the ham bands.</p>
<h2>Could you send it over CB?</h2>
<p>Not in the US. CB here is for voices, and the rules list only voice modes. In Germany eight CB channels are open for data, so if you saw a German do it, they weren't breaking anything.</p>
<h2>Packing it for a trip</h2>
<p>The American strip isn't free everywhere. In Europe these radios live around 868 MHz, with less power and a limit on how long you may transmit. Other countries have their own bands, and some don't want you to have such a thing at all. “Free jail time,” joked a viewer about India. Look it up before you fly, and change the region in the app when you land. If your radio only does 915, leave it at home.</p>
<p class="note">We make videos, we're not lawyers. Checked December 29, 2026.</p>'''),
de=('ist-das-erlaubt.html','Darf man das überhaupt?',
"Zwei Zuschauer, zwei Zahlen: Der eine sagt, man darf sechs Minuten pro Stunde senden, der andere ein Hundertstel der Zeit. Beide haben recht.",
"Unter einem Video schrieb jemand, man dürfe nur sechs Minuten pro Stunde senden. Unter einem anderen stand: ein Hundertstel der Zeit. Wir haben bei der Bundesnetzagentur nachgelesen, und das Schöne ist, beide haben recht.",'''
<p>Es kommt darauf an, wo du funkst. Bei 868,0 bis 868,6 MHz ist es ein Prozent, das sind 36 Sekunden pro Stunde, mit höchstens 25 Milliwatt. Ein Stückchen weiter oben, zwischen 869,4 und 869,65 MHz, sind es zehn Prozent, also sechs Minuten, und dazu 500 Milliwatt. Genau in diesem Streifen sitzt Meshtastic, wenn du die Region EU_868 einstellst.</p>
<p>Eine Zulassung brauchst du dafür nicht, ein Rufzeichen auch nicht, und verschlüsseln darfst du. Die Sendezeit zählt das Gerät selbst mit. Ist sie verbraucht, schweigt es, bis wieder etwas frei wird. In den Einstellungen gibt es einen Schalter, der diese Grenze abstellt. Lass ihn in Ruhe.</p>
<h2>Reicht das für einen Sensor?</h2>
<p>Jemand wollte alle fünf Minuten 80 Byte schicken. Wir haben es für die langsame Einstellung LongFast ausgerechnet: Eine solche Nachricht dauert ungefähr eine Sekunde. Das macht zwölf Sekunden pro Stunde, erlaubt sind 360. Das passt also locker, nur leitet dein Knoten nebenbei auch die Nachrichten der anderen weiter, und das zählt mit.</p>
<h2>Wo Verschlüsseln verboten ist</h2>
<p>Im Amateurfunk. Dort brauchst du eine Zulassung und ein Rufzeichen, darfst dafür mit viel mehr Leistung senden, aber jeder muss mithören können. So steht es in § 16 der Amateurfunkverordnung. Darauf habt ihr uns beim Reticulum-Video hingewiesen, zu Recht: Reticulum verschlüsselt von Haus aus alles, und auf Amateurfunkfrequenzen hat das nichts verloren.</p>
<h2>Und Daten über CB-Funk?</h2>
<p>Da haben wir in den Kommentaren nur „theoretisch ja“ geantwortet. Jetzt richtig: Ja, auf den Kanälen 6, 7, 24, 25, 52, 53, 76 und 77. In FM mit bis zu 4 Watt, und selbst eine Station, die allein vor sich hin arbeitet, ist für Daten erlaubt, solange du sie im Griff behältst. Dauersenden und Baken sind es nicht. In einigen Landkreisen nahe der Grenze sind feste Stationen auf den Kanälen ab 41 tabu, dort bleiben dir die ersten vier.</p>
<h2>Die Karte aus Amerika</h2>
<p>Einer fragte, was passiert, wenn man die HaLow-Karte aus den USA einfach trotzdem einschaltet. Sie funkt irgendwo zwischen 902 und 928 MHz, und dieser breite Streifen ist dafür bei uns nicht freigegeben. Ein Teil davon gehört den Handynetzen. Du störst dann womöglich jemanden, der gerade telefoniert, und das ist ein schlechter Weg, den Messwagen der Bundesnetzagentur kennenzulernen. Kauf die Version für Europa, auch wenn sie <a href="@manet">weniger kann</a>.</p>
<p class="note">Wir machen Videos und sind keine Juristen. Gilt für Deutschland, nachgelesen am 29. Dezember 2026.</p>'''),
src=[('The width rule, 47 CFR 15.247','Kurzstreckenfunk, Bundesnetzagentur, Vfg. 91/2025 (PDF)',{'en':'https://www.law.cornell.edu/cfr/text/47/15.247','de':'https://www.bundesnetzagentur.de/DE/Fachthemen/Telekommunikation/Frequenzen/Allgemeinzuteilungen/_DL/vfg91_2025.pdf?__blob=publicationFile&v=3'}),('The 500 kHz question, Mesh101','CB-Funk, Bundesnetzagentur, Vfg. 88/2026 (PDF)',{'en':'https://mesh101.com/news/post-35-the-500-khz-question/','de':'https://www.bundesnetzagentur.de/DE/Fachthemen/Telekommunikation/Frequenzen/Allgemeinzuteilungen/_DL/MobilfunkDectWlanCBFunk/vfg88_2026.pdf'}),('Philly Mesh on its 500 kHz switch','Amateurfunkverordnung § 16',{'en':'https://phillymesh.net/2026/09/02/fcc-regulations/','de':'https://www.gesetze-im-internet.de/afuv_2005/__16.html'}),('Ham rules on encryption, 47 CFR 97.113','Sendezeit und Regionen, Meshtastic (englisch)',{'en':'https://www.law.cornell.edu/cfr/text/47/97.113','de':'https://meshtastic.org/docs/configuration/radio/lora'}),('CB rules, 47 CFR Part 95 Subpart D','Verschlüsselung bei Reticulum (englisch)',{'en':'https://www.ecfr.gov/current/title-47/chapter-I/subchapter-D/part-95/subpart-D','de':'https://reticulum.network/manual/'})])

add('power','ready','power',('',''),
en=('when-the-power-goes.html','And what if there\'s no electricity?',
"Fair question. The little box needs less of it than you'd think, and the trouble starts somewhere else.",
"You keep asking this under the videos about radio without a network. Fine, no towers. But the box runs on power too, so what have you won?",'''
<p>Time, mostly. A cell tower needs its generator refueled. The box needs what's in your jacket. In one hobbyist's test a T1000-E ran for more than two days on a charge, and a board with the same thrifty kind of chip went 12 days on a small 2,000 mAh battery.</p>
<p>The hungry Heltec V3 emptied that same battery in 21 hours. By our math, an ordinary 10,000 mAh power bankAMZP(bank) would carry it for about three days. Try that at home first, because some power banks decide nothing is plugged in and switch themselves off.</p>
<h2>Your phone dies before the radio does</h2>
<p>That's the part people forget. The T1000-E has no screen, so once the phone is empty you can't read a thing. Keep the power bank for the phone, turn on airplane mode, and switch only Bluetooth back on. Or take <a href="@buy">a radio with its own keyboard</a> and leave the phone out of it.</p>
<h2>What's still up there on the roof</h2>
<p>A node with a solar panel doesn't notice the outage. A node plugged into somebody's wall goes silent along with the fridge, unless there's a battery behind it. So on the second evening the network has fewer holes the more of its roofs run on sunlight. A finished box like that is the SenseCAP Solar NodeAMZB(solar), and in winter it wants a spot that really sees the sun.</p>
<p>A hurricane can still take the antenna off the roof. Then the message looks for another way round, if there is one.</p>
<h2>Won't it collapse if everybody starts writing?</h2>
<p>It can. The whole neighborhood shares one narrow channel, and on the slow LongFast setting that's about a thousand bits per second for everyone together. In Wellington, New Zealand, a mesh of 150 nodes choked on it, and messages went missing until they all moved to a faster preset. So agree on something with your people beforehand: short messages, set times, and no “hello, anyone there?” every five minutes.</p>
<h2>What it won't do</h2>
<p>Nobody at 911 is listening. The mesh won't warn you either, so keep a battery or crank radio in the drawer for the news. And don't plug it in for the first time on the night the lights go out. Both boxes charged, the same preset, one test message a month. That's all the preparing there is.</p>
<p>Want to know what else goes into the drawer? <a href="@kit">Pack your can</a>.</p>'''),
de=('wenn-der-strom-weg-ist.html','Und wenn kein Strom da ist?',
"Die häufigste Frage auf unserem Kanal. Das Kästchen braucht weniger, als du denkst, und der Ärger fängt woanders an.",
"Keine Frage kommt unter unseren Videos so oft. Schön und gut, keine Masten nötig. Aber das Kästchen braucht doch auch Strom, was hast du also gewonnen?",'''
<p>Vor allem Zeit. Das Kästchen lebt von dem, was in deiner Jacke steckt. Im Test eines Bastlers lief ein T1000-E mit einer Ladung über zwei Tage, und eine Platine mit einem ähnlich sparsamen Chip schaffte 12 Tage an einem kleinen Akku mit 2000 mAh.</p>
<p>Der hungrige Heltec V3 hatte denselben Akku nach 21 Stunden leer. Nach unserer Rechnung hält ihn eine gewöhnliche Powerbank mit 10.000 mAhAMZP(bank) ungefähr drei Tage am Leben. Probier das vorher zu Hause aus, denn manche Powerbanks glauben, es hänge nichts dran, und schalten sich ab.</p>
<h2>Dein Handy stirbt vor dem Funkgerät</h2>
<p>Das vergessen die meisten. Der T1000-E hat kein Display, und ist das Handy leer, kannst du nichts mehr lesen. Heb die Powerbank also fürs Handy auf, geh in den Flugmodus und schalte nur Bluetooth wieder ein. Oder du nimmst gleich <a href="@buy">ein Gerät mit eigener Tastatur</a> und lässt das Handy aus dem Spiel.</p>
<h2>Was oben auf den Dächern weiterläuft</h2>
<p>Ein Knoten mit Solarpanel merkt vom Stromausfall nichts. Ein Knoten an der Steckdose verstummt zusammen mit dem Kühlschrank, wenn kein Akku dahinter hängt. Je mehr Dächer von der Sonne leben, desto weniger Löcher hat das Netz also am zweiten Abend. Fertig zu kaufen gibt es so etwas als SenseCAP Solar Node (AMZ(solar)<a href="https://www.berrybase.de/es/seeed-solar-node-p1-pro-lora-outdoor-repeater-gps-akku-868-930mhz-xiao-nrf52840-5w-solar">BerryBase</a>). Im deutschen Winter braucht er einen Platz, der die Sonne auch wirklich sieht.</p>
<p>Ein Orkan kann die Antenne trotzdem vom Dach holen. Dann sucht sich die Nachricht einen anderen Weg, falls es einen gibt.</p>
<h2>Und wenn dann alle auf einmal schreiben?</h2>
<p>Dann kann es eng werden. Die ganze Gegend teilt sich einen schmalen Kanal, und in der langsamen Einstellung LongFast sind das rund tausend Bit pro Sekunde für alle zusammen. In Wellington in Neuseeland verschluckte sich ein Netz mit 150 Knoten daran, Nachrichten gingen verloren, bis alle auf ein schnelleres Preset umzogen. Sprich dich mit deinen Leuten also vorher ab: kurze Nachrichten, feste Zeiten und kein „Hallo, hört mich jemand?“ alle fünf Minuten.</p>
<h2>Was es nicht kann</h2>
<p>Die 112 hört hier nicht mit. Warnen wird dich das Netz auch nicht, dafür gehört ein Radio mit Batterie oder Kurbel in die Schublade. Und pack das Kästchen nicht an dem Abend zum ersten Mal aus, an dem das Licht ausgeht. Beide geladen, gleiches Preset, einmal im Monat eine Testnachricht. Mehr Vorbereitung ist es gar nicht.</p>
<p>Was sonst noch in die Schublade gehört? <a href="@kit">Pack deine Dose</a>.</p>'''),
src=[('Battery tests by a hobbyist','Akkutests eines Bastlers (englisch)','https://harukitoreda.github.io/Meshtastic-Experiments/Battery-Runtime-Tests'),('Speeds and the Wellington mesh, Meshtastic','Tempo und das Netz in Wellington, Meshtastic (englisch)','https://meshtastic.org/blog/why-your-mesh-should-switch-from-longfast/'),('SenseCAP Solar Node review, NodakMesh','Test des SenseCAP Solar Node, NodakMesh (englisch)','https://nodakmesh.org/blog/seeed-sensecap-solar-node-p1-pro-review')])
