# Cove SDK

Få din iPhone eller iPad til at gøre ting med få linjers kode: en påmindelse hver morgen, en widget med en knap eller teksten i et billede. Cove SDK er indbygget i Cove. Du behøver ikke installere noget, det virker offline, og det fungerer på samme måde i Python, Node og terminalen.

## Det kan du lave

Hver af disse er en kort opskrift med hele scriptet, klar til at kopiere.

- **[En widget med en knap](guides/water-widget.md)**: Tæl glas vand fra din hjemmeskærm uden at åbne Cove.
- **[Din dag i én notifikation](guides/morning-agenda.md)**: Dagens begivenheder fra din kalender, hver morgen.
- **[Tekst fra et billede](guides/photo-ocr.md)**: Vælg et billede og kopiér teksten i det.
- **[Opsummer det, du har kopieret](guides/summarize-clipboard.md)**: Apples indbyggede AI på enheden, gratis og privat.
- **[Gem en webside](guides/save-web-page.md)**: Gem enhver artikel som ren Markdown.
- **[Safari og delingsarket](guides/safari-and-share.md)**: Kør brugerscripts i Safari og send sider, tekst eller billeder til Cove.
- **[Kør det fra Genveje eller Siri](guides/shortcuts.md)**: Send input ind og få et resultat tilbage.
- **[Hvor er jeg, og hvordan er vejret](guides/location-weather.md)**: Din adresse, vejrudsigten og kaffe i nærheden.
- **[Færdige eksempler](examples.md)**: Ligger allerede på din enhed. Åbn et og tryk på Kør.

## Dit første script

Det tager under et minut. Åbn Cove, opret en ny fil kaldet `hello.py` (eller `hello.mjs` til Node), og indsæt dette:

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

Tryk på ▶ (Kør) øverst til højre i editoren. Første gang spørger iOS, om Cove må sende notifikationer: tryk på Tillad. Der vises en notifikation, og din enhed siger hej.

Det er alt, et SDK-kald er: et navn, såsom `notify`, og et par værdier, såsom titlen. [Kom godt i gang](getting-started.md) går et skridt videre med et spørgsmål og et svar.

## Det kan den

- Notifikationer, widgets på hjemmeskærmen, Liveaktiviteter og Spotlight-søgning.
- Dine kalendere, påmindelser og kontakter, din lokalitet, kort, alarmer og timere, vejret og Sundhed.
- Billeder og kameraet, læsning af tekst og QR-koder, tale og lytning samt afspilning og optagelse af lyd.
- Udklipsholderen, Nøglering til adgangskoder og nøgler, filvælgeren og iCloud Drive.
- Advarsler, lister, datovælgere, filforhåndsvisninger og websider på skærmen.
- Genveje og Siri, links der kører dine scripts, samt Apples AI og oversættelse på enheden.

Alt kører på din enhed. Cove har ingen server imellem: din kalender, dine billeder og din lokalitet forlader aldrig din iPhone eller iPad, medmindre dit eget script sender dem et sted hen.

## Ord, du vil møde

- **Metode**: én ting, som SDK'et kan gøre, såsom `pim.calendar.getEvents` (læs kalenderbegivenheder). Den del før det sidste punktum er dens gruppe: `pim` for personlige data, `media` for billeder og lyd osv.
- **Parameter**: en værdi, du giver til en metode, såsom `title` på en notifikation.
- **Tilladelse**: iOS spørger dig én gang, før Cove må bruge din kalender, dine billeder, din lokalitet og andre private ting. Du kan ændre dit svar senere i Indstillinger › Apps › Cove.
- **JSON**: en enkel måde at skrive data som tekst på, såsom `{"title": "Hi"}`. Terminalen bruger det til parametre og resultater.
- **Promise og await**: i Node giver et kald et Promise tilbage, hvilket betyder "svaret kommer lidt senere". Skriv `await` foran kaldet for at vente på det.

## Her kan du gå videre

- [Kom godt i gang](getting-started.md): dine første scripts i Python, Node og terminalen, trin for trin.
- [Eksempler](examples.md): de færdige scripts, hvad hvert enkelt gør, og hvordan du åbner det.
- [Når noget går galt](troubleshooting.md): hver fejl i klart sprog, og hvad du skal gøre.
- [Brug med AI-assistenter](ai-assistants.md): lad ChatGPT, Claude, Codex eller Cursor skrive Cove-scripts for dig.
- [Koncepter](concepts.md): hvordan kald, tilladelser, baggrundskørsel og filer fungerer.
- [Hvis du kommer fra Scriptable](from-scriptable.md): alle Scriptable-API'er og hvad du skal bruge i Cove i stedet.
- [Hvis du kommer fra Pythonista](from-pythonista.md): Pythonistas moduler i Cove, hvad der virker og hvad der ikke gør.
- [Apples Python-pakke (apple_fm_sdk)](apple-foundation-models.md): Apples officielle pakke til modellen på enheden, indbygget i Cove: samtaler, streaming og værktøjer med den samme kode som på en Mac.
- [Reference](reference/index.md): hver metode, med brug i Python, Node og terminalen samt et eksempel.

For at åbne denne dokumentation fra Cove skal du køre **Cove SDK: Open Documentation** fra menuen Hjælp eller fra kommandopaletten (den søgbare liste over alle Coves kommandoer; ⇧⌘P på et tastatur). Den åbner dem på dette website på dit sprog. En engelsk kopi er indbygget i Cove til når du er offline.
