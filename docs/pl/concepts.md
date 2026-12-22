# Podstawy

Na tej stronie dowiesz się, jak działa Cove SDK: jak przebiega wywołanie, co może pójść nie tak, jakie uprawnienia są potrzebne, co działa w tle i gdzie trafiają pliki. Przeczytaj ją raz — poradniki i dokumentacja metod opierają się na tych zasadach.

## Jak działa wywołanie

Każda metoda ma jedną pełną nazwę, na przykład `pim.calendar.getEvents`. Cove przechowuje jedną tabelę tych metod. Python, Node i terminal korzystają z tej samej tabeli, więc każda metoda zachowuje się wszędzie tak samo.

- **Python** (Cove Python: `python3` w terminalu Cove, przycisk Uruchom, notatniki, akcje w Skrótach): `import cove`. Wywołanie czeka na zakończenie i zwraca wynik. Nazwy używają podkreśleń (`cove.pim.calendar.get_events`), a wszystkie parametry są nazwane (`start_date="2026-12-15"`). Podczas oczekiwania na wywołanie inne wątki Pythona działają dalej.
- **Node** (Cove Node: `node` w terminalu Cove oraz przycisk Uruchom): `import { pim } from 'cove'` lub `const { pim } = require('cove')`. Wywołanie zwraca obiekt Promise. Nazwy używają zapisu camelCase, a parametry przekazuje się w jednym obiekcie (`{ startDate: '2026-12-15' }`).
- **Terminal**: `cove call <method> '<json>'` wypisuje wynik jako JSON gotowy dla `jq`; gdy wynik to null (anulowanie, brak wyników), nie wypisuje nic, co można sprawdzić przez `[ -z "$answer" ]`. Działa z dowolnego języka i dowolnego programu Linux. Zwraca kod wyjścia 0, gdy wywołanie się powiodło, 1 w razie błędu, 2 przy błędnej nazwie metody lub parametrach oraz 130 po naciśnięciu Ctrl+C. Dwa krótkie polecenia: `cove notify "Title" "Text"` i `cove methods`.

Parametry i wyniki to JSON, czyli prosty sposób zapisu danych jako tekst: napisy, liczby, wartości true i false, listy oraz obiekty. Daty mają format tekstowy ISO 8601, na przykład `2026-12-15` lub `2026-12-15T09:30` (czas lokalny bez strefy).

Najczęściej używane metody mają w Pythonie i Node krótkie nazwy: `cove.notify`, `cove.speak`, `cove.copy` i `cove.paste`.

Moduł `cove` jest dostarczany razem z Cove i zawsze pasuje do wersji aplikacji. Nie instaluj przez `pip install` ani `npm install` pakietu o nazwie `cove` — wbudowany moduł Cove i tak ma pierwszeństwo. Jeśli Twoja wersja Cove jest nowsza niż metoda, której potrzebujesz w module, wywołaj ją po nazwie: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` w Pythonie lub `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` w Node.

Moduł działa wyłącznie wewnątrz Cove na iPhonie i iPadzie (`python3`, `python3-linux` i `node` w Cove). Na komputerze lub w linuksowym `node-linux` zgłasza błąd `needs-app`. Inne programy Linux mogą używać `cove call`.

<a id="errors"></a>

## Błędy

Nieudane wywołanie zgłasza `cove.CoveError` w Pythonie i `CoveError` w Node. W terminalu `cove call` wypisuje `cove: <code>: <message>`. Błąd zawiera pole `code`, komunikat oraz `retryable`, które informuje, czy ponowienie próby później może zadziałać.

| Kod | Co się stało | Ponawialny |
| --- | --- | --- |
| `permission-denied` | Użytkownik nie wyraził zgody (uprawnienie systemowe lub dostęp z terminala). | nie |
| `needs-foreground` | Wymaga otwartego Cove na ekranie, a aplikacja jest w tle (przycisk widżetu, Skróty działające w tle). | tak |
| `capability-unavailable` | Urządzenie lub system tego nie obsługuje: brak aparatu, starszy iOS, wyłączone Apple Intelligence, brak sieci. | nie |
| `invalid-input` | Brakuje parametru, ma on zły typ lub niedozwoloną wartość. | nie |
| `busy` | Coś innego korzysta z tego zasobu w tej chwili. | tak |
| `timeout` | Wywołanie trwało dłużej, niż pozwala metoda. Cove je przerwało. | tak |
| `cancelled` | Program przerwał wywołanie: Ctrl+C albo program zakończył się wcześniej. | nie |
| `unknown-method` | W tej wersji Cove nie ma takiej metody. Zaktualizuj Cove lub sprawdź nazwę. | nie |
| `native-error` | iOS zgłosił błąd. Szczegóły znajdują się w komunikacie. | nie |
| `needs-app` | Moduł jest uruchamiany poza Cove. | nie |

Co zrobić w każdym z tych przypadków, wyjaśniamy prostym językiem tutaj: [Gdy coś pójdzie nie tak](troubleshooting.md).

Anulowanie przez użytkownika nie jest błędem. Gdy ktoś stuknie Anuluj w oknie dialogowym, zamknie okno wyboru lub arkusz udostępniania, wywołanie zwraca `None` w Pythonie i `null` w Node. Zawsze to sprawdzaj.

```python
import cove

