# Kun tartibingiz bitta ertalabki bildirishnomada

Taxminan 20 qatorlik skript Taqvim ilovasidan bugungi tadbirlarni o‘qib, ularni bitta bildirishnomada yuboradi. Shortcuts’dagi avtomatlashtirish uni har kuni ertalab Cove’ni ochmasdan ishga tushiradi.

## Nima yaratasiz

Soat 7:00 da «Bugun 3 ta tadbir» degan bildirishnoma chiqadi. Har bir tadbir alohida qatorda ko‘rinadi («09:30 Jamoa yig‘ilishi», «13:00 Sem bilan tushlik»). Rejalashtirilgan tadbir bo‘lmasa, bildirishnoma shuni aytadi.

## Nimalar kerak

- iPhone yoki iPad’da Cove va Files ilovasida Cove jildi (On My iPhone › Cove).
- Taqvimlarni o‘qish va bildirishnomalarni ko‘rsatish uchun ruxsat. Ikkalasi ham birinchi safar so‘raladi. Avtomatlashtirishdan oldin skriptni Cove’da bir marta ishga tushiring.
- Har kuni ishga tushirish uchun Shortcuts ilovasi.

<a id="in-python"></a>

## Python skripti

Cove jildida `Scripts/agenda.py` nomi bilan saqlang.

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

`get_events` ikki sana orasidagi barcha tadbirlarni eng ertagisidan boshlab qaytaradi. Takrorlanuvchi tadbirlar o‘tadigan har bir kunda bir martadan ko‘rinadi. Sanalar ISO 8601 matni sifatida qaytadi. `astimezone()` ularni mahalliy vaqtga o‘giradi.

`id` tufayli yangi bildirishnoma kechagisining o‘rnini egallaydi va Bildirishnomalar markazida bittasi qoladi.

<a id="in-node"></a>

## Node skripti

`Scripts/agenda.mjs` nomi bilan saqlang.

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

## Cove’da bir marta ishga tushirish

Faylni ochib, Run tugmasini bosing yoki terminalga quyidagini kiriting.

```sh
python3 Scripts/agenda.py
```

Cove avval taqvimlarni o‘qish, keyin bildirishnomalarni ko‘rsatish uchun ruxsat so‘raydi. Ikkala safar Allow tugmasini bosing. Cove ochiq turganda ham bildirishnoma darhol chiqadi.

Skriptning ayrim qismlarini terminaldan ham sinab ko‘rishingiz mumkin.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Terminal dasturi taqvimingizni birinchi marta o‘qiganda, Cove terminal dasturlariga ruxsat berish-bermasligingizni bir marta so‘raydi.

## Har kuni ertalab ishga tushirish

1. Shortcuts ilovasini oching va Automation bo‘limiga o‘ting.
2. Plyus tugmasini bosing, Time of Day bandini tanlang, vaqtni 7:00 ga va takrorlanishni Daily ga sozlang, so‘ng Run Immediately bandini tanlang.
3. Cove’ning **Run Python Script** amalini qo‘shing. Script maydoniga `Scripts/agenda.py` ni kiriting.
4. Node varianti uchun **Run Shell Command** amalini qo‘shib, `node Scripts/agenda.mjs` buyrug‘ini kiriting.

Amal Cove’ni ochmasdan skriptni ishga tushiradi va u chiqargan matnni qaytaradi. Taqvim va bildirishnoma chaqiruvlari oynasiz ishlaydi. Muloqot oynasi uchun esa Cove ekranda ochiq bo‘lishi kerak. [Tushunchalar](../concepts.md).

## Qanday muammolar chiqishi mumkin

- `permission-denied` — taqvimga kirish yoki bildirishnomalar o‘chirilgan. Ularni Settings › Apps › Cove bo‘limida yoqing.
- `needs-foreground` — ruxsat so‘roviga hali javob berilmagan. Skriptni Cove’da bir marta ishga tushiring.
- Bildirishnoma chiqmasa, Focus rejimlari hamda Settings › Notifications › Cove sozlamalarini tekshiring.

Xatolarni skriptning o‘zida boshqarish uchun quyidagidan foydalaning.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Keyingi qadamlar

- Cove misollaridagi `cove-sdk` jildida ishga tayyor skriptlar bor. `calendar_today.mjs` bugungi tadbirlarni oladi, `notifications.py` esa skriptni ishga tushiradigan tugmali bildirishnoma yuboradi.
- Bugungi eslatmalarni [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) va `due_before` yordamida qo‘shing.
- Ob-havoni [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) yordamida qo‘shing ([Joylashuv va ob-havo](location-weather.md) qo‘llanmasiga qarang).
- Bildirishnomani Cove’ning o‘zida ham rejalashtirish mumkin. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` har kuni bir xil matnni yuboradi. Yuqoridagi avtomatlashtirish har kuni yangi matn tuzadi.
