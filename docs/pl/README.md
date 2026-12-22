# Cove SDK

Spraw, by Twój iPhone lub iPad robił różne rzeczy za pomocą kilku linijek kodu: codzienne poranne przypomnienie, widżet z przyciskiem, tekst ze zdjęcia. Cove SDK jest wbudowane w Cove. Nie trzeba niczego instalować, działa offline i tak samo w Pythonie, Node oraz terminalu.

## Co możesz stworzyć

Każdy z poniższych przykładów to krótki przepis z pełnym skryptem gotowym do skopiowania.

- **[Widżet z przyciskiem](guides/water-widget.md)**: Zliczaj szklanki wody z Ekranu początkowego, bez otwierania Cove.
- **[Twój dzień w jednym powiadomieniu](guides/morning-agenda.md)**: Dzisiejsze wydarzenia z kalendarza każdego ranka.
- **[Tekst ze zdjęcia](guides/photo-ocr.md)**: Wybierz zdjęcie i skopiuj zawarty na nim tekst.
- **[Podsumuj to, co skopiowano](guides/summarize-clipboard.md)**: Wbudowana sztuczna inteligencja Apple, za darmo i prywatnie.
- **[Zapisz stronę internetową](guides/save-web-page.md)**: Zachowaj dowolny artykuł jako czysty Markdown.
- **[Safari i Arkusz udostępniania](guides/safari-and-share.md)**: Uruchamiaj skrypty użytkownika w Safari oraz wysyłaj strony, tekst lub zdjęcia do Cove.
- **[Uruchamiaj ze Skrótów lub Siri](guides/shortcuts.md)**: Przekaż dane wejściowe i odbierz wynik.
- **[Gdzie jestem i jaka jest pogoda](guides/location-weather.md)**: Twój adres, prognoza pogody i kawa w pobliżu.
- **[Gotowe przykłady](examples.md)**: Są już na Twoim urządzeniu. Otwórz jeden z nich i naciśnij Uruchom.

## Twój pierwszy skrypt

To zajmie mniej niż minutę. Otwórz Cove, utwórz nowy plik o nazwie `hello.py` (lub `hello.mjs` dla Node) i wklej ten kod:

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

Naciśnij ▶ (Uruchom) w prawym górnym rogu edytora. Za pierwszym razem iOS zapyta, czy Cove może wysyłać powiadomienia: stuknij Pozwól. Pojawi się powiadomienie, a urządzenie przywita się z Tobą.

Tak właśnie wygląda wywołanie SDK: nazwa, na przykład `notify`, oraz kilka wartości, takich jak tytuł. [Pierwsze kroki](getting-started.md) idą o krok dalej, pokazując pytanie i odpowiedź.

## Co potrafi

- Powiadomienia, widżety Ekranu początkowego, Wydarzenia na żywo i wyszukiwanie Spotlight.
- Twoje kalendarze, przypomnienia i kontakty, lokalizacja, mapy, alarmy i minutniki, pogoda oraz Zdrowie.
- Zdjęcia i aparat, odczytywanie tekstu oraz kodów QR, mówienie i słuchanie, odtwarzanie i nagrywanie dźwięku.
- Schowek, Pęk kluczy na hasła i klucze, wybór plików oraz iCloud Drive.
- Alerty, listy, selektory dat, podglądy plików i strony internetowe na ekranie.
- Skróty i Siri, linki uruchamiające Twoje skrypty oraz wbudowana sztuczna inteligencja i tłumaczenie Apple.

Wszystko działa na Twoim urządzeniu. Cove nie ma żadnego serwera pośredniczącego: Twój kalendarz, zdjęcia i lokalizacja nigdy nie opuszczają iPhone'a ani iPada, chyba że Twój własny skrypt gdzieś je wyśle.

## Pojęcia, które spotkasz

- **Metoda**: jedna czynność, którą potrafi SDK, np. `pim.calendar.getEvents` (odczyt wydarzeń z kalendarza). Część przed ostatnią kropką to grupa: `pim` dla danych osobistych, `media` dla zdjęć i dźwięku itd.
- **Parametr**: wartość przekazywana do metody, na przykład `title` powiadomienia.
- **Uprawnienie**: iOS pyta Cię jednorazowo, zanim Cove uzyska dostęp do kalendarza, zdjęć, lokalizacji i innych prywatnych danych. Możesz później zmienić swoją odpowiedź w Ustawienia › Aplikacje › Cove.
- **JSON**: prosty sposób zapisu danych jako tekstu, np. `{"title": "Hi"}`. Terminal używa go do parametrów i wyników.
- **Promise i await**: w Node wywołanie zwraca Promise, co oznacza „odpowiedź nadejdzie za chwilę”. Napisz `await` przed wywołaniem, aby na nią poczekać.

## Co dalej

- [Pierwsze kroki](getting-started.md): Twoje pierwsze skrypty w Pythonie, Node i terminalu, krok po kroku.
- [Przykłady](examples.md): gotowe skrypty, co robi każdy z nich i jak je otworzyć.
- [Gdy coś pójdzie nie tak](troubleshooting.md): każdy błąd opisany prostym językiem i co z nim zrobić.
- [Praca z asystentami AI](ai-assistants.md): pozwól ChatGPT, Claude, Codex lub Cursor pisać skrypty Cove za Ciebie.
- [Koncepcje](concepts.md): jak działają wywołania, uprawnienia, praca w tle i pliki.
- [Przejście ze Scriptable](from-scriptable.md): każde API ze Scriptable i jego odpowiednik w Cove.
- [Przejście z Pythonisty](from-pythonista.md): moduły Pythonisty w Cove – co działa, a co nie.
- [Pakiet Pythona od Apple (apple_fm_sdk)](apple-foundation-models.md): oficjalny pakiet Apple dla wbudowanego modelu na urządzeniu, zawarty w Cove: rozmowy, strumieniowanie i narzędzia, z takim samym kodem jak na Macu.
- [Dokumentacja techniczna](reference/index.md): każda metoda ze sposobem użycia w Pythonie, Node i terminalu oraz przykładem.

Aby otworzyć tę dokumentację z poziomu Cove, uruchom **Cove SDK: Open Documentation** z menu Pomoc lub z Palety poleceń (przeszukiwalnej listy wszystkich poleceń Cove; ⇧⌘P na klawiaturze). Otworzy się ona na tej stronie w Twoim języku. Wersja angielska jest wbudowana w Cove na wypadek pracy offline.
