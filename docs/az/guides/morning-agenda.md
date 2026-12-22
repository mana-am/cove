# Gününüz bir səhər bildirişində

Təxminən 20 sətirlik skript Təqvim tətbiqindən bugünkü tədbirləri oxuyub bir bildirişdə göndərir. Shortcuts avtomatlaşdırması onu hər səhər Cove-u açmadan işə salır.

## Nə hazırlayacaqsınız

Saat 7:00-da «Bu gün 3 tədbir var» bildirişi görünür. Hər tədbir bir sətirdə göstərilir («09:30 Gündəlik toplantı», «13:00 Sam ilə nahar»). Heç bir plan yoxdursa, bildiriş bunu da deyir.

## Nə lazımdır

- iPhone və ya iPad-də Cove və Files tətbiqində Cove qovluğu (On My iPhone › Cove).
- Təqvimlərə giriş və bildiriş göstərmək üçün icazə. Hər iki icazə ilk dəfə soruşulur. Avtomatlaşdırmanı qurmadan əvvəl skripti Cove-da bir dəfə işə salın.
- Skripti hər gün işə salmaq üçün Shortcuts tətbiqi.

<a id="in-python"></a>

## Python skripti

Faylı Cove qovluğunda `Scripts/agenda.py` adı ilə saxlayın.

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

`get_events` iki tarix arasındakı bütün tədbirləri ən erkəndən başlayaraq qaytarır. Təkrarlanan tədbirlər keçirildiyi hər gün üçün bir dəfə görünür. Tarixlər ISO 8601 formatında mətn kimi qaytarılır. `astimezone()` onları yerli vaxtınıza çevirir.

`id` sayəsində yeni bildiriş dünənkini əvəz edir və Bildiriş Mərkəzində yalnız bir bildiriş qalır.

<a id="in-node"></a>

## Node skripti

Faylı `Scripts/agenda.mjs` adı ilə saxlayın.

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

## Cove-da bir dəfə işə salın

Faylı açıb «İşə sal» düyməsinə toxunun və ya terminalda bu əmri yazın:

```sh
python3 Scripts/agenda.py
```

Cove əvvəlcə təqvimlərə giriş, sonra bildiriş göstərmək üçün icazə istəyir. Hər iki dəfə «İcazə ver» düyməsinə toxunun. Bildiriş dərhal görünür, hətta Cove açıq olanda da.

Ayrı-ayrı hissələri terminaldan da yoxlaya bilərsiniz:

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Terminal proqramı təqviminizi ilk dəfə oxuyanda Cove terminal proqramlarına bu əməliyyat üçün icazə verib-vermədiyinizi bir dəfə soruşur.

## Hər səhər işə salın

1. Shortcuts tətbiqini açın və «Avtomatlaşdırma» bölməsinə toxunun.
2. Artı düyməsinə toxunun, «Günün vaxtı» seçimini açın, saatı 7:00-a qurun, «Hər gün» və «Dərhal işə sal» seçimlərini seçin.
3. Cove-un **Python skriptini işə sal** əməliyyatını əlavə edin. Skript sahəsinə `Scripts/agenda.py` yazın.
4. Node versiyası üçün **Shell əmrini işə sal** əməliyyatını əlavə edin və `node Scripts/agenda.mjs` əmrini yazın.

Əməliyyat skripti Cove-u açmadan işə salır və çap etdiyi mətni qaytarır. Təqvim və bildiriş çağırışları pəncərəsiz işləyir. Dialoq pəncərəsi üçün Cove ekranda açıq olmalıdır. [Əsas anlayışlar](../concepts.md)

## Mümkün problemlər

- `permission-denied`: təqvimə giriş və ya bildirişlər söndürülüb. Parametrlər › Tətbiqlər › Cove bölməsində onları aktiv edin.
- `needs-foreground`: icazə sorğusuna hələ cavab verilməyib. Skripti Cove-da bir dəfə işə salın.
- Bildiriş görünmürsə, Fokus rejimlərini və Parametrlər › Bildirişlər › Cove bölməsini yoxlayın.

Xətaları skriptdə özünüz idarə edə bilərsiniz:

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Növbəti addımlar

- Cove-un Nümunələr bölməsindəki `cove-sdk` qovluğunda hazır skriptlər var: `calendar_today.mjs` (bugünkü tədbirlər) və `notifications.py` (toxunduqda skript işə salan düyməli bildiriş).
- Bugünkü xatırlatmaları əlavə etmək üçün [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) və `due_before` istifadə edin.
- [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) ilə hava məlumatını əlavə edin. [Məkan və hava](location-weather.md)
- Bildirişi birbaşa Cove-dan planlaşdırmaq üçün `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` istifadə edin. Bu çağırış eyni mətni təkrarlayır, yuxarıdakı avtomatlaşdırma isə hər gün yeni mətn hazırlayır.
