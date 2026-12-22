# ແລ່ນສະຄຣິບຈາກ Shortcuts ແລະລິ້ງ

ຄຳສັ່ງຂອງ Cove ໃນ Shortcuts ແລ່ນສະຄຣິບ Python, Node ຫຼື shell ໄດ້ໂດຍບໍ່ເປີດ Cove. `shortcuts.getInput` ແລະ `shortcuts.setOutput` ໃຊ້ຮັບແລະສົ່ງຂໍ້ຄວາມ. `shortcuts.run` ເອີ້ນທາງລັດຈາກສະຄຣິບ ແລະລິ້ງ `cove://run` ໃຊ້ເລີ່ມສະຄຣິບໄດ້ຈາກທຸກບ່ອນ.

## ຄຳສັ່ງຂອງ Cove ໃນ Shortcuts

| ຄຳສັ່ງ | ໜ້າທີ່ |
| --- | --- |
| **Run Python Code** | ແລ່ນໂຄດທີ່ພິມໃນ Cove Python ໂດຍບໍ່ເປີດ Cove. ອາກິວເມັນຈະຢູ່ໃນ `sys.argv[1:]`. ສົ່ງສິ່ງທີ່ໂຄດພິມອອກກັບຄືນ. |
| **Run Python Script** | ແລ່ນໄຟລ໌ `.py` ຈາກໂຟນເດີຂອງ Cove ເຊັ່ນ `Scripts/report.py` ໂດຍບໍ່ເປີດ Cove. ອາກິວເມັນຈະຢູ່ໃນ `sys.argv[1:]`. |
| **Run Shell Command** | ແລ່ນຄຳສັ່ງໃນ Linux ຂອງ Cove ຈາກໂຟນເດີຂອງ Cove ໂດຍບໍ່ເປີດແອັບ. ຂໍ້ມູນເຂົ້າຈະຖືກສົ່ງຜ່ານ standard input. ໃຊ້ໄດ້ກັບ Node (`node Scripts/tool.mjs`), Bash ແລະພາສາອື່ນໆ. |
| **Run Command in Cove** | ເປີດ Cove ແລ້ວແລ່ນຄຳສັ່ງໃນເທີມິນອນໃໝ່ໃຫ້ເຫັນຜົນລັບ. |

ທຸກຄຳສັ່ງໃຊ້ໄດ້ກັບລະບົບອັດຕະໂນມັດສ່ວນຕົວແລະ Siri. ສາມຄຳສັ່ງທຳອິດເປີດ Stop if It Fails ໄດ້ ເພື່ອໃຫ້ທາງລັດຢຸດເມື່ອສະຄຣິບຈົບດ້ວຍຂໍ້ຜິດພາດ.

## ຂໍ້ມູນເຂົ້າແລະຜົນລັບ

`shortcuts.getInput()` ສົ່ງຄືນຂໍ້ຄວາມທີ່ທາງລັດສົ່ງມາໃນ Input ຂອງ **Run Shell Command**. ຖ້າການແລ່ນບໍ່ໄດ້ເລີ່ມຈາກ Shortcuts ຈະໄດ້ `None` (ໃນ Node ໄດ້ `null`). ສຳລັບຄຳສັ່ງ Python ໃຫ້ສົ່ງຂໍ້ຄວາມຜ່ານ Arguments ແລ້ວອ່ານ `sys.argv`.

`shortcuts.setOutput` ກຳນົດຄ່າທີ່ຄຳສັ່ງສົ່ງຄືນ ແທນການສົ່ງທຸກຢ່າງທີ່ສະຄຣິບພິມ. ຂໍ້ຄວາມຈະຖືກສົ່ງຄືນຕາມເດີມ. ລາຍການແລະອອບເຈັກຈະຖືກສົ່ງຄືນເປັນຂໍ້ຄວາມ JSON. ຖ້າ Shortcuts ບໍ່ໄດ້ເລີ່ມການແລ່ນ ເມທອດນີ້ຈະສົ່ງ false ຄືນ.

ຕົວຢ່າງສະຄຣິບ Python ສຳລັບ **Run Shell Command** ທີ່ໃຊ້ຄຳສັ່ງ `python3 Scripts/words.py` ແລະຮັບຂໍ້ຄວາມຜ່ານ Input.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

ທາງລັດຈະໄດ້ `{"words": 12, "characters": 64}`. ໃຊ້ Get Dictionary from Input ເພື່ອອ່ານຄ່າ.

ໃນ Node ໃຊ້ຄຳສັ່ງ `node Scripts/words.mjs` ກັບສະຄຣິບນີ້.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

ໃນ Bash ໃຊ້ຄຳສັ່ງຂອງເທີມິນອນ.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## ສິ່ງທີ່ໃຊ້ໄດ້ໂດຍບໍ່ມີໜ້າຕ່າງ

