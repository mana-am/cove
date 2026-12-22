# თქვენი დღე ერთ დილის შეტყობინებაში

დაახლოებით 20-სტრიქონიანი სკრიპტი Calendar-იდან დღევანდელ მოვლენებს კითხულობს და ერთ შეტყობინებად აგზავნის. Shortcuts-ის ავტომატიზაცია მას ყოველ დილით უშვებს Cove-ის გახსნის გარეშე.

## რას შექმნით

7:00-ზე გამოჩნდება შეტყობინება „დღეს 3 მოვლენაა“. თითოეულ მოვლენას თავისი სტრიქონი ექნება („09:30 გუნდის შეხვედრა“, „13:00 სადილი სემთან“). თუ დღეს არაფერი გაქვთ დაგეგმილი, შეტყობინება ამასაც გეტყვით.

## რა დაგჭირდებათ

- Cove iPhone-ზე ან iPad-ზე და Cove-ის საქაღალდე Files-ში (On My iPhone › Cove).
- კალენდრებზე წვდომა და შეტყობინებების ჩვენების ნებართვა. ორივეს პირველი გაშვებისას მოგთხოვთ, ამიტომ ავტომატიზაციამდე სკრიპტი ერთხელ Cove-ში გაუშვით.
- Shortcuts ყოველდღიური გაშვებისთვის.

<a id="in-python"></a>

## სკრიპტი Python-ში

შეინახეთ Cove-ის საქაღალდეში სახელით `Scripts/agenda.py`.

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

`get_events` ორ თარიღს შორის ყველა მოვლენას აბრუნებს, ყველაზე ადრეულიდან დაწყებული. განმეორებადი მოვლენები თითოეულ შესაბამის დღეს ერთხელ ჩანს. თარიღები ISO 8601-ის ფორმატის ტექსტად ბრუნდება. `astimezone()` მათ ადგილობრივ დროზე გადაიყვანს.

`id`-ის წყალობით ახალი შეტყობინება გუშინდელს ჩაანაცვლებს და შეტყობინებების ცენტრში მხოლოდ ერთი დარჩება.

<a id="in-node"></a>

## სკრიპტი Node-ში

შეინახეთ სახელით `Scripts/agenda.mjs`.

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

## ერთხელ გაუშვით Cove-ში

გახსენით ფაილი და შეეხეთ „გაშვებას“, ან ტერმინალში აკრიფეთ შემდეგი ბრძანება.

```sh
python3 Scripts/agenda.py
```

Cove ჯერ კალენდრებზე წვდომას მოგთხოვთ, შემდეგ კი შეტყობინებების ჩვენების ნებართვას. ორივე შემთხვევაში შეეხეთ „დაშვებას“. შეტყობინება მაშინვე გამოჩნდება, მაშინაც კი, როცა Cove გახსნილია.

ცალკეული მოქმედებები ტერმინალიდანაც შეგიძლიათ გამოსცადოთ.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

როცა ტერმინალის პროგრამა პირველად წაიკითხავს თქვენს კალენდარს, Cove ერთხელ გკითხავთ, აძლევთ თუ არა ტერმინალის პროგრამებს ამის უფლებას.

## გაუშვით ყოველ დილით

1. გახსენით Shortcuts და შეეხეთ Automation-ს.
2. შეეხეთ პლუსს, აირჩიეთ Time of Day, მიუთითეთ 7:00 და Daily, შემდეგ აირჩიეთ Run Immediately.
3. დაამატეთ Cove-ის მოქმედება **Python-ის სკრიპტის გაშვება**. Script-ის მნიშვნელობად მიუთითეთ `Scripts/agenda.py`.
4. Node-ის ვერსიისთვის დაამატეთ **გარსის ბრძანების გაშვება** ბრძანებით `node Scripts/agenda.mjs`.

მოქმედება სკრიპტს Cove-ის გახსნის გარეშე უშვებს და მის გამოტანილ ტექსტს აბრუნებს. კალენდარსა და შეტყობინებებთან მუშაობას ფანჯარა არ სჭირდება. დიალოგის გასახსნელად კი Cove ეკრანზე უნდა იყოს. იხილეთ [ძირითადი ცნებები](../concepts.md).

## შესაძლო პრობლემები

- `permission-denied` — კალენდარზე წვდომა ან შეტყობინებები გამორთულია. ჩართეთ Settings › Apps › Cove-ში.
- `needs-foreground` — ნებართვის მოთხოვნაზე პასუხი ჯერ არ გაგიციათ. გაუშვით სკრიპტი ერთხელ Cove-ში.
- შეტყობინება არ ჩანს — შეამოწმეთ Focus-ის რეჟიმები და Settings › Notifications › Cove.

შეცდომების დამუშავება თავადაც შეგიძლიათ.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## შემდეგი ნაბიჯები

- Cove-ის მაგალითების `cove-sdk` საქაღალდეში დაგხვდებათ მზა სკრიპტები `calendar_today.mjs` (დღევანდელი მოვლენები) და `notifications.py` (შეტყობინება ღილაკებით, რომელზეც შეხება სკრიპტს უშვებს).
- დაამატეთ დღევანდელი შეხსენებები [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) და `due_before` პარამეტრით.
- დაამატეთ ამინდი მეთოდით [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (იხ. [მდებარეობა და ამინდი](location-weather.md)).
- შეტყობინება პირდაპირ Cove-იდანაც შეგიძლიათ დაგეგმოთ. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` იმავე ტექსტს იმეორებს. ზემოთ აღწერილი ავტომატიზაცია ყოველდღე ახალ ტექსტს ქმნის.
