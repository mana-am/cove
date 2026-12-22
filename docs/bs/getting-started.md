# Početak rada

Vaša prva Cove SDK skripta traje samo nekoliko minuta: šalje obavijest i naglas kaže zdravo. Treba vam samo Cove i ništa više: modul `cove` (dio Covea s kojim vaše skripte komuniciraju) ugrađen je u aplikaciju, tako da ništa ne morate instalirati.

## Python

Napravite datoteku pod nazivom `hello.py` u bilo kojoj mapi koju imate otvorenu u Coveu:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Pritisnite ▶ (Pokreni) u gornjem desnom uglu uređivača ili upišite `python3 hello.py` u Coveovom terminalu. Prvi put će vas iOS pitati smije li Cove slati obavijesti: dodirnite Dozvoli. Zatim se pojavljuje obavijest, a vaš uređaj izgovara "Hello from Cove".

U Pythonu svaki poziv čeka dok se ne završi i vraća rezultat. Imena koriste donje crte, a svaki parametar (vrijednost koju dajete pozivu) ima svoje ime: `title="..."`.

### Cove Python i Linux Python

Cove uključuje dva Python okruženja, a modul `cove` radi u oba:

- **Cove Python (`python3`, `pip`, dugme ▶ Pokreni, bilježnice i Prečice)**: Python 3.14 koji radi nativno unutar aplikacije. Pokreće se u milisekundama, radi offline s već ugrađenim paketima NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` i `apple_fm_sdk`, te vam omogućava instaliranje čisto Python paketa pomoću `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` ili `COVE_PYTHON_DISABLE=1`)**: puni Linux Python unutar Coveovog terminalskog okruženja. Koristite ga kada paket zahtijeva nativnu C/Rust kompilaciju ili Linux sistemske biblioteke, ili kada radite s datotekama izvan Coveovih mapa.

## JavaScript i TypeScript

Napravite datoteku pod nazivom `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Pritisnite ▶ (Pokreni) ili upišite `node hello.mjs` u terminalu. U Nodeu svaki poziv vraća Promise: to je JavaScriptov način da kaže "odgovor stiže malo kasnije". Napišite `await` ispred poziva da ga sačekate. Parametri su jedan objekat, `{ title: '...' }`. Nastavak `.mjs` vam omogućava korištenje `await` na vrhu datoteke. U `.js` datoteci koristite `const { notify } = require('cove')` unutar `async` funkcije. Više volite TypeScript? Nazovite datoteku `hello.ts`: Cove je pokreće takvu kakva jeste, a uređivač poznaje tipove svake metode.

## Terminal

Svaki program u Coveovom terminalu može koristiti SDK pomoću `cove call`, pa to radi i iz Bash, PHP, Ruby i Linux programa:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` uzima puno ime metode i njene parametre kao JSON (podatke zapisane kao tekst, poput `{"text":"Hi"}`) i ispisuje rezultat kao JSON. Kada nema rezultata (`null`, na primjer nakon Otkaži), ne ispisuje ništa. `cove methods` navodi svaku metodu i može li se trenutno koristiti.

## Postavite pitanje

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

Kada dodirnete Otkaži, poziv vraća `None` u Pythonu i `null` u Nodeu. To nije greška.

## Kada nešto pođe po zlu

Poziv koji ne uspije izbacuje grešku s kodom koji objašnjava zašto:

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

Najčešći kodovi: `permission-denied` (odbili ste dozvolu; promijenite je u Postavke › Aplikacije › Cove) i `needs-foreground` (metoda prikazuje nešto na ekranu, pa Cove mora biti otvoren). Svaki kod, jednostavnim riječima i s uputama šta uraditi: [Kada nešto pođe po zlu](troubleshooting.md).

## Primjeri spremni za pokretanje

Cove dolazi s kratkim primjerima skripti za svaki dio SDK-a. Odaberite **Datoteka › Otvori primjere** u Coveu (ili dodirnite i zadržite ikonu Covea i odaberite **Primjeri i kursevi**), otvorite mapu `cove-sdk`, otvorite datoteku i pritisnite ▶. [Primjeri](examples.md) ih sve navode, uz objašnjenje šta svaki radi i koju dozvolu može zatražiti.

- `hello_device.py`: gornje skripte u jednoj datoteci: informacije o uređaju, dodir koji možete osjetiti, rečenica izgovorena naglas.
- `dialogs.py`: tekstualna polja, liste, datumi, upozorenja i baneri.
- `notifications.py`: obavijest s dugmadima koja ponovo pokreće skriptu kada je dodirnete.
- `device_status.sh`: isto to iz basha, s `cove call` i `jq`.

Svaki primjer obrađuje funkciju koju uređaj nema (simulator nema kameru) kratkom porukom, tako da ih sve možete pokrenuti.

## Sljedeći koraci

- Napravite widget za početni ekran: [Widget za vodu](guides/water-widget.md).
- Dobijajte današnje događaje svako jutro: [Jutarnji raspored](guides/morning-agenda.md).
- Pokrenite skriptu iz Prečica ili Siri: [Prečice](guides/shortcuts.md).
- Razgovarajte s Appleovim modelom na uređaju pomoću Appleovog vlastitog Python paketa, istim kodom kao na Macu: [Appleov Python paket (apple_fm_sdk)](apple-foundation-models.md).
- Pustite AI asistenta da piše skripte za vas: pokrenite **Cove SDK: Add Instructions for AI to This Project** iz Palete naredbi ili pogledajte [Korištenje s AI asistentima](ai-assistants.md).
- Otvorite ovu dokumentaciju iz Covea: pokrenite **Cove SDK: Open Documentation** iz Palete naredbi ili menija Pomoć. Otvara ih na web stranici na vašem jeziku, ili englesku kopiju ugrađenu u Cove kada ste offline.
- Pogledajte svaku metodu: [Referenca](reference/index.md).
