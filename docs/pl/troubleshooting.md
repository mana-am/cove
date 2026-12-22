# Gdy coś pójdzie nie tak

Znajdź poniżej komunikat, który się pojawił. Każda sekcja wyjaśnia prostymi słowami, co on oznacza i co z tym zrobić.

## Przegląd błędów

Gdy wywołanie nie zadziała, skrypt zatrzymuje się z błędem oznaczonym krótkim kodem. Python i Node wyświetlają `CoveError`, a terminal wypisuje `cove: <code>: <message>`.

| Kod | Co oznacza | Co zrobić |
| --- | --- | --- |
| `permission-denied` | Ty (lub osoba używająca skryptu) nie wyraziła zgody na uprawnienie. | Włącz je w Ustawienia › Aplikacje › Cove. [Więcej](#permission-denied) |
| `needs-foreground` | Metoda wyświetla coś na ekranie, ale aplikacja Cove nie jest otwarta. | Otwórz Cove i uruchom ją tam. [Więcej](#needs-foreground) |
| `capability-unavailable` | To urządzenie lub wersja systemu iOS nie obsługuje tej funkcji. | Sprawdź za pomocą `cove methods`. [Więcej](#capability-unavailable) |
| `timeout` | Trwało to zbyt długo, więc Cove zatrzymało operację. | Spróbuj ponownie lub daj jej więcej czasu. [Więcej](#timeout) |
| `invalid-input` | Podana wartość jest niekompletna, błędnie zapisana lub ma zły typ. | Porównaj ze stroną metody w dokumentacji. [Więcej](#invalid-input) |
| `busy` | Coś innego korzysta z tej funkcji w tej chwili. | Poczekaj chwilę i spróbuj ponownie. |
| `cancelled` | Program zatrzymał wywołanie: Ctrl+C lub zakończył się wcześniej. | W Node używaj `await` przy każdym wywołaniu. |
| `unknown-method` | Ta wersja Cove nie ma takiej metody. | Sprawdź pisownię lub zaktualizuj Cove. |
| `native-error` | System iOS zgłosił problem. | Przeczytaj komunikat: zawiera informację z systemu iOS. |
| `needs-app` | Skrypt działa poza aplikacją Cove. | Uruchom go w Cove. [Więcej](#needs-app) |

Stuknięcie Anuluj w oknie dialogowym lub selektorze nie jest błędem. Wywołanie zwraca `None` w Pythonie i `null` w Node, więc sprawdź tę wartość.

<a id="permission-denied"></a>

## `permission-denied`: brak zgody

System iOS pyta raz, zanim Cove będzie mogło uzyskać dostęp do prywatnych danych: kalendarzy, przypomnień, kontaktów, zdjęć, lokalizacji, aparatu, mikrofonu itp. Jeśli stukniesz Nie zezwalaj, każde kolejne wywołanie zakończy się błędem `permission-denied`, a iOS nie zapyta ponownie.

Aby to naprawić, otwórz aplikację Ustawienia, przejdź do **Aplikacje › Cove** i włącz odpowiednie uprawnienie. Następnie uruchom skrypt ponownie.

> Pytanie o uprawnienie pojawia się tylko wtedy, gdy aplikacja Cove jest otwarta na ekranie. Uruchom nowy skrypt raz w Cove i odpowiedz na pytania, zanim zaczniesz go wywoływać z widżetu lub ze Skrótów.

<a id="terminal-approval"></a>

## Terminal pyta „Allow terminal programs to use …?”

W terminalu Cove można uruchomić dowolny program Linux, w tym programy zainstalowane przez Ciebie. Dlatego gdy program terminalowy po raz pierwszy odczytuje dany rodzaj prywatnych danych za pomocą `cove call`, na przykład kalendarz, Cove pyta Cię o zgodę raz. Twoja odpowiedź jest zapamiętywana dla tego rodzaju danych.

- Skrypty w Pythonie i Node w Cove (`python3`, `node`, przycisk Uruchom) nie wyświetlają tego pytania. Dotyczy ono tylko innych programów terminalowych.
- Sprawdź swoje odpowiedzi: `cove call app.terminalAccess.list`.
- Zmień zdanie: `cove call app.terminalAccess.reset` usuwa wszystkie odpowiedzi, więc następnym razem pytanie pojawi się ponownie. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` usuwa tylko jedną.

Jeśli nie wyrazisz zgody, wywołanie zakończy się błędem `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: aplikacja Cove nie jest na ekranie

Niektóre metody wyświetlają elementy na ekranie: alerty, listy, selektory, aparat, arkusz udostępniania. Inne wymagają obecności Cove na ekranie z innych powodów, np. do odczytu bieżącej lokalizacji lub schowka. Działają one tylko wtedy, gdy aplikacja Cove jest otwarta.

Skrypty uruchamiane z przycisku widżetu, skryptu odświeżania widżetu lub czynności aplikacji Skróty, która nie otwiera Cove, działają bez okna. Wtedy te metody kończą się błędem `needs-foreground`.

- Uruchom skrypt w Cove, używając ▶ lub w terminalu.
- W aplikacji Skróty użyj czynności **Run Command in Cove**: najpierw otwiera ona Cove.
- Możesz też najpierw sprawdzić stan i wykonać mniej inwazyjną akcję, np. wysłać powiadomienie. `app.capabilities.get` informuje, co działa w tej chwili. Zobacz [Na pierwszym planie i w tle](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: to urządzenie nie obsługuje tej funkcji

Metoda istnieje, ale to urządzenie lub ta wersja systemu iOS nie może jej wykonać. Najczęstsze przyczyny:

- Urządzeniu brakuje sprzętu: iPad nie odczytuje tagów NFC ani nie odtwarza wzorców haptycznych, a symulator nie ma aparatu.
- System iOS jest zbyt stary: lokalne AI (`ai.local`), tłumaczenie (`ai.translate`) oraz alarmy (`pim.alarm`) wymagają systemu iOS 26 lub nowszego.
- Ustawienie jest wyłączone: lokalne AI wymaga włączonej funkcji Apple Intelligence w Ustawieniach.
- Brak połączenia z internetem: wymagają go pogoda i mapy.

Wpisz `cove methods` w terminalu, aby zobaczyć wszystkie metody i sprawdzić, czy działają teraz na tym urządzeniu. W skrypcie `app.capabilities.get` zwraca tę samą listę wraz z uzasadnieniem. [Przykłady](examples.md) pomijają brakującą funkcję krótkim komunikatem, więc możesz skopiować ten sposób.

<a id="timeout"></a>

## `timeout`: trwało to zbyt długo

Każda metoda ma limit czasu, dzięki czemu skrypt nigdy nie czeka w nieskończoność. Alerty i selektory czekają na Ciebie do dziesięciu minut; większość pozostałych wywołań — 30 sekund. Strona każdej metody w dokumentacji podaje jej limit.

- Spróbuj ponownie: częstą przyczyną jest wolna sieć lub obciążone urządzenie.
- Strony internetowe (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` oraz pobieranie z iCloud przyjmują parametr `timeout`: podaj w nim więcej sekund.

<a id="invalid-input"></a>

## `invalid-input`: nieprawidłowa wartość

Brakuje parametru, ma literówkę lub zły typ (np. tekst zamiast liczby). Sprawdź najpierw:

- Nazwy: Python używa podkreśleń (`start_date`), Node używa zapisu camelCase w jednym obiekcie (`{ startDate }`), a terminal używa tych samych nazw co Node, w formacie JSON.
- Daty to tekst, np. `2026-12-15` lub `2026-12-15T09:30`.
- W terminalu ujmij JSON w pojedyncze cudzysłowy: `cove call ui.toast '{"text":"Hi"}'`.

Komunikat błędu podaje nazwę parametru. Strona każdej metody w [dokumentacji](reference/index.md) zawiera listę jej parametrów.

## Powiadomienia się nie pojawiają

- Powiadomienia dla Cove mogą być wyłączone. Sprawdź Ustawienia › Aplikacje › Cove › Powiadomienia lub uruchom `cove call extension.notification.getStatus`.
- Tryb skupienia, taki jak Nie przeszkadzać lub Sen, może je ukrywać.
- Powiadomienie z parametrem `delay` lub `date` pojawia się później. `extension.notification.getPending` wyświetla te, które nadal czekają.
- Ponowne wysłanie z tym samym `id` zastępuje wcześniejsze powiadomienie zamiast dodawać kolejne.

<a id="files"></a>

## Gdzie są moje pliki?

Pliki tworzone przez SDK, takie jak wybrane zdjęcia, skany, nagrania i zrzuty ekranu stron internetowych, trafiają do folderu o nazwie `Cove SDK` w katalogu domowym terminala: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` itd. Metody zwracają pełną ścieżkę do każdego pliku, a ścieżka ta działa w Pythonie, Node i terminalu.

Aplikacja Pliki nie pokazuje tego folderu. Aby zachować plik, przenieś go do folderu Cove lub projektu albo pozwól użytkownikowi zapisać go za pomocą `data.fileExport.save`. Usuwaj pliki, których już nie potrzebujesz.

Gdy podajesz metodzie ścieżkę do pliku, najbezpieczniejsza jest pełna ścieżka. Ścieżki względne są opisane w sekcji [Pliki i ścieżki](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app` lub „No module named cove”

Moduł `cove` działa wyłącznie wewnątrz aplikacji Cove na iPhonie i iPadzie.

- Na komputerze nie zadziała: nie ma urządzenia, z którym mógłby się komunikować. Napisz skrypt na komputerze, a następnie uruchom go w Cove.
- Nie wykonuj `pip install cove` ani `npm install cove`. To pakiety innych autorów o tej samej nazwie. Własny moduł Cove jest już zainstalowany.
- W terminalu Cove linuksowy `node-linux` go nie zawiera (`python3-linux` tak). Użyj `python3` lub `node` z Cove albo `cove call` z dowolnego innego programu Linux.

## Nadal potrzebujesz pomocy?

- Uruchom `cove methods` oraz `cove call app.capabilities.get` i sprawdź, co mówią o danej metodzie.
- Wypróbuj pasujący [przykład](examples.md). Jeśli działa, porównaj go ze swoim skryptem.
- Napisz do nas: [Wsparcie](https://coveide.app/support/).
