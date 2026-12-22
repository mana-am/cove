# Cove SDK

Laat je iPhone of iPad dingen doen met een paar regels code: elke ochtend een herinnering, een widget met een knop, de tekst in een foto. De Cove SDK is ingebouwd in Cove. Je hoeft niets te installeren, het werkt offline en het werkt precies hetzelfde in Python, Node en de terminal.

## Wat je kunt maken

Elk van deze voorbeelden is een kort recept met het volledige script, klaar om te kopiëren.

- **[Een widget met een knop](guides/water-widget.md)**: Tel glazen water vanaf je Beginscherm, zonder Cove te openen.
- **[Je dag in één melding](guides/morning-agenda.md)**: Elke ochtend de afspraken van vandaag uit je agenda.
- **[Tekst uit een foto](guides/photo-ocr.md)**: Kies een foto en kopieer de tekst erin.
- **[Vat samen wat je hebt gekopieerd](guides/summarize-clipboard.md)**: Apple's AI op het apparaat zelf, gratis en privé.
- **[Een webpagina opslaan](guides/save-web-page.md)**: Bewaar elk artikel als nette Markdown.
- **[Safari en het Deelmenu](guides/safari-and-share.md)**: Voer gebruikersscripts uit in Safari en stuur pagina's, tekst of foto's naar Cove.
- **[Uitvoeren vanuit Opdrachten of Siri](guides/shortcuts.md)**: Geef invoer mee en krijg een resultaat terug.
- **[Waar ben ik, en het weer](guides/location-weather.md)**: Je adres, de weersverwachting en koffie in de buurt.
- **[Kant-en-klare voorbeelden](examples.md)**: Staan al op je apparaat. Open er een en tik op Uitvoeren.

## Je eerste script

Dit kost minder dan een minuut. Open Cove, maak een nieuw bestand genaamd `hello.py` (of `hello.mjs` voor Node) en plak dit:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
```

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
```

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
```

Tik rechtsboven in de editor op ▶ (Uitvoeren). De eerste keer vraagt iOS of Cove meldingen mag sturen: tik op Sta toe. Er verschijnt een melding en je apparaat zegt hallo.

Meer is een SDK-aanroep niet: een naam, zoals `notify`, en een paar waarden, zoals de titel. [Aan de slag](getting-started.md) gaat een stap verder, met een vraag en een antwoord.

## Wat het kan

- Meldingen, Beginscherm-widgets, Live activiteiten en Spotlight-zoeken.
- Je agenda's, herinneringen en contacten, je locatie, kaarten, wekkers en timers, het weer en Gezondheid.
- Foto's en de camera, tekst en QR-codes lezen, spreken en luisteren, geluid afspelen en opnemen.
- Het klembord, de Sleutelhanger voor wachtwoorden en sleutels, de bestandenkiezer en iCloud Drive.
- Meldingen, lijsten, datumkiezers, bestandsvoorvertoningen en webpagina's op het scherm.
- Opdrachten en Siri, links die je scripts uitvoeren en Apple's AI en vertaling op het apparaat.

Alles draait op je apparaat. Cove heeft geen server ertussen: je agenda, foto's en locatie verlaten je iPhone of iPad nooit, tenzij je eigen script ze ergens naartoe stuurt.

## Termen die je tegenkomt

- **Method**: één ding dat de SDK kan doen, zoals `pim.calendar.getEvents` (agenda-afspraken lezen). Het deel vóór de laatste punt is de groep: `pim` voor persoonlijke gegevens, `media` voor foto's en geluid, enzovoort.
- **Parameter**: een waarde die je aan een method meegeeft, zoals de `title` van een melding.
- **Toestemming**: iOS vraagt je één keer voordat Cove je agenda, foto's, locatie en andere privégegevens mag gebruiken. Je kunt je keuze later wijzigen in Instellingen › Apps › Cove.
- **JSON**: een eenvoudige manier om gegevens als tekst te schrijven, zoals `{"title": "Hi"}`. De terminal gebruikt dit voor parameters en resultaten.
- **Promise en await**: in Node geeft een aanroep een Promise terug, wat betekent "het antwoord komt iets later". Zet `await` voor de aanroep om erop te wachten.

## Waar je verder kunt

- [Aan de slag](getting-started.md): je eerste scripts in Python, Node en de terminal, stap voor stap.
- [Voorbeelden](examples.md): de kant-en-klare scripts, wat elk script doet en hoe je het opent.
- [Als er iets misgaat](troubleshooting.md): elke foutmelding in gewone taal en wat je moet doen.
- [Gebruiken met AI-assistenten](ai-assistants.md): laat ChatGPT, Claude, Codex of Cursor Cove-scripts voor je schrijven.
- [Concepten](concepts.md): hoe aanroepen, toestemmingen, de achtergrond en bestanden werken.
- [Overstappen vanaf Scriptable](from-scriptable.md): elke Scriptable-API en wat je in plaats daarvan in Cove gebruikt.
- [Overstappen vanaf Pythonista](from-pythonista.md): de modules van Pythonista in Cove, wat werkt en wat niet.
- [Apple's Python-pakket (apple_fm_sdk)](apple-foundation-models.md): Apple's officiële pakket voor het model op het apparaat, ingebouwd in Cove: gesprekken, streaming en tools, met dezelfde code als op een Mac.
- [Referentie](reference/index.md): elke method, met gebruik in Python, Node en de terminal en een voorbeeld.

Om deze documentatie vanuit Cove te openen, voer je **Cove SDK: Open Documentation** uit vanuit het Help-menu of vanuit het Command Palette (de doorzoekbare lijst met alle opdrachten van Cove; ⇧⌘P op een toetsenbord). De documentatie wordt op deze website in jouw taal geopend. Voor als je offline bent, is er een Engelse versie ingebouwd in Cove.
