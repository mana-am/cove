# Uruchamianie skryptów ze Skrótów i linków

Czynności Cove w aplikacji Skróty uruchamiają skrypty Python, Node i powłoki bez otwierania Cove. `shortcuts.getInput` i `shortcuts.setOutput` przekazują tekst do skryptu i z powrotem, `shortcuts.run` wywołuje skrót ze skryptu, a linki `cove://run` pozwalają uruchomić skrypt z dowolnego miejsca.

## Czynności Cove w aplikacji Skróty

| Czynność | Co robi |
| --- | --- |
| **Uruchom kod Python** | Wykonuje wpisany kod w Cove Python bez otwierania Cove. Argumenty trafiają do `sys.argv[1:]`. Zwraca tekst wypisany przez kod. |
| **Uruchom skrypt Python** | Uruchamia plik `.py` z folderu Cove, np. `Scripts/report.py`, bez otwierania Cove. Argumenty trafiają do `sys.argv[1:]`. |
| **Uruchom polecenie powłoki** | Wykonuje polecenie w środowisku Linux Cove, w folderze Cove, bez otwierania aplikacji. Dane wejściowe trafiają na standardowe wejście. Ta czynność obsługuje m.in. Node (`node Scripts/tool.mjs`) i Bash. |
| **Uruchom polecenie w Cove** | Otwiera Cove i wykonuje polecenie w nowym terminalu, gdzie widać jego wynik. |

Wszystkie czynności działają w automatyzacjach osobistych i z Siri. W pierwszych trzech możesz włączyć opcję „Zatrzymaj w razie błędu”, aby skrót się zatrzymał, gdy skrypt zakończy się błędem.

## Dane wejściowe i wynik

`shortcuts.getInput()` zwraca tekst przekazany w danym uruchomieniu przez pole „Dane wejściowe” czynności **Uruchom polecenie powłoki**. Jeśli skrypt uruchomiono poza aplikacją Skróty, metoda zwraca `None` (w Node `null`). W czynnościach Python przekaż tekst w polu „Argumenty” i odczytaj `sys.argv`.

`shortcuts.setOutput` pozwala ustawić dokładny wynik czynności. Domyślnie wynikiem jest cały tekst wypisany przez skrypt. Tekst jest zwracany w oryginalnej postaci, a listy i obiekty jako tekst JSON. Metoda zwraca false, jeśli skrypt uruchomiono poza aplikacją Skróty.

W czynności **Uruchom polecenie powłoki** ustaw polecenie `python3 Scripts/words.py` i przekaż dowolny tekst jako dane wejściowe.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Skrót otrzyma `{"words": 12, "characters": 64}`. Aby odczytać wartości, użyj czynności „Pobierz słownik z danych wejściowych”.