try:
    photo = cove.media.photo_picker.pick_single()
    if photo is None:
        print("No photo chosen.")
except cove.CoveError as error:
    if error.code == "needs-foreground":
        print("Open Cove and run this again.")
    else:
        raise
```

## Anulowanie przez Ctrl+C

Naciśnij Ctrl+C w terminalu podczas oczekiwania na wywołanie, aby je anulować: otwarte okno dialogowe zamknie się, mowa ucichnie, a strona przestanie się ładować. W Pythonie otrzymasz standardowy wyjątek `KeyboardInterrupt`. Polecenie `cove call` zakończy się kodem 130. Gdy kończy się program w Node, jego niezakończone wywołania są anulowane.

Każda metoda ma również limit czasu. Po jego upływie Cove anuluje wywołanie i kończy się ono błędem `timeout`. Okna dialogowe i okna wyboru czekają do dziesięciu minut, a większość pozostałych wywołań — 30 sekund. Limity poszczególnych metod podano w dokumentacji.

## Uprawnienia

Metody odczytujące dane osobowe lub korzystające ze sprzętu wymagają przy pierwszym użyciu uprawnienia systemowego: Kalendarze, Przypomnienia, Kontakty, Położenie, Zdjęcia, Aparat, Mikrofon, Rozpoznawanie mowy, Powiadomienia, Ruch i sprawność, Bluetooth, Zdrowie oraz Alarmy. Dokumentacja wskazuje, jakiego uprawnienia wymaga każda metoda.

- Pierwsze wywołanie wyświetla monit systemowy. Wykonaj je, gdy Cove jest otwarte na ekranie, na przykład uruchamiając skrypt raz z edytora.
- Jeśli użytkownik odmówi, wywołania kończą się błędem `permission-denied`. Użytkownik może to zmienić w Ustawienia › Aplikacje › Cove.
- Niektóre obszary mają metodę służącą wyłącznie do zapytania o dostęp, na przykład `pim.calendar.requestAccess`. Nie musisz jej używać — każde wywołanie zapyta o dostęp, gdy będzie to potrzebne.

Skrypty w Cove są Twoje, więc Cove nie pyta ponownie przy każdym skrypcie. iOS podejmuje decyzję raz dla całej aplikacji Cove.

### Jednorazowa zgoda w terminalu

W terminalu Cove może działać dowolny program Linux, w tym zainstalowane przez Ciebie pakiety. Dlatego gdy program terminalowy (`cove call` lub program, który go wywołuje) po raz pierwszy odczytuje dany rodzaj danych osobowych, na przykład kalendarz lub położenie, Cove pyta: „Allow terminal programs to use calendar?”. Twoja odpowiedź jest zapamiętywana dla tego rodzaju danych.

- Programy w Cove Python i Cove Node (`python3`, `node`, przycisk Uruchom) nie wymagają tej zgody; dotyczy ona tylko innych programów terminalowych.
- Swoje odpowiedzi sprawdzisz poleceniem `cove call app.terminalAccess.list`. Wyczyścisz je przez `cove call app.terminalAccess.reset`, aby pytanie pojawiło się ponownie.
- Jeśli odmówiłeś, wywołanie kończy się błędem `permission-denied`. Wyświetlenie pytania wymaga Cove na ekranie; bez tego wywołanie kończy się błędem `needs-foreground`.

<a id="foreground-and-background"></a>

## Pierwszy plan i praca w tle

Niektóre metody wyświetlają coś na ekranie: okna dialogowe, listy, okna wyboru, arkusz udostępniania, aparat, podgląd plików. Inne wymagają Cove na ekranie z innych powodów, na przykład do pobrania bieżącego położenia. Działają one tylko wtedy, gdy Cove jest otwarte na ekranie.

Skrypty mogą też działać bez okna: z akcji Skrótów, która nie otwiera Cove, z przycisku na widżecie ekranu głównego lub ze skryptu odświeżającego widżet. Wtedy takie metody kończą się błędem `needs-foreground`. Wszystko inne działa: powiadomienia, kalendarz (po udzieleniu zgody), zapis do schowka, Pęk kluczy, pliki, strony internetowe w tle oraz widżety.

Sprawdź przed wywołaniem. `app.capabilities.get` zwraca dla każdej metody informację, czy można jej teraz użyć, a jeśli nie — dlaczego:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Powodem może być `device` (urządzenie nie ma tej funkcji), `os` (wymagany nowszy iOS), `needs-foreground` (Cove nie jest na ekranie) lub `entry` (ten sposób uruchomienia nie obsługuje tej metody). W terminalu tę samą listę wyświetla `cove methods`.

<a id="files-and-paths"></a>

## Pliki i ścieżki

Pliki tworzone przez SDK trafiają do `~/Cove SDK/<kind>`: katalogu Cove SDK w folderze domowym terminala (`~`), który w Linuksie istnieje zawsze, niezależnie od folderu otwartego w edytorze. Znajduje się on wewnątrz aplikacji, więc aplikacja Pliki go nie pokazuje: aby zachować plik, przenieś go do folderu Cove lub projektu albo pozwól użytkownikowi zapisać go przez `data.fileExport.save`. Przykładowo:

- `Photos`: wybrane zdjęcia lub najnowsze zdjęcia z biblioteki.
- `Camera`: zrobione zdjęcia i nagrane wideo.
- `Scans`: zeskanowane strony dokumentów.
- `Imports`: pliki wybrane w systemowym oknie wyboru plików.
- `Clipboard`: obrazy ze schowka.
- `Recordings`: nagrany dźwięk.

Zrzuty ekranu stron internetowych (`web.screenshot`) również dostają tam swój folder. Metody zwracają pełną ścieżkę każdego pliku. Ta sama ścieżka działa w Cove Python, Cove Node i terminalu, niezależnie od otwartego folderu. Przenieś lub usuń te pliki, gdy przestaną być potrzebne.

Gdy przekazujesz metodzie ścieżkę do pliku:

- Najbezpieczniejsze są pełne ścieżki: `os.path.abspath("notes.txt")` w Pythonie, `path.resolve('notes.txt')` w Node.
- Parametry oznaczone w dokumentacji typem `path` traktują ścieżkę względną jako względną wobec bieżącego folderu programu (dla `cove call` jest to bieżący folder terminala).
- Pozostałe parametry plikowe traktują ścieżkę względną jako względną wobec folderu Cove (Documents), na przykład `Scripts/water.py`. Tak samo działają skrypty wywoływane z przycisku widżetu, powiadomienia lub linku `cove://run`.
- Z poziomu terminala plik musi znajdować się w folderze otwartym przez Cove (na przykład we własnym folderze Cove lub otwartym projekcie), a nie wyłącznie wewnątrz Linuksa (jak `/tmp`). Działa też folder domowy `~`, w którym zapisywane są powyższe pliki.

