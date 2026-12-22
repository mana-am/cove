# Kom igång

Ditt första Cove SDK-skript tar bara några minuter: det skickar en notis och säger hej högt. Du behöver Cove och inget annat: modulen `cove` (den del av Cove som dina skript pratar med) är inbyggd, så det finns inget att installera.

## Python

Skapa en fil med namnet `hello.py` i valfri mapp som du har öppen i Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Tryck på ▶ (Kör) längst upp till höger i redigeraren, eller skriv `python3 hello.py` i Coves terminal. Första gången frågar iOS om Cove får skicka notiser: tryck på Tillåt. Sedan visas notisen och din enhet säger ”Hello from Cove”.

I Python väntar varje anrop tills det är klart och ger tillbaka resultatet. Namn använder understreck, och varje parameter (ett värde du skickar till anropet) är namngiven: `title="..."`.

### Cove Python och Linux Python

Cove innehåller två Python-miljöer, och modulen `cove` fungerar i båda:

- **Cove Python (`python3`, `pip`, knappen ▶ Kör, anteckningsböcker och Genvägar)**: Python 3.14 som körs nativt i appen. Det startar på millisekunder, fungerar offline med NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` och `apple_fm_sdk` redan inbyggda, och låter dig installera rena Python-paket med `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` eller `COVE_PYTHON_DISABLE=1`)**: hela Linux Python inuti Coves terminalmiljö. Använd det när ett paket kräver inbyggd C/Rust-kompilering eller Linux-systembibliotek, eller när du arbetar med filer utanför Coves mappar.

## JavaScript och TypeScript

Skapa en fil med namnet `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Tryck på ▶ (Kör), eller skriv `node hello.mjs` i terminalen. I Node returnerar varje anrop ett Promise: JavaScripts sätt att säga ”svaret kommer lite senare”. Skriv `await` före anropet för att vänta på det. Parametrarna är ett objekt, `{ title: '...' }`. Filändelsen `.mjs` låter dig använda `await` högst upp i filen. I en `.js`-fil använder du `const { notify } = require('cove')` inuti en `async`-funktion. Föredrar du TypeScript? Döp filen till `hello.ts`: Cove kör den som den är, och redigeraren känner till alla metoders typer.

## Terminalen

Alla program i Coves terminal kan använda SDK:n med `cove call`, så det fungerar även från Bash-, PHP-, Ruby- och Linux-program:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` tar metodens fullständiga namn och dess parametrar som JSON (data skriven som text, till exempel `{"text":"Hi"}`) och skriver ut resultatet som JSON. När det inte finns något resultat (`null`, till exempel efter Avbryt) skriver den ut ingenting. `cove methods` listar varje metod och om den kan användas just nu.

## Ställ en fråga

Dialogrutor fungerar på samma sätt. Det här skriptet frågar efter ditt namn och hälsar på dig:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

När du trycker på Avbryt returnerar anropet `None` i Python och `null` i Node. Det är inte ett fel.

## När något går fel

Ett anrop som inte fungerar genererar ett fel med en kod som talar om varför:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

De vanligaste koderna: `permission-denied` (du nekade en behörighet; ändra den i Inställningar › Appar › Cove) och `needs-foreground` (metoden visar något på skärmen, så Cove måste vara öppen). Varje kod, förklarad med enkla ord och vad du ska göra: [När något går fel](troubleshooting.md).

## Färdiga exempel att köra

Cove levereras med korta exempelskript för varje del av SDK:n. Välj **Arkiv › Öppna exempel** i Cove (eller tryck och håll på Coves symbol och välj **Exempel och kurser**), öppna mappen `cove-sdk`, öppna en fil och tryck på ▶. [Exempel](examples.md) listar dem alla, med vad varje exempel gör och vilken behörighet det kan be om.

- `hello_device.py`: skripten ovan i en fil: enhetsinformation, ett tryck som känns, en mening uppläst högt.
- `dialogs.py`: textfält, listor, datum, varningar och banderoller.
- `notifications.py`: en notis med knappar som kör skriptet igen när du trycker på den.
- `device_status.sh`: samma sak från bash, med `cove call` och `jq`.

Varje exempel hanterar funktioner som enheten saknar (en simulator har ingen kamera) med ett kort meddelande, så att du kan köra alla.

## Nästa steg

- Skapa en widget för hemskärmen: [Vattenwidget](guides/water-widget.md).
- Hämta dagens händelser varje morgon: [Morgonagenda](guides/morning-agenda.md).
- Kör ett skript från Genvägar eller Siri: [Genvägar](guides/shortcuts.md).
- Prata med Apples modell på enheten med Apples eget Python-paket, samma kod som på en Mac: [Apples Python-paket (apple_fm_sdk)](apple-foundation-models.md).
- Låt en AI-assistent skriva skript åt dig: kör **Cove SDK: Add Instructions for AI to This Project** från kommandopaletten, eller se [Använd med AI-assistenter](ai-assistants.md).
- Öppna den här dokumentationen från Cove: kör **Cove SDK: Open Documentation** från kommandopaletten eller menyn Hjälp. Den öppnas på webbplatsen på ditt språk, eller den engelska kopian som är inbyggd i Cove när du är offline.
- Se varje metod: [Referens](reference/index.md).
