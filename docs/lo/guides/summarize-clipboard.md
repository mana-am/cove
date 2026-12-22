# ສະຫຼຸບຄລິບບອດດ້ວຍໂມເດວໃນອຸປະກອນ

`ai.local.generate` ໃຊ້ໂມເດວຂອງ Apple ໃນອຸປະກອນເພື່ອຕອບຄຳສັ່ງ. ສະຄຣິບຈຶ່ງອ່ານຂໍ້ຄວາມທີ່ເຈົ້າກັອບປີ, ສະຫຼຸບ ແລະເອົາຜົນສະຫຼຸບໃສ່ຄລິບບອດຄືນໄດ້ ໂດຍເຮັດທຸກຢ່າງເທິງອຸປະກອນແບບອອບລາຍ.

## ສິ່ງທີ່ຈະສ້າງ

ກັອບປີບົດຄວາມຫຼືຂໍ້ຄວາມຍາວໆ ແລ້ວແລ່ນສະຄຣິບ. ກ່ອງແຈ້ງເຕືອນຈະສະແດງຜົນສະຫຼຸບສາມປະໂຫຍກ. ແຕະ Copy ເພື່ອເອົາຜົນສະຫຼຸບແທນຂໍ້ຄວາມເດີມໃນຄລິບບອດ.

## ສິ່ງທີ່ຕ້ອງມີ

- iOS ຫຼື iPadOS 26 ຂຶ້ນໄປ ແລະອຸປະກອນທີ່ຮອງຮັບ Apple Intelligence. ເປີດ Apple Intelligence ໃນ Settings.
- ເປີດ Cove ໄວ້ເທິງໜ້າຈໍເພື່ອອ່ານຄລິບບອດແລະສະແດງກ່ອງແຈ້ງເຕືອນ.
- ໃຊ້ໄດ້ແບບອອບລາຍ ໂດຍບໍ່ຕ້ອງໃຊ້ຄີ API. ຂໍ້ມູນທັງໝົດຢູ່ໃນອຸປະກອນ.

ໂມເດວຂະໜາດນ້ອຍນີ້ເໝາະກັບການສະຫຼຸບ, ຂຽນຄືນ ແລະດຶງລາຍລະອຽດຈາກຂໍ້ຄວາມ. ມັນມີຂໍ້ຈຳກັດເມື່ອຕ້ອງຕອບຈາກຄວາມຮູ້ຂອງຕົນເອງ.

## ກວດວ່າໂມເດວພ້ອມໃຊ້ບໍ

```python
import cove

print(cove.ai.local.get_status())
```

`available` ມີຄ່າເປັນ true ເມື່ອໃຊ້ໄດ້. ຖ້າໃຊ້ບໍ່ໄດ້ `reason` ຈະບອກເຫດຜົນເປັນ `os` (ລະບົບຕ່ຳກວ່າລຸ້ນ 26) ຫຼື `device`. `detail` ບອກລາຍລະອຽດເພີ່ມ ເຊັ່ນ `appleIntelligenceNotEnabled` ຫຼື `modelNotReady` (ຍັງດາວໂຫຼດຢູ່). `message` ແມ່ນຂໍ້ຄວາມທີ່ເອົາໄປສະແດງໄດ້.

<a id="in-python"></a>

## ສະຄຣິບ Python