ຄຳສັ່ງຂ້າງເທິງ, ປຸ່ມວິດເຈັດ ແລະລິ້ງ x-callback-url ແລ່ນສະຄຣິບໄດ້ໃນຂະນະທີ່ Cove ປິດຢູ່. ໃນກໍລະນີນີ້:

- ເມທອດທີ່ເຮັດວຽກເບື້ອງຫຼັງໄດ້ລວມມີການແຈ້ງເຕືອນ, ປະຕິທິນ, ລາຍການເຕືອນ, ລາຍຊື່ຕິດຕໍ່, ໄຟລ໌, Keychain, iCloud, `web.evaluate`, ໂມເດວໃນອຸປະກອນ ແລະວິດເຈັດ.
- ເມທອດທີ່ສະແດງບາງຢ່າງ ຫຼືຕ້ອງໃຫ້ Cove ເປີດຢູ່ເທິງໜ້າຈໍຈະໄດ້ `needs-foreground`. ລວມມີ `ui.*`, ໜ້າເລືອກ, ກ້ອງ, ແຜງແຊຣ໌, ການອ່ານຄລິບບອດ, ຕຳແໜ່ງປັດຈຸບັນ, ການສັ່ນ ແລະ `shortcuts.run`.
- ລະບົບຖາມຂໍສິດສະເພາະເມື່ອ Cove ເປີດຢູ່. ແລ່ນສະຄຣິບໃນ Cove ເທື່ອໜຶ່ງ ແລ້ວຕອບຄຳຖາມກ່ອນຕັ້ງໃຫ້ແລ່ນອັດຕະໂນມັດ.
- ແອັບເບື້ອງຫຼັງໄດ້ໜ່ວຍຄວາມຈຳໜ້ອຍກວ່າ. ລະບົບອາດຢຸດສະຄຣິບທີ່ໃຊ້ໜ່ວຍຄວາມຈຳຫຼາຍ (ເຊັ່ນ ອາເຣ NumPy ຫຼືຕາຕະລາງ Pandas ຂະໜາດໃຫຍ່). ໃຫ້ໃຊ້ **Run Command in Cove** ສຳລັບສະຄຣິບແບບນັ້ນ.

ກວດໄດ້ກ່ອນແລ່ນ. `cove.app.capabilities.get()["methods"]["ui.alert"]` ຈະໄດ້ `{"available": false, "reason": "needs-foreground"}` ເມື່ອບໍ່ມີໜ້າຕ່າງ.

## ເອີ້ນທາງລັດຈາກສະຄຣິບ

`shortcuts.run` ເປີດແອັບ Shortcuts, ແລ່ນທາງລັດຕາມຊື່ທີ່ລະບຸຢ່າງຖືກຕ້ອງ, ແລ້ວກັບມາທີ່ Cove ພ້ອມຜົນລັບເປັນຂໍ້ຄວາມ. Cove ຕ້ອງເປີດຢູ່ເທິງໜ້າຈໍ.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

ເມທອດຈະສົ່ງ `None` (`null`) ຄືນຖ້າທາງລັດບໍ່ສົ່ງຜົນລັບ ຫຼືເຈົ້າຢຸດມັນ. ຖ້າ Shortcuts ບໍ່ກັບມາພາຍໃນ `timeout` ວິນາທີ (ຄ່າເລີ່ມຕົ້ນ 300) ຈະໄດ້ `timeout`. `shortcuts.open(name="Log Water")` ພຽງແຕ່ເປີດສະແດງທາງລັດ.

## ເລີ່ມສະຄຣິບດ້ວຍລິ້ງ

ແອັບ, ໜ້າເວັບ ຫຼືທາງລັດໃດໆ (ຜ່ານ Open URLs) ສາມາດເລີ່ມສະຄຣິບໃນໂຟນເດີຂອງ Cove ໄດ້.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` ແມ່ນເສັ້ນທາງອ້າງອີງຈາກໂຟນເດີຂອງ Cove ຫຼືເສັ້ນທາງເຕັມ. ຮອງຮັບສະຄຣິບ Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby ແລະ shell.
- ແຕ່ລະ `arg` ຈະກາຍເປັນໜຶ່ງອາກິວເມັນ (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` ເພີ່ມຂໍ້ຄວາມໃຫ້ສະຄຣິບອ່ານຈາກ `cove.context["input"]`.
- Cove ຈະເປີດແລະແລ່ນສະຄຣິບໃນເທີມິນອນໃໝ່. ຄັ້ງທຳອິດ Cove ຈະໃຫ້ເລືອກ Run, Always Allow ຫຼື Cancel. ໜ້າເວັບໃດໆກໍເປີດລິ້ງແບບນີ້ໄດ້ ຈຶ່ງຄວນອະນຸຍາດສະເພາະສະຄຣິບທີ່ເຈົ້າໄວ້ໃຈ.

