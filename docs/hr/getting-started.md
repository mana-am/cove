# Početak rada

Za vašu prvu Cove SDK skriptu potrebno je tek nekoliko minuta: ona šalje obavijest i naglas izgovara pozdrav. Ne treba vam ništa osim aplikacije Cove: modul `cove` (dio aplikacije Cove s kojim vaše skripte komuniciraju) već je ugrađen, pa ne morate ništa instalirati.

## Python

Izradite datoteku pod nazivom `hello.py` u bilo kojoj mapi otvorenoj u aplikaciji Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Pritisnite ▶ (Run) u gornjem desnom kutu uređivača ili upišite `python3 hello.py` u Cove terminal. Prvi put će vas iOS pitati smije li Cove slati obavijesti: dodirnite Dopusti. Zatim će se pojaviti obavijest, a vaš će uređaj izgovoriti "Hello from Cove".

U Pythonu svaki poziv čeka dok ne završi i vraća rezultat. Nazivi koriste podvlake, a svaki parametar (vrijednost koju prosljeđujete pozivu) ima svoj naziv: `title="..."`.

### Cove Python i Linux Python

Cove uključuje dva Python okruženja, a modul `cove` radi u oba:

- **Cove Python (`python3`, `pip`, gumb ▶ Run, bilježnice i Prečaci)**: Python 3.14 koji se izvodi nativno unutar aplikacije. Pokreće se u milisekundama, radi izvan mreže s već ugrađenim paketima NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` i `apple_fm_sdk`, te vam omogućuje instalaciju čistih Python paketa naredbom `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` ili `COVE_PYTHON_DISABLE=1`)**: potpuni Linux Python unutar Cove terminalskog okruženja. Koristite ga kada paket zahtijeva nativno C/Rust prevođenje ili Linux sistemske biblioteke, ili kada radite s datotekama izvan Cove mapa.

## JavaScript i TypeScript

Izradite datoteku pod nazivom `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Pritisnite ▶ (Run) ili upišite `node hello.mjs` u terminal. U Nodeu svaki poziv vraća Promise: to je JavaScriptov način da kaže „odgovor stiže malo kasnije”. Napišite `await` ispred poziva kako biste ga pričekali. Parametri su jedan objekt, `{ title: '...' }`. Nastavak `.mjs` omogućuje vam korištenje `await` na vrhu datoteke. U datoteci `.js` koristite `const { notify } = require('cove')` unutar `async` funkcije. Više volite TypeScript? Nazovite datoteku `hello.ts`: Cove je pokreće takvu kakva jest, a uređivač poznaje tipove svake metode.

## Terminal

Svaki program u Cove terminalu može koristiti SDK putem `cove call`, pa to radi i iz Bash, PHP, Ruby i Linux programa:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` prima puni naziv metode i njezine parametre kao JSON (podatke zapisane kao tekst, poput `{"text":"Hi"}`) te ispisuje rezultat kao JSON. Kada nema rezultata (`null`, primjerice nakon Odustani), ne ispisuje ništa. `cove methods` ispisuje svaku metodu i navodi može li se trenutno koristiti.

## Postavljanje pitanja

Dijalozi rade na isti način. Ova skripta traži vaše ime i pozdravlja vas:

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

Kada dodirnete Odustani, poziv vraća `None` u Pythonu i `null` u Nodeu. To nije pogreška.

## Kada nešto pođe po zlu

Poziv koji ne uspije podiže pogrešku s kodom koji objašnjava razlog:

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

Najčešći kodovi: `permission-denied` (odbili ste dopuštenje; promijenite to u Postavke › Aplikacije › Cove) i `needs-foreground` (metoda prikazuje nešto na zaslonu, pa Cove mora biti otvoren). Svaki kod, jednostavnim riječima i s uputama što učiniti: [Kada nešto pođe po zlu](troubleshooting.md).

## Primjeri spremni za pokretanje

Cove dolazi s kratkim oglednim skriptama za svaki dio SDK-a. Odaberite **File › Open Examples** u aplikaciji Cove (ili dodirnite i zadržite ikonu aplikacije Cove te odaberite **Examples & Courses**), otvorite mapu `cove-sdk`, otvorite datoteku i pritisnite ▶. [Primjeri](examples.md) sadrže popis svih primjera, s opisom što svaki radi i koje dopuštenje može zatražiti.

- `hello_device.py`: gornje skripte u jednoj datoteci: informacije o uređaju, dodir koji možete osjetiti, rečenica izgovorena naglas.
- `dialogs.py`: tekstualna polja, popisi, datumi, upozorenja i natpisi.
- `notifications.py`: obavijest s gumbima koja ponovno pokreće skriptu kada je dodirnete.
- `device_status.sh`: isto to iz basha, uz `cove call` i `jq`.

Svaki primjer obrađuje značajku koju uređaj nema (simulator nema kameru) kratkom porukom, pa ih sve možete pokrenuti.

## Sljedeći koraci

- Izradite widget za početni zaslon: [Widget za vodu](guides/water-widget.md).
- Primajte današnje događaje svako jutro: [Jutarnji raspored](guides/morning-agenda.md).
- Pokrenite skriptu iz aplikacije Prečaci ili putem Siri: [Prečaci](guides/shortcuts.md).
- Razgovarajte s Appleovim modelom na uređaju pomoću Appleovog vlastitog Python paketa, istim kodom kao na Macu: [Appleov Python paket (apple_fm_sdk)](apple-foundation-models.md).
- Neka vam AI pomoćnik piše skripte: pokrenite **Cove SDK: Add Instructions for AI to This Project** iz palete naredbi ili pogledajte [Korištenje s AI pomoćnicima](ai-assistants.md).
- Otvorite ovu dokumentaciju iz aplikacije Cove: pokrenite **Cove SDK: Open Documentation** iz palete naredbi ili izbornika Help. Otvara je na web-mjestu na vašem jeziku ili englesku kopiju ugrađenu u Cove kada ste izvan mreže.
- Pogledajte svaku metodu: [Referenca](reference/index.md).