## Skąd pochodzi uruchomienie

Twoje skrypty mogą zostać uruchomione spoza edytora: z linku, przycisku widżetu na ekranie głównym, stukniętego powiadomienia lub ze Skrótów. Skrypt sprawdza źródło uruchomienia w `cove.context` (Python) lub `context` (Node). Dane są odczytywane ze zmiennej środowiskowej `COVE_CONTEXT`, więc mogą z nich korzystać także programy w innych językach. Gdy uruchamiasz skrypt ręcznie, obiekt jest pusty.

| `source` | Uruchomione przez | Inne pola |
| --- | --- | --- |
| `link` | link `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | link `cove://x-callback-url/run?script=...` z innej aplikacji | `url`, `input` |
| `notification` | stuknięcie powiadomienia wysłanego z `run` | `notification`: `{ id, action }` |
| `widget` | przycisk widżetu lub jego skrypt odświeżający | `widget`, `action` (`button` lub `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Linki:

- `cove://run?script=Scripts/report.py&arg=today` uruchamia skrypt w nowym terminalu, dzięki czemu widzisz jego wyjście. Powtórz `arg`, aby przekazać kolejne argumenty; trafiają one do `sys.argv[1:]` lub `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` uruchamia skrypt bez okna i otwiera `x-success` z `result=<output>` (lub `x-error` z `errorMessage=`, gdy się nie powiedzie). Mogą z tego korzystać aplikacje obsługujące x-callback-url.
- Gdy link wskazuje skrypt po raz pierwszy, Cove pyta, czy go uruchomić. Opcja „Always Allow” zapamiętuje ten skrypt.

Ze Skrótów akcje Cove — Run Shell Command, Run Python Code oraz Run Python Script — uruchamiają skrypt bez otwierania Cove. Skrypt odczytuje dane wejściowe skrótu przez `shortcuts.getInput` i ustawia wynik akcji przez `shortcuts.setOutput`. Zobacz [poradnik Skrótów](guides/shortcuts.md).

## Sprawdzanie, co działa

- Polecenie `cove methods` w terminalu wypisuje wszystkie metody wraz z informacją, czy można ich teraz użyć.
- `app.capabilities.get` daje ten sam wynik w skrypcie, wraz z wersją SDK i wersją systemu.
- Każdy wpis w dokumentacji metod podaje, gdzie metoda działa, jakich uprawnień wymaga, jaki ma limit czasu oraz w której wersji Cove została dodana.

Dla osób pracujących nad samym Cove: SDK zawiera autotest w `sdk/tests` w kodzie źródłowym Cove. Uruchamia on w symulatorze każdą metodę dostępną w Pythonie, Node i terminalu oraz wypisuje testy, które może wykonać tylko człowiek.
