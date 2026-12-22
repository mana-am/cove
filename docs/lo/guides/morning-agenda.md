# ນັດໝາຍມື້ນີ້ໃນການແຈ້ງເຕືອນຍາມເຊົ້າ

ສະຄຣິບປະມານ 20 ແຖວອ່ານນັດໝາຍມື້ນີ້ຈາກແອັບ Calendar ແລ້ວສົ່ງລວມໃນການແຈ້ງເຕືອນດຽວ. ຕັ້ງ Shortcuts ໃຫ້ເອີ້ນສະຄຣິບອັດຕະໂນມັດທຸກເຊົ້າໂດຍບໍ່ເປີດ Cove.

## ສິ່ງທີ່ຈະສ້າງ

ຮອດ 7:00 ໂມງ ຈະມີແຈ້ງເຕືອນ “ມື້ນີ້ມີ 3 ນັດໝາຍ” ພ້ອມລາຍການແຖວລະໜຶ່ງນັດ (“09:30 ປະຊຸມທີມ”, “13:00 ກິນເຂົ້າທ່ຽງກັບ Sam”). ມື້ໃດວ່າງ ກໍຈະບອກວ່າບໍ່ມີນັດ.

## ສິ່ງທີ່ຕ້ອງມີ

- Cove ໃນ iPhone ຫຼື iPad ພ້ອມໂຟນເດີ Cove ໃນແອັບ Files (On My iPhone › Cove).
- ສິດອ່ານປະຕິທິນແລະສະແດງການແຈ້ງເຕືອນ. ລະບົບຈະຂໍສິດທັງສອງໃນເທື່ອທຳອິດ. ເອີ້ນໃຊ້ສະຄຣິບໃນ Cove ເທື່ອໜຶ່ງກ່ອນຕັ້ງໃຫ້ເຮັດວຽກອັດຕະໂນມັດ.
- ແອັບ Shortcuts ເພື່ອເອີ້ນໃຊ້ທຸກມື້.

<a id="in-python"></a>

## ສະຄຣິບ Python

ບັນທຶກເປັນ `Scripts/agenda.py` ໃນໂຟນເດີ Cove.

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

`get_events` ຄືນນັດໝາຍທັງໝົດລະຫວ່າງສອງວັນທີ ໂດຍລຽງຈາກກ່ອນຫາຫຼັງ. ນັດທີ່ເກີດຊ້ຳຈະປາກົດເທື່ອດຽວຕໍ່ມື້ທີ່ມີນັດ. ວັນທີເປັນຂໍ້ຄວາມ ISO 8601 ແລະ `astimezone()` ຈະແປງເປັນເວລາທ້ອງຖິ່ນ.

`id` ໃຫ້ການແຈ້ງເຕືອນໃໝ່ແທນອັນຂອງມື້ວານ ເພື່ອໃຫ້ເຫຼືອອັນດຽວໃນສູນການແຈ້ງເຕືອນ.

<a id="in-node"></a>

## ສະຄຣິບ Node

ບັນທຶກເປັນ `Scripts/agenda.mjs`.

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

## ລອງເອີ້ນໃຊ້ໃນ Cove

ເປີດໄຟລ໌ແລ້ວແຕະ Run ຫຼືພິມໃນເທີມິນັລ.

```sh
python3 Scripts/agenda.py
```

Cove ຈະຂໍສິດອ່ານປະຕິທິນ ແລ້ວຂໍສິດສະແດງການແຈ້ງເຕືອນ. ແຕະ Allow ທັງສອງເທື່ອ. ການແຈ້ງເຕືອນຈະປາກົດທັນທີ ແມ່ນແຕ່ຕອນທີ່ Cove ເປີດຢູ່.

ລອງແຕ່ລະສ່ວນໃນເທີມິນັລໄດ້ເຊັ່ນກັນ.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

ເທື່ອທຳອິດທີ່ໂປຣແກຣມໃນເທີມິນັລອ່ານປະຕິທິນ Cove ຈະຖາມເທື່ອດຽວວ່າຈະໃຫ້ໂປຣແກຣມໃນເທີມິນັລອ່ານໄດ້ບໍ່.

## ເອີ້ນໃຊ້ທຸກເຊົ້າ

1. ເປີດ Shortcuts ແລ້ວແຕະ Automation.
2. ແຕະປຸ່ມບວກ, ເລືອກ Time of Day, ຕັ້ງ 7:00 ແລະ Daily ແລ້ວເລືອກ Run Immediately.
3. ເພີ່ມຄຳສັ່ງ **Run Python Script** ຂອງ Cove. ຕັ້ງ Script ເປັນ `Scripts/agenda.py`.
4. ສຳລັບ Node ໃຫ້ເພີ່ມ **Run Shell Command** ແລ້ວໃສ່ຄຳສັ່ງ `node Scripts/agenda.mjs`.

ຄຳສັ່ງນີ້ເອີ້ນສະຄຣິບເບື້ອງຫຼັງແລ້ວຄືນຂໍ້ຄວາມທີ່ສະຄຣິບພິມ. ການອ່ານປະຕິທິນແລະສົ່ງການແຈ້ງເຕືອນໃຊ້ໄດ້ໂດຍບໍ່ເປີດໜ້າຕ່າງ. ກ່ອງໂຕ້ຕອບຕ້ອງໃຫ້ Cove ຢູ່ເທິງໜ້າຈໍ. ເບິ່ງ [ຫຼັກການ](../concepts.md).

## ບັນຫາທີ່ອາດພົບ

- `permission-denied` ສິດອ່ານປະຕິທິນ ຫຼືການແຈ້ງເຕືອນຖືກປິດ. ເປີດໃນ Settings › Apps › Cove.
- `needs-foreground` ຍັງບໍ່ເຄີຍຕອບຄຳຖາມຂໍສິດ. ເອີ້ນໃຊ້ສະຄຣິບໃນ Cove ເທື່ອໜຶ່ງ.
- ການແຈ້ງເຕືອນບໍ່ປາກົດ. ກວດໂໝດ Focus ແລະ Settings › Notifications › Cove.

ຈັດການຂໍ້ຜິດພາດໃນສະຄຣິບໄດ້ແບບນີ້.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## ຂັ້ນຕໍ່ໄປ

- ລອງຕົວຢ່າງໃນໂຟນເດີ `cove-sdk` ຂອງ Examples ໃນ Cove. `calendar_today.mjs` ອ່ານນັດໝາຍມື້ນີ້ ແລະ `notifications.py` ເພີ່ມປຸ່ມເອີ້ນສະຄຣິບໃນການແຈ້ງເຕືອນ.
- ເພີ່ມລາຍການເຕືອນຂອງມື້ນີ້ດ້ວຍ [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) ແລະ `due_before`.
- ເພີ່ມສະພາບອາກາດດ້ວຍ [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (ເບິ່ງ [ຕຳແໜ່ງແລະສະພາບອາກາດ](location-weather.md)).
- ຕັ້ງເວລາແຈ້ງເຕືອນຈາກ Cove ໄດ້ໂດຍກົງ. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` ສົ່ງຂໍ້ຄວາມເດີມຊ້ຳທຸກມື້. ການເອີ້ນອັດຕະໂນມັດຂ້າງເທິງຈະສ້າງຂໍ້ຄວາມໃໝ່ທຸກມື້.