ເພື່ອແລ່ນສະຄຣິບແລະຮັບຜົນລັບຄືນໂດຍບໍ່ເປີດເທີມິນອນ ໃຫ້ໃຊ້ຮູບແບບ x-callback-url.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

ເມື່ອສະຄຣິບຈົບດ້ວຍສະຖານະ 0, Cove ຈະເປີດ `x-success` ພ້ອມ `result=<what it printed>`. ສະຖານະອື່ນຈະເປີດ `x-error` ພ້ອມ `errorMessage` ແລະ `errorCode`.

## ກວດວ່າສະຄຣິບເລີ່ມຈາກໃສ

`cove.context` (Python) ແລະ `context` (Node) ບອກສະຄຣິບວ່າເລີ່ມມາແນວໃດ. ຄ່າແມ່ນ `{}` ເມື່ອເຈົ້າແລ່ນເອງ ຫຼືແລ່ນຈາກຄຳສັ່ງ Shortcuts (ໃຫ້ໃຊ້ `shortcuts.getInput()` ໃນກໍລະນີນັ້ນ).

| `source` | ເລີ່ມຈາກ | ຂໍ້ມູນອື່ນໃນ context |
| --- | --- | --- |
| `link` | ລິ້ງ `cove://run` | `url`, `input` |
| `x-callback-url` | ລິ້ງ `cove://x-callback-url/run` | `url`, `input` |
| `notification` | ແຕະການແຈ້ງເຕືອນທີ່ສົ່ງດ້ວຍ `run` | `notification` ມີ `{id, action}` (`open` ຫຼື id ຂອງປຸ່ມ) |
| `widget` | ປຸ່ມວິດເຈັດຫຼືສະຄຣິບອັບເດດ | `widget` (id ຂອງວິດເຈັດ), `action` (`button` ຫຼື `refresh`) |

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

ຂໍ້ມູນ context ຢູ່ໃນຕົວແປສະພາບແວດລ້ອມ `COVE_CONTEXT` ໃນຮູບແບບ JSON. ສະຄຣິບ shell ແລະພາສາອື່ນໆຈຶ່ງອ່ານໄດ້ຄືກັນ.

## ບັນຫາທີ່ອາດພົບ

- ຄຳສັ່ງບໍ່ສົ່ງຫຍັງກັບຄືນ ເພາະສະຄຣິບບໍ່ໄດ້ພິມຜົນລັບ ຫຼືເອີ້ນ `setOutput`. ເບິ່ງ Recent Runs ໃນ Cove (ມີແບບວິດເຈັດດ້ວຍ) ເພື່ອກວດວ່າເກີດຫຍັງຂຶ້ນ.
- `needs-foreground` ໝາຍວ່າສະຄຣິບໃຊ້ເມທອດທີ່ຕ້ອງໃຫ້ Cove ເປີດເທິງໜ້າຈໍ. ເບິ່ງລາຍການຂ້າງເທິງ.
- `permission-denied` ໝາຍວ່າສິດຖືກປະຕິເສດ. ເປີດສິດທີ່ Settings › Apps › Cove.
- ແຕະລິ້ງແລ້ວບໍ່ມີຫຍັງເກີດຂຶ້ນ ເພາະບໍ່ພົບເສັ້ນທາງ `script` ໃນໂຟນເດີຂອງ Cove ຫຼືເຈົ້າແຕະ Cancel.

## ລອງໃຊ້ຕໍ່

- ຕົວຢ່າງພ້ອມແລ່ນໃນໂຟນເດີ `cove-sdk` ຂອງ Cove ມີ `shortcuts_io.sh` (ຮັບແລະສົ່ງຂໍ້ມູນດ້ວຍ Run Shell Command) ແລະ `run_from_link.py` (ເລີ່ມຈາກລິ້ງ `cove://run` ຫຼືລາຍການໃນ Spotlight ແລະເບິ່ງຄ່າ `cove.context`).
- [ເບິ່ງແຜນທັງມື້ໃນແຈ້ງເຕືອນຕອນເຊົ້າ](morning-agenda.md) ແລ່ນທຸກເຊົ້າຜ່ານລະບົບອັດຕະໂນມັດ.
- [ບັນທຶກໜ້າເວັບເປັນ Markdown](save-web-page.md) ແລ່ນຈາກເມນູແຊຣ໌ຂອງ Safari ຜ່ານທາງລັດ.
- [ແນວຄິດພື້ນຖານ](../concepts.md) ອະທິບາຍສິດ, ການແລ່ນເບື້ອງຫຼັງ ແລະຂໍ້ຜິດພາດໂດຍລະອຽດ.
