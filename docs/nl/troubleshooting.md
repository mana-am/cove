# Als er iets misgaat

Zoek hieronder het bericht dat je hebt gezien. Elk onderdeel legt in gewone taal uit wat het betekent en wat je eraan kunt doen.

## Fouten in één oogopslag

Als een aanroep niet werkt, stopt je script met een foutmelding met een korte code. Python en Node tonen een `CoveError`, en de terminal print `cove: <code>: <message>`.

| Code | Wat het betekent | Wat je kunt doen |
| --- | --- | --- |
| `permission-denied` | Jij (of degene die het script gebruikt) hebt een toestemming geweigerd. | Zet dit aan in Instellingen › Apps › Cove. [Meer](#permission-denied) |
| `needs-foreground` | De methode toont iets op het scherm, maar Cove is niet geopend. | Open Cove en voer het daar uit. [Meer](#needs-foreground) |
| `capability-unavailable` | Dit apparaat of deze iOS-versie kan dit niet. | Controleer dit met `cove methods`. [Meer](#capability-unavailable) |
| `timeout` | Het duurde te lang, dus Cove heeft het gestopt. | Probeer het opnieuw of geef het meer tijd. [Meer](#timeout) |
| `invalid-input` | Een opgegeven waarde ontbreekt, is verkeerd gespeld of heeft het verkeerde type. | Vergelijk met de pagina van de methode in de referentie. [Meer](#invalid-input) |
| `busy` | Iets anders gebruikt dit op dit moment. | Wacht even en probeer het opnieuw. |
| `cancelled` | Het programma heeft de aanroep gestopt: Ctrl+C, of het is eerst geëindigd. | Gebruik in Node `await` bij elke aanroep. |
| `unknown-method` | Deze versie van Cove heeft die methode niet. | Controleer de spelling of werk Cove bij. |
| `native-error` | iOS heeft een probleem gemeld. | Lees het bericht: daar staat wat iOS aangaf. |
| `needs-app` | Het script draait buiten Cove. | Voer het uit in Cove. [Meer](#needs-app) |

Op Annuleer tikken in een dialoogvenster of kiezer is geen fout. De aanroep geeft `None` terug in Python en `null` in Node, dus controleer daarop.

<a id="permission-denied"></a>

## `permission-denied`: je hebt nee gezegd

iOS vraagt één keer toestemming voordat Cove privégegevens mag gebruiken: je agenda's, herinneringen, contacten, foto's, locatie, camera, microfoon enzovoort. Als je op Sta niet toe hebt getikt, mislukt elke volgende aanroep met `permission-denied` en vraagt iOS het niet opnieuw.

Om dit op te lossen, open je de Instellingen-app, ga je naar **Apps › Cove** en zet je de toestemming aan. Voer het script daarna opnieuw uit.

> Toestemming wordt alleen gevraagd terwijl Cove op het scherm geopend is. Voer een nieuw script één keer uit in Cove en beantwoord de vragen voordat je het start vanuit een widget of een opdracht.

<a id="terminal-approval"></a>

## De terminal vraagt "Allow terminal programs to use …?"

Elk Linux-programma kan in de terminal van Cove draaien, inclusief programma's die je zelf hebt geïnstalleerd. De eerste keer dat een terminalprogramma een bepaald soort privégegevens leest met `cove call`, zoals je agenda, vraagt Cove je daarom één keer om toestemming. Je antwoord wordt voor dat soort gegevens bewaard.

- Python- en Node-scripts in Cove (`python3`, `node`, de knop Uitvoeren) vragen dit niet. Alleen andere terminalprogramma's doen dat.
- Bekijk je antwoorden: `cove call app.terminalAccess.list`.
- Van gedachten veranderd: `cove call app.terminalAccess.reset` vergeet alle antwoorden, zodat het de volgende keer opnieuw wordt gevraagd. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` vergeet er maar één.

Als je nee hebt gezegd, mislukt de aanroep met `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove staat niet op het scherm

Sommige methoden tonen iets: meldingen, lijsten, kiezers, de camera, het deelmenu. Andere hebben om andere redenen Cove op het scherm nodig, zoals voor je huidige locatie of het lezen van het klembord. Ze werken alleen terwijl Cove geopend is.

Scripts die worden gestart vanuit een widgetknop, een vernieuwingsscript van een widget of een Opdrachten-taak die Cove niet opent, draaien zonder venster. Daar mislukken deze methoden met `needs-foreground`.

- Voer het script in plaats daarvan uit in Cove, met ▶ of in de terminal.
- Gebruik in Opdrachten **Run Command in Cove**: dat opent Cove eerst.
- Of controleer eerst en doe iets stillers, zoals een melding. `app.capabilities.get` vertelt je wat er op dit moment werkt. Zie [Voorgrond en achtergrond](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: dit apparaat kan dit niet

De methode bestaat, maar dit apparaat of deze iOS-versie kan dit niet. Veelvoorkomende redenen:

- Het apparaat mist de hardware: een iPad kan geen NFC-tags lezen of haptische patronen afspelen, en de simulator heeft geen camera.
- iOS is te oud: AI op het apparaat (`ai.local`), vertalen (`ai.translate`) en wekkers (`pim.alarm`) vereisen iOS 26 of nieuwer.
- Een instelling staat uit: voor AI op het apparaat moet Apple Intelligence aan staan in Instellingen.
- Er is geen internet: het weer en kaarten hebben dat nodig.

Typ `cove methods` in de terminal om elke methode te zien en of deze op dit moment op dit apparaat werkt. In een script geeft `app.capabilities.get` dezelfde lijst, met de reden erbij. De [voorbeelden](examples.md) slaan een ontbrekende functie over met een kort bericht, zodat je kunt afkijken hoe zij dat doen.

<a id="timeout"></a>

## `timeout`: het duurde te lang

Elke methode heeft een tijdslimiet, zodat een script nooit eindeloos blijft wachten. Dialoogvensters en kiezers wachten tot tien minuten op je; de meeste andere aanroepen 30 seconden. De pagina van elke methode in de referentie vermeldt de limiet.

- Probeer het opnieuw: een traag netwerk of een druk apparaat is vaak de oorzaak.
- Webpagina's (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` en iCloud-downloads accepteren een parameter `timeout`: geef ze meer seconden.

<a id="invalid-input"></a>

## `invalid-input`: een waarde klopt niet

Een parameter ontbreekt, is verkeerd gespeld of heeft het verkeerde type (tekst waar een getal hoort). Controleer eerst deze punten:

- Namen: Python gebruikt underscores (`start_date`), Node gebruikt camelCase in één object (`{ startDate }`), en de terminal gebruikt dezelfde namen als Node, in JSON.
- Datums zijn tekst zoals `2026-12-15` of `2026-12-15T09:30`.
- Zet in de terminal de JSON tussen enkele aanhalingstekens: `cove call ui.toast '{"text":"Hi"}'`.

De foutmelding noemt de parameter. De pagina van elke methode in de [referentie](reference/index.md) somt de parameters op.

## Meldingen verschijnen niet

- Meldingen staan mogelijk uit voor Cove. Controleer Instellingen › Apps › Cove › Meldingen, of voer `cove call extension.notification.getStatus` uit.
- Een Focus, zoals Niet storen of Slapen, kan ze verbergen.
- Een melding met een `delay` of een `date` komt later. `extension.notification.getPending` geeft een lijst van de meldingen die nog wachten.
- Opnieuw versturen met dezelfde `id` vervangt de eerdere melding in plaats van er een toe te voegen.

<a id="files"></a>

## Waar zijn mijn bestanden?

Bestanden die de SDK voor je aanmaakt, zoals gekozen foto's, scans, opnamen en schermafbeeldingen van webpagina's, gaan naar een map met de naam `Cove SDK` in de thuismap van de terminal: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` enzovoort. Methoden geven het volledige pad van elk bestand terug, en dat pad werkt in Python, Node en de terminal.

De Bestanden-app toont deze map niet. Om een bestand te bewaren, verplaats je het naar de map van Cove of naar een project, of laat je de gebruiker het opslaan met `data.fileExport.save`. Verwijder bestanden die je niet meer nodig hebt.

Wanneer je een methode een bestandspad meegeeft, is een volledig pad het veiligst. Relatieve paden worden uitgelegd in [Bestanden en paden](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, of "No module named cove"

De module `cove` werkt alleen binnen Cove op iPhone en iPad.

- Op een computer werkt het niet: er is geen apparaat om mee te praten. Schrijf het script op de computer en voer het daarna uit in Cove.
- Doe geen `pip install cove` of `npm install cove`. Dat zijn pakketten van andere mensen met dezelfde naam. De eigen module van Cove is er al.
- In de terminal van Cove heeft de Linux-versie `node-linux` dit niet (`python3-linux` wel). Gebruik `python3` of `node` van Cove, of `cove call` vanuit elk ander Linux-programma.

## Kom je er nog steeds niet uit?

- Voer `cove methods` en `cove call app.capabilities.get` uit en kijk wat ze over de methode zeggen.
- Probeer het bijbehorende [voorbeeld](examples.md). Als dat werkt, vergelijk het dan met je script.
- Vraag het ons: [Ondersteuning](https://coveide.app/support/).