Wersja w Node używa polecenia `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

W Bash użyj poleceń terminala.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Co działa bez okna

Powyższe czynności, przyciski widżetów i linki x-callback-url uruchamiają skrypt bez otwierania Cove. Obowiązują wtedy następujące zasady.

- Bez okna działają powiadomienia, kalendarz, przypomnienia, kontakty, pliki, Pęk kluczy, iCloud, `web.evaluate`, model na urządzeniu i widżety.
- Metody wymagające Cove na ekranie kończą się błędem `needs-foreground`. Dotyczy to `ui.*`, okien wyboru, aparatu, arkusza udostępniania, odczytu schowka, bieżącej lokalizacji, efektów haptycznych i `shortcuts.run`.
- Cove pyta o zgodę tylko wtedy, gdy jest otwarte na ekranie. Przed skonfigurowaniem automatyzacji uruchom skrypt raz w Cove i odpowiedz na pytania.
- Aplikacje działające w tle mają do dyspozycji mniej pamięci. System może zatrzymać skrypty korzystające z dużych tablic NumPy lub tabel Pandas. Do takich skryptów użyj czynności **Uruchom polecenie w Cove**.

Możesz sprawdzić dostępność przed wywołaniem. `cove.app.capabilities.get()["methods"]["ui.alert"]` zwraca `{"available": false, "reason": "needs-foreground"}`, gdy skrypt działa bez okna.

## Uruchom skrót ze skryptu

`shortcuts.run` otwiera aplikację Skróty, uruchamia skrót o podanej dokładnej nazwie, wraca do Cove i zwraca wynik skrótu jako tekst. Cove musi być otwarte na ekranie.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Metoda zwraca `None` (`null`), gdy skrót nie zwrócił wyniku lub został zatrzymany. Jeśli aplikacja Skróty nie wróci do Cove, po `timeout` sekundach (domyślnie 300) pojawi się błąd `timeout`. `shortcuts.open(name="Log Water")` tylko wyświetla skrót.

## Uruchom skrypt z linku

Dowolna aplikacja, strona internetowa lub skrót z czynnością „Otwórz adresy URL” może uruchomić skrypt z folderu Cove.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` to ścieżka bezwzględna lub względna wobec folderu Cove. Obsługiwane są skrypty Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby i powłoki.
- Każde `arg` staje się osobnym argumentem (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` przekazuje tekst dostępny dla skryptu w `cove.context["input"]`.
- Cove otwiera się i uruchamia skrypt w nowym terminalu. Za pierwszym razem wyświetla opcje „Uruchom”, „Zawsze zezwalaj” i „Anuluj”. Każda strona może otworzyć taki link, więc zezwalaj na uruchamianie w ten sposób tylko zaufanych skryptów.

Aby uruchomić skrypt bez otwierania terminala i odebrać wynik, użyj formatu x-callback-url.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Gdy skrypt kończy się kodem 0, Cove otwiera `x-success` z `result=<what it printed>`. W przeciwnym razie otwiera `x-error` z `errorMessage` i `errorCode`.

## Jak skrypt został uruchomiony

`cove.context` (Python) i `context` (Node) wskazują, jak uruchomiono skrypt. Mają wartość `{}` przy uruchamianiu ręcznym oraz przy czynnościach aplikacji Skróty (w tym przypadku użyj `shortcuts.getInput()`).

| `source` | Co uruchomiło skrypt | Dodatkowe dane w kontekście |
| --- | --- | --- |
| `link` | Link `cove://run` | `url`, `input` |
| `x-callback-url` | Link `cove://x-callback-url/run` | `url`, `input` |
| `notification` | Stuknięcie powiadomienia wysłanego z `run` | `notification` zawiera `{id, action}` (`open` lub identyfikator przycisku) |
| `widget` | Przycisk lub skrypt odświeżania widżetu | `widget` (identyfikator widżetu), `action` (`button` lub `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

Kontekst jest dostępny jako JSON w zmiennej środowiskowej `COVE_CONTEXT`. Mogą go więc odczytać skrypty powłoki i skrypty w innych językach.

## Co może pójść nie tak

- Jeśli czynność nic nie zwraca, skrypt niczego nie wypisał ani nie wywołał `setOutput`. Sprawdź „Ostatnie uruchomienia” w Cove. Ta lista jest też dostępna jako widżet.
- `needs-foreground` — skrypt użył metody wymagającej otwarcia Cove na ekranie. Zobacz listę powyżej.
- `permission-denied` — odmówiono dostępu. Włącz odpowiednie uprawnienie w Ustawieniach › Aplikacje › Cove.
- Jeśli link nie działa, ścieżka `script` nie istnieje w folderze Cove lub stuknięto „Anuluj”.

## Co dalej

- Gotowe skrypty znajdziesz w folderze `cove-sdk` w przykładach Cove. `shortcuts_io.sh` pokazuje przekazywanie danych i odbieranie wyniku w czynności „Uruchom polecenie powłoki”. `run_from_link.py` pokazuje uruchamianie z linku `cove://run` i z wyniku Spotlight oraz dane dostępne w `cove.context`.
- [Plan dnia w jednym porannym powiadomieniu](morning-agenda.md) pokazuje automatyzację uruchamianą co rano.
- [Zapisz stronę jako Markdown](save-web-page.md) pokazuje skrót wywoływany z menu udostępniania w Safari.
- W [Podstawach](../concepts.md) znajdziesz szczegóły dotyczące uprawnień, pracy w tle i błędów.
