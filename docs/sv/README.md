# Cove SDK

Få din iPhone eller iPad att göra saker med några få rader kod: en påminnelse varje morgon, en widget med en knapp eller texten i ett foto. Cove SDK är inbyggt i Cove. Det finns inget att installera, det fungerar offline och det fungerar likadant i Python, Node och terminalen.

## Vad du kan skapa

Var och en av dessa är ett kort recept med hela skriptet, redo att kopieras.

- **[En widget med en knapp](guides/water-widget.md)**: Räkna glas vatten från hemskärmen, utan att öppna Cove.
- **[Din dag i en notis](guides/morning-agenda.md)**: Dagens händelser från din kalender, varje morgon.
- **[Text från ett foto](guides/photo-ocr.md)**: Välj ett foto och kopiera texten i det.
- **[Sammanfatta det du kopierat](guides/summarize-clipboard.md)**: Apples lokala AI på enheten, gratis och privat.
- **[Spara en webbsida](guides/save-web-page.md)**: Spara valfri artikel som ren Markdown.
- **[Safari och delningsbladet](guides/safari-and-share.md)**: Kör användarskript i Safari och skicka sidor, text eller foton till Cove.
- **[Kör från Genvägar eller Siri](guides/shortcuts.md)**: Skicka in indata och få ett resultat tillbaka.
- **[Var är jag, och hur är vädret](guides/location-weather.md)**: Din adress, väderprognosen och kaffe i närheten.
- **[Färdiga exempel](examples.md)**: Redan på din enhet. Öppna ett och tryck på Kör.

## Ditt första skript

Det här tar mindre än en minut. Öppna Cove, skapa en ny fil som heter `hello.py` (eller `hello.mjs` för Node) och klistra in detta:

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

Tryck på ▶ (Kör) längst upp till höger i redigeraren. Första gången frågar iOS om Cove får skicka notiser: tryck på Tillåt. En notis visas och din enhet säger hej.

Mer än så är ett SDK-anrop inte: ett namn, som `notify`, och några värden, som rubriken. [Kom igång](getting-started.md) tar det ett steg vidare, med en fråga och ett svar.

## Vad det kan göra

- Notiser, widgetar på hemskärmen, Liveaktiviteter och Spotlight-sökning.
- Dina kalendrar, påminnelser och kontakter, din plats, kartor, alarm och timers, vädret och Hälsa.
- Foton och kameran, läsa text och QR-koder, tala och lyssna, spela upp och spela in ljud.
- Urklipp, Nyckelring för lösenord och nycklar, filväljaren och iCloud Drive.
- Varningar, listor, datumväljare, förhandsvisning av filer och webbsidor på skärmen.
- Genvägar och Siri, länkar som kör dina skript samt Apples lokala AI och översättning på enheten.

Allt körs på din enhet. Cove har ingen server emellan: din kalender, dina foton och din plats lämnar aldrig din iPhone eller iPad om inte ditt eget skript skickar dem någonstans.

## Ord du kommer att stöta på

- **Metod**: en sak som SDK:t kan göra, som `pim.calendar.getEvents` (läsa kalenderhändelser). Delen före den sista punkten är dess grupp: `pim` för personuppgifter, `media` för foton och ljud, och så vidare.
- **Parameter**: ett värde som du ger en metod, som `title` för en notis.
- **Behörighet**: iOS frågar dig en gång innan Cove får använda din kalender, dina foton, din plats och andra privata uppgifter. Du kan ändra ditt svar senare i Inställningar › Appar › Cove.
- **JSON**: ett enkelt sätt att skriva data som text, som `{"title": "Hi"}`. Terminalen använder det för parametrar och resultat.
- **Promise och await**: i Node ger ett anrop tillbaka ett Promise, vilket betyder "svaret kommer lite senare". Skriv `await` före anropet för att vänta på det.

## Vart du kan gå härnäst

- [Kom igång](getting-started.md): dina första skript i Python, Node och terminalen, steg för steg.
- [Exempel](examples.md): de färdiga skripten, vad vart och ett gör och hur du öppnar det.
- [När något går fel](troubleshooting.md): varje fel förklarat med enkla ord och vad du ska göra.
- [Använd med AI-assistenter](ai-assistants.md): låt ChatGPT, Claude, Codex eller Cursor skriva Cove-skript åt dig.
- [Koncept](concepts.md): hur anrop, behörigheter, bakgrundskörning och filer fungerar.
- [Kommer från Scriptable](from-scriptable.md): varje Scriptable-API och vad du ska använda i Cove istället.
- [Kommer från Pythonista](from-pythonista.md): Pythonistas moduler i Cove, vad som fungerar och vad som inte gör det.
- [Apples Python-paket (apple_fm_sdk)](apple-foundation-models.md): Apples officiella paket för sin lokala modell på enheten, inbyggt i Cove: konversationer, strömning och verktyg, med samma kod som på en Mac.
- [Referens](reference/index.md): varje metod, med användning i Python, Node och terminalen samt ett exempel.

För att öppna den här dokumentationen från Cove, kör **Cove SDK: Open Documentation** från Hjälp-menyn eller från kommandopaletten (den sökbara listan över alla Coves kommandon; ⇧⌘P på ett tangentbord). Den öppnas på den här webbplatsen på ditt språk. En engelsk kopia är inbyggd i Cove när du är offline.
