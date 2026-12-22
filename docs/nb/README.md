# Cove SDK

Få iPhone eller iPad til å gjøre ting med noen få linjer kode: en påminnelse hver morgen, en widget med en knapp, eller teksten i et bilde. Cove SDK er innebygd i Cove. Det er ingenting å installere, det fungerer uten nett, og det er likt i Python, Node og terminalen.

## Hva du kan lage

Hver av disse er en kort oppskrift med hele skriptet, klart til å kopieres.

- **[En widget med en knapp](guides/water-widget.md)**: Tell vannglass fra Hjem-skjermen uten å åpne Cove.
- **[Dagen din i én varsling](guides/morning-agenda.md)**: Dagens hendelser fra kalenderen din, hver morgen.
- **[Tekst fra et bilde](guides/photo-ocr.md)**: Velg et bilde og kopier teksten i det.
- **[Oppsummer det du kopierte](guides/summarize-clipboard.md)**: Apples AI på enheten, gratis og privat.
- **[Lagre en nettside](guides/save-web-page.md)**: Ta vare på en artikkel som ren Markdown.
- **[Safari og delingsarket](guides/safari-and-share.md)**: Kjør brukerskript i Safari og send sider, tekst eller bilder til Cove.
- **[Kjør det fra Snarveier eller Siri](guides/shortcuts.md)**: Send inn data og få et resultat tilbake.
- **[Hvor er jeg, og hvordan blir været](guides/location-weather.md)**: Adressen din, værmeldingen og kaffe i nærheten.
- **[Ferdige eksempler](examples.md)**: Ligger allerede på enheten din. Åpne ett og trykk Kjør.

## Ditt første skript

Dette tar under et minutt. Åpne Cove, lag en ny fil som heter `hello.py` (eller `hello.mjs` for Node), og lim inn dette:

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

Trykk på ▶ (Kjør) øverst til høyre i redigeringsprogrammet. Første gang spør iOS om Cove kan sende varslinger: trykk på Tillat. En varsling dukker opp, og enheten din sier hei.

Mer skal det ikke til for et SDK-kall: et navn, som `notify`, og noen verdier, som tittelen. [Kom i gang](getting-started.md) tar det ett steg videre, med et spørsmål og et svar.

## Hva det kan gjøre

- Varslinger, widgeter på Hjem-skjermen, Oppdateringer i sanntid og Spotlight-søk.
- Kalendere, påminnelser og kontakter, posisjonen din, kart, alarmer og nedtellinger, været og Helse.
- Bilder og kamera, lesing av tekst og QR-koder, tale og lytting, avspilling og opptak av lyd.
- Utklippstavlen, Nøkkelring for passord og nøkler, filvelgeren og iCloud Drive.
- Varsler, lister, datovelgere, forhåndsvisning av filer og nettsider på skjermen.
- Snarveier og Siri, lenker som kjører skriptene dine, og Apples AI og oversettelse på enheten.

Alt kjører på enheten din. Cove har ingen server mellom: kalenderen, bildene og posisjonen din forlater aldri iPhone eller iPad med mindre ditt eget skript sender dem et sted.

## Ord du vil møte

- **Metode**: én ting SDK-en kan gjøre, som `pim.calendar.getEvents` (lese kalenderhendelser). Delen før det siste punktumet er gruppen: `pim` for personlige data, `media` for bilder og lyd, og så videre.
- **Parameter**: en verdi du gir til en metode, for eksempel `title` i en varsling.
- **Tillatelse**: iOS spør deg én gang før Cove kan bruke kalenderen, bildene, posisjonen din og andre private ting. Du kan endre svaret senere i Innstillinger › Apper › Cove.
- **JSON**: en enkel måte å skrive data som tekst på, som `{"title": "Hi"}`. Terminalen bruker det til parametere og resultater.
- **Promise og await**: i Node gir et kall tilbake et Promise, som betyr «svaret kommer litt senere». Skriv `await` foran kallet for å vente på det.

## Veien videre

- [Kom i gang](getting-started.md): dine første skript i Python, Node og terminalen, steg for steg.
- [Eksempler](examples.md): de ferdige skriptene, hva hvert av dem gjør og hvordan du åpner dem.
- [Når noe går galt](troubleshooting.md): alle feil forklart med enkle ord, og hva du gjør.
- [Bruk med AI-assistenter](ai-assistants.md): la ChatGPT, Claude, Codex eller Cursor skrive Cove-skript for deg.
- [Konsepter](concepts.md): hvordan kall, tillatelser, bakgrunnskjøring og filer fungerer.
- [Kommer du fra Scriptable](from-scriptable.md): alle Scriptable-API-er og hva du bruker i Cove i stedet.
- [Kommer du fra Pythonista](from-pythonista.md): Pythonistas moduler i Cove, hva som fungerer og hva som ikke gjør det.
- [Apples Python-pakke (apple_fm_sdk)](apple-foundation-models.md): Apples offisielle pakke for modellen på enheten, innebygd i Cove: samtaler, strømming og verktøy, med samme kode som på Mac.
- [Referanse](reference/index.md): hver eneste metode, med bruk i Python, Node og terminal samt et eksempel.

For å åpne denne dokumentasjonen fra Cove, kjør **Cove SDK: Open Documentation** fra Hjelp-menyen eller fra kommandopaletten (den søkbare listen over alle kommandoene i Cove; ⇧⌘P på et tastatur). Da åpnes den på denne nettsiden på ditt språk. En engelsk kopi er innebygd i Cove for når du er uten nett.
