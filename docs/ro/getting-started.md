# Primii pași

Primul tău script Cove SDK durează doar câteva minute: trimite o notificare și spune salut cu voce tare. Ai nevoie doar de Cove și de nimic altceva: modulul `cove` (partea din Cove cu care comunică scripturile tale) este integrat, așa că nu trebuie să instalezi nimic.

## Python

Creează un fișier numit `hello.py` în orice dosar deschis în Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Apasă ▶ (Run) în dreapta sus a editorului sau tastează `python3 hello.py` în terminalul Cove. Prima dată, iOS te întreabă dacă Cove are voie să trimită notificări: apasă Permite. Apoi apare notificarea, iar dispozitivul tău rostește „Hello from Cove”.

În Python fiecare apel așteaptă până se termină și returnează rezultatul. Numele folosesc caractere de subliniere, iar fiecare parametru (o valoare pe care o transmiți apelului) este numit: `title="..."`.

### Cove Python și Linux Python

Cove include două medii Python, iar modulul `cove` funcționează în ambele:

- **Cove Python (`python3`, `pip`, butonul ▶ Run, notebook-uri și Scurtături)**: Python 3.14 care rulează nativ în interiorul aplicației. Pornește în milisecunde, funcționează offline cu NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` și `apple_fm_sdk` deja integrate și îți permite să instalezi pachete pure Python cu `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` sau `COVE_PYTHON_DISABLE=1`)**: mediul complet Linux Python din terminalul Cove. Folosește-l când un pachet necesită compilare nativă C/Rust sau biblioteci de sistem Linux, ori când lucrezi cu fișiere din afara dosarelor Cove.

## JavaScript și TypeScript

Creează un fișier numit `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Apasă ▶ (Run) sau tastează `node hello.mjs` în terminal. În Node fiecare apel returnează un Promise: modul prin care JavaScript spune „răspunsul vine puțin mai târziu”. Scrie `await` în fața apelului pentru a-l aștepta. Parametrii formează un singur obiect, `{ title: '...' }`. Extensia `.mjs` îți permite să folosești `await` la începutul fișierului. Într-un fișier `.js`, folosește `const { notify } = require('cove')` în interiorul unei funcții `async`. Preferi TypeScript? Numește fișierul `hello.ts`: Cove îl rulează ca atare, iar editorul cunoaște tipurile fiecărei metode.

## Terminalul

Orice program din terminalul Cove poate folosi SDK-ul cu `cove call`, așa că funcționează și din Bash, PHP, Ruby și programe Linux:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` primește numele complet al metodei și parametrii acesteia ca JSON (date scrise ca text, cum ar fi `{"text":"Hi"}`) și afișează rezultatul ca JSON. Când nu există rezultat (`null`, de exemplu după Anulează), nu afișează nimic. `cove methods` listează fiecare metodă și dacă poate fi folosită în acel moment.

## Pune o întrebare

Dialogurile funcționează la fel. Acest script îți cere numele și te salută:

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

Când apeși Anulează, apelul returnează `None` în Python și `null` în Node. Aceasta nu este o eroare.

## Când ceva nu merge bine

Un apel care nu funcționează generează o eroare cu un cod care explică motivul:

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

Cele mai frecvente coduri: `permission-denied` (ai refuzat o permisiune; o poți schimba în Configurări › Aplicații › Cove) și `needs-foreground` (metoda afișează ceva pe ecran, deci Cove trebuie să fie deschis). Fiecare cod, explicat simplu și cu ce trebuie să faci: [Când ceva nu merge bine](troubleshooting.md).

## Exemple gata de rulat

Cove vine cu scripturi scurte de exemplu pentru fiecare parte a SDK-ului. Alege **File › Open Examples** în Cove (sau apasă lung pe pictograma Cove și alege **Examples & Courses**), deschide dosarul `cove-sdk`, deschide un fișier și apasă ▶. [Exemple](examples.md) le listează pe toate, cu ce face fiecare și ce permisiuni ar putea cere.

- `hello_device.py`: scripturile de mai sus într-un singur fișier: informații despre dispozitiv, o vibrație pe care o poți simți, o propoziție rostită cu voce tare.
- `dialogs.py`: câmpuri de text, liste, date calendaristice, alerte și bannere.
- `notifications.py`: o notificare cu butoane care rulează din nou scriptul când o atingi.
- `device_status.sh`: același lucru din bash, cu `cove call` și `jq`.

Fiecare exemplu gestionează printr-un mesaj scurt o funcție pe care dispozitivul nu o are (un simulator nu are cameră), astfel încât le poți rula pe toate.

## Pașii următori

- Creează un widget pentru ecranul principal: [Widget pentru apă](guides/water-widget.md).
- Primește evenimentele de azi în fiecare dimineață: [Agenda de dimineață](guides/morning-agenda.md).
- Rulează un script din Scurtături sau Siri: [Scurtături](guides/shortcuts.md).
- Vorbește cu modelul Apple de pe dispozitiv folosind propriul pachet Python al Apple, același cod ca pe Mac: [Pachetul Python de la Apple (apple_fm_sdk)](apple-foundation-models.md).
- Lasă un asistent AI să scrie scripturi pentru tine: rulează **Cove SDK: Add Instructions for AI to This Project** din Command Palette sau vezi [Utilizarea cu asistenți AI](ai-assistants.md).
- Deschide această documentație din Cove: rulează **Cove SDK: Open Documentation** din Command Palette sau din meniul Help. O va deschide pe site în limba ta sau copia în engleză integrată în Cove când ești offline.
- Vezi fiecare metodă: [Referință](reference/index.md).