ບັນທຶກເປັນ `Scripts/summarize.py`.

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()` ແລະ `cove.copy()` ເປັນຊື່ຫຍໍ້ຂອງ `cove.data.clipboard.read()` ແລະ `cove.data.clipboard.write()`.
- `ui.alert` ສົ່ງເລກລຳດັບຂອງປຸ່ມທີ່ແຕະກັບຄືນ. 0 ແມ່ນ Copy. ຖ້າປິດກ່ອງໂດຍບໍ່ເລືອກ ຈະໄດ້ `None`.
- ສະຄຣິບໃຊ້ສະເພາະ 12,000 ຕົວອັກສອນທຳອິດ. ໂມເດວອ່ານໄດ້ຈຳກັດໃນແຕ່ລະຄັ້ງ. ຂໍ້ຄວາມທີ່ຍາວເກີນໄປຈະເກີດຂໍ້ຜິດພາດ.

<a id="in-node"></a>

## ສະຄຣິບ Node

ບັນທຶກເປັນ `Scripts/summarize.mjs`.

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## ແລ່ນສະຄຣິບ

ກັອບປີຂໍ້ຄວາມ, ສະຫຼັບມາທີ່ Cove ແລ້ວແຕະ Run ຫຼືພິມຄຳສັ່ງນີ້ໃນເທີມິນອນ.

```sh
python3 Scripts/summarize.py
```

ລະບົບອາດຖາມວ່າຈະອະນຸຍາດໃຫ້ Cove ວາງຂໍ້ຄວາມຈາກແອັບອື່ນບໍ. ແຕະ Allow Paste.

## ຄຳຕອບແບບມີໂຄງສ້າງ

`ai.local.generate_object` (ໃນ Node ໃຊ້ `ai.local.generateObject`) ສົ່ງຄຳຕອບເປັນຂໍ້ມູນຕາມ JSON Schema. ຕົວຢ່າງນີ້ດຶງລາຍການວຽກຈາກຂໍ້ຄວາມ.

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

ຄຳຕອບຈະມີໂຄງສ້າງຕາມນັ້ນສະເໝີ. `description` ຂອງແຕ່ລະພຣັອບເພີຕີຊ່ວຍຊີ້ນຳໂມເດວ.

## ບັນຫາທີ່ອາດພົບ

- `capability-unavailable` ໝາຍວ່າໃຊ້ໂມເດວຢູ່ບ່ອນນີ້ບໍ່ໄດ້. ໃຊ້ `ai.local.getStatus()` ເພື່ອເບິ່ງເຫດຜົນ.
- `needs-foreground` ເກີດເມື່ອ Cove ບໍ່ໄດ້ເປີດຢູ່ເທິງໜ້າຈໍ. ການອ່ານຄລິບບອດແລະສະແດງກ່ອງແຈ້ງເຕືອນຈຶ່ງໃຊ້ບໍ່ໄດ້ຈາກປຸ່ມວິດເຈັດ ຫຼືທາງລັດທີ່ແລ່ນເບື້ອງຫຼັງ. ໃຫ້ສົ່ງຂໍ້ຄວາມເປັນຂໍ້ມູນເຂົ້າຂອງທາງລັດ ແລະສົ່ງຜົນສະຫຼຸບເປັນການແຈ້ງເຕືອນ.
- `invalid-input` ເກີດເມື່ອຄຳສັ່ງແລະຄຳຕອບຍາວເກີນຂອບເຂດຂອງໂມເດວ ຫຼືຂໍ້ຄວາມເປັນພາສາທີ່ໂມເດວບໍ່ຮອງຮັບ (`status["languages"]` ສະແດງລາຍຊື່ພາສາທີ່ຮອງຮັບ).

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## ລອງໃຊ້ຕໍ່

- ໃນໂຟນເດີ `cove-sdk` ຂອງຕົວຢ່າງ Cove ມີສະຄຣິບພ້ອມໃຊ້ `web_summary.mjs` (ສະຫຼຸບໜ້າເວັບ ຫຼືບອກເຫດຜົນທີ່ໃຊ້ໂມເດວບໍ່ໄດ້) ແລະ `clipboard.mjs` (ຈັດຮູບແບບຂໍ້ຄວາມທີ່ກັອບປີ).
- ແປຜົນສະຫຼຸບແບບອອບລາຍດ້ວຍ [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- ອ່ານຜົນສະຫຼຸບອອກສຽງດ້ວຍ `cove.speak(text=summary)`.
- ສະຫຼຸບໜ້າເວັບດ້ວຍຄູ່ມື [ບັນທຶກໜ້າເວັບເປັນ Markdown](save-web-page.md).
