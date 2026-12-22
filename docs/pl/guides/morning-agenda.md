# Plan dnia w jednym porannym powiadomieniu

Skrypt liczący około 20 linii odczytuje dzisiejsze wydarzenia z Kalendarza i wysyła je w jednym powiadomieniu. Automatyzacja w aplikacji Skróty uruchamia go co rano bez otwierania Cove.

## Co zbudujesz

O 7:00 pojawi się powiadomienie „Dziś 3 wydarzenia”, z jednym wierszem na każde wydarzenie (np. „09:30 Odprawa”, „13:00 Lunch z Samem”). Jeśli danego dnia nic nie masz w planach, powiadomienie też Ci o tym powie.

## Czego potrzebujesz

- Cove na iPhone lub iPad oraz folderu Cove w aplikacji Pliki (Na moim iPhonie › Cove).
- Dostępu do kalendarzy i zgody na wyświetlanie powiadomień. Cove poprosi o obie zgody za pierwszym razem. Uruchom więc skrypt raz w Cove przed skonfigurowaniem automatyzacji.
- Aplikacji Skróty do codziennego uruchamiania skryptu.

<a id="in-python"></a>

## Skrypt w Python

Zapisz go jako `Scripts/agenda.py` w folderze Cove.

```python
from datetime import date, datetime, timedelta

import cove

today = date.today()
events = cove.pim.calendar.get_events(
    start_date=today.isoformat(),
    end_date=(today + timedelta(days=1)).isoformat(),
)

lines = []
for event in events:
    if event["allDay"]:
        lines.append(f"All day  {event['title']}")
    else:
        start = datetime.fromisoformat(event["startDate"]).astimezone()
        lines.append(f"{start:%H:%M}  {event['title']}")

if lines:
    title = f"{len(lines)} event{'s' if len(lines) > 1 else ''} today"
    body = "\n".join(lines)
else:
    title, body = "Nothing planned today", "Enjoy the free day."

cove.notify(title=title, body=body, id="morning-agenda")
print(title)
print(body)
```

`get_events` zwraca wszystkie wydarzenia między podanymi datami, od najwcześniejszego. Wydarzenia cykliczne pojawiają się po jednym razie w każdym dniu, w którym się odbywają. Daty są zwracane jako tekst w formacie ISO 8601. `astimezone()` przelicza je na czas lokalny.

Dzięki `id` nowe powiadomienie zastępuje wczorajsze, więc w centrum powiadomień zostaje tylko jedno.

<a id="in-node"></a>

## Skrypt w Node

Zapisz go jako `Scripts/agenda.mjs`.

```js
import { pim, extension } from 'cove';

const today = new Date();
const day = (d) => d.toLocaleDateString('en-CA'); // YYYY-MM-DD, local time
const tomorrow = new Date(today.getTime() + 24 * 60 * 60 * 1000);

const events = await pim.calendar.getEvents({ startDate: day(today), endDate: day(tomorrow) });

const lines = events.map((e) => {
  if (e.allDay) return `All day  ${e.title}`;
  const time = new Date(e.startDate).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  return `${time}  ${e.title}`;
});

const title = lines.length ? `${lines.length} event${lines.length > 1 ? 's' : ''} today` : 'Nothing planned today';
const body = lines.length ? lines.join('\n') : 'Enjoy the free day.';

await extension.notification.send({ title, body, id: 'morning-agenda' });
console.log(title);
console.log(body);
```

## Uruchom skrypt raz w Cove

Otwórz plik i stuknij „Uruchom” lub wpisz poniższe polecenie w terminalu.

```sh
python3 Scripts/agenda.py
```

Cove poprosi o dostęp do kalendarzy, a potem o zgodę na wyświetlanie powiadomień. Za każdym razem stuknij „Zezwól”. Powiadomienie pojawi się od razu, także gdy Cove jest otwarte.

Poszczególne funkcje możesz też wypróbować w terminalu.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Gdy program terminalowy pierwszy raz odczytuje kalendarz, Cove jednorazowo prosi o zgodę na dostęp do kalendarza dla programów terminalowych.

## Uruchamiaj skrypt co rano

1. Otwórz aplikację Skróty i stuknij „Automatyzacja”.
2. Stuknij plus, wybierz „Pora dnia”, ustaw 7:00 oraz „Codziennie”, a następnie wybierz „Uruchamiaj natychmiast”.
3. Dodaj czynność Cove **Uruchom skrypt Python**. W polu „Skrypt” ustaw `Scripts/agenda.py`.
4. W wersji Node użyj czynności **Uruchom polecenie powłoki** z poleceniem `node Scripts/agenda.mjs`.

Czynność uruchamia skrypt bez otwierania Cove i zwraca tekst wypisany przez skrypt. Dostęp do kalendarza i wysyłanie powiadomień działają bez okna. Wyświetlanie okien dialogowych wymaga otwarcia Cove. Zobacz [Podstawy](../concepts.md).

## Co może pójść nie tak

- `permission-denied` — dostęp do kalendarzy lub powiadomienia są wyłączone. Włącz je w Ustawieniach › Aplikacje › Cove.
- `needs-foreground` — pytanie o zgodę wciąż czeka na odpowiedź. Uruchom skrypt raz w Cove.
- Jeśli powiadomienie się nie pojawia, sprawdź tryby skupienia oraz Ustawienia › Powiadomienia › Cove.

Tak możesz samodzielnie obsłużyć błędy.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Co dalej

- Gotowe przykłady znajdziesz w folderze `cove-sdk` w przykładach Cove. `calendar_today.mjs` odczytuje dzisiejsze wydarzenia, a `notifications.py` pokazuje powiadomienie z przyciskami uruchamiającymi skrypt.
- Dodaj dzisiejsze przypomnienia za pomocą [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) i `due_before`.
- Dodaj pogodę za pomocą [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). Zobacz [Lokalizacja i pogoda](location-weather.md).
- Możesz też zaplanować powiadomienie bezpośrednio w Cove. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` codziennie wysyła ten sam tekst. Powyższa automatyzacja tworzy codziennie nową treść.
