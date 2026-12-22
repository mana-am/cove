# Pierwsze kroki

Napisanie pierwszego skryptu Cove SDK zajmuje kilka minut: wysyła on powiadomienie i wypowiada powitanie na głos. Potrzebujesz tylko Cove i niczego więcej: moduł `cove` (część Cove, z którą rozmawiają twoje skrypty) jest wbudowany, więc nie musisz niczego instalować.

## Python

Utwórz plik o nazwie `hello.py` w dowolnym folderze otwartym w Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Naciśnij ▶ (Uruchom) w prawym górnym rogu edytora lub wpisz `python3 hello.py` w terminalu Cove. Za pierwszym razem iOS zapyta, czy Cove może wysyłać powiadomienia: stuknij Pozwól. Następnie pojawi się powiadomienie, a urządzenie powie „Hello from Cove”.

W Pythonie każde wywołanie czeka na zakończenie i zwraca wynik. Nazwy używają podkreśleń, a każdy parametr (wartość przekazywana do wywołania) jest nazwany: `title="..."`.

### Cove Python i Linux Python

Cove zawiera dwa środowiska Pythona, a moduł `cove` działa w obu:

- **Cove Python (`python3`, `pip`, przycisk ▶ Uruchom, notatniki i Skróty)**: Python 3.14 działający natywnie wewnątrz aplikacji. Uruchamia się w milisekundach, działa offline z wbudowanymi bibliotekami NumPy, Pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` i `apple_fm_sdk`, a także pozwala instalować pakiety czystego Pythona za pomocą `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` lub `COVE_PYTHON_DISABLE=1`)**: pełny Linux Python w środowisku terminala Cove. Używaj go, gdy pakiet wymaga natywnej kompilacji C/Rust lub bibliotek systemowych Linux, albo gdy pracujesz z plikami poza folderami Cove.

## JavaScript i TypeScript

Utwórz plik o nazwie `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Naciśnij ▶ (Uruchom) lub wpisz `node hello.mjs` w terminalu. W Node każde wywołanie zwraca obiekt Promise: sposób JavaScriptu na powiedzenie „odpowiedź przyjdzie za chwilę”. Napisz `await` przed wywołaniem, aby na nie poczekać. Parametry to jeden obiekt, `{ title: '...' }`. Rozszerzenie `.mjs` pozwala używać `await` na najwyższym poziomie pliku. W pliku `.js` użyj `const { notify } = require('cove')` wewnątrz funkcji `async`. Wolisz TypeScript? Nazwij plik `hello.ts`: Cove uruchomi go bezpośrednio, a edytor zna typy każdej metody.

## Terminal

Każdy program w terminalu Cove może korzystać z SDK za pomocą `cove call`, więc działa ono również w Bashu, PHP, Ruby i programach dla systemu Linux:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` przyjmuje pełną nazwę metody oraz jej parametry jako JSON (dane zapisane jako tekst, np. `{"text":"Hi"}`) i wypisuje wynik w formacie JSON. Gdy nie ma wyniku (`null`, na przykład po stuknięciu Anuluj), nic nie wypisuje. `cove methods` wyświetla listę wszystkich metod oraz informację, czy można ich teraz użyć.

## Zadaj pytanie

Okna dialogowe działają w ten sam sposób. Ten skrypt pyta o twoje imię i wita się z tobą:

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

Gdy stukniesz Anuluj, wywołanie zwraca `None` w Pythonie i `null` w Node. Nie jest to błąd.

## Gdy coś pójdzie nie tak

Wywołanie, które się nie powiedzie, zgłasza błąd z kodem określającym przyczynę:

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

Najczęstsze kody: `permission-denied` (odmówiono uprawnienia; zmień to w Ustawienia › Aplikacje › Cove) oraz `needs-foreground` (metoda wyświetla coś na ekranie, więc aplikacja Cove musi być otwarta). Każdy kod opisany prostym językiem wraz z instrukcją działania: [Gdy coś pójdzie nie tak](troubleshooting.md).

## Gotowe przykłady

Cove zawiera krótkie przykładowe skrypty dla każdej części SDK. Wybierz **Plik › Otwórz przykłady** w Cove (lub dotknij i przytrzymaj ikonę Cove i wybierz **Przykłady i kursy**), otwórz folder `cove-sdk`, otwórz plik i naciśnij ▶. [Przykłady](examples.md) zawierają listę wszystkich z nich wraz z opisem działania i uprawnieniami, o które mogą poprosić.

- `hello_device.py`: powyższe skrypty w jednym pliku: informacje o urządzeniu, wyczuwalna wibracja, zdanie wypowiedziane na głos.
- `dialogs.py`: pola tekstowe, listy, daty, alerty i banery.
- `notifications.py`: powiadomienie z przyciskami, które po stuknięciu ponownie uruchamia skrypt.
- `device_status.sh`: to samo z poziomu powłoki bash, za pomocą `cove call` i `jq`.

Każdy przykład obsługuje funkcję, której urządzenie nie ma (symulator nie ma aparatu), wyświetlając krótki komunikat, dzięki czemu możesz uruchomić je wszystkie.

## Następne kroki

- Utwórz widżet na ekranie głównym: [Widżet wody](guides/water-widget.md).
- Pobieraj dzisiejsze wydarzenia każdego ranka: [Poranny plan dnia](guides/morning-agenda.md).
- Uruchamiaj skrypt ze Skrótów lub Siri: [Skróty](guides/shortcuts.md).
- Rozmawiaj z modelem Apple na urządzeniu za pomocą własnego pakietu Pythona firmy Apple, używając tego samego kodu co na Macu: [Pakiet Pythona firmy Apple (apple_fm_sdk)](apple-foundation-models.md).
- Pozwól asystentowi AI pisać skrypty za ciebie: uruchom **Cove SDK: Add Instructions for AI to This Project** z palety poleceń lub zobacz [Praca z asystentami AI](ai-assistants.md).
- Otwórz tę dokumentację z poziomu Cove: uruchom **Cove SDK: Open Documentation** z palety poleceń lub menu Pomoc. Otworzy ją na stronie internetowej w twoim języku lub wbudowaną angielską kopię w Cove, gdy jesteś offline.
- Zobacz każdą metodę: [Dokumentacja](reference/index.md).
