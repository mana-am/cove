# ເລີ່ມຕົ້ນ

ສະຄຣິບ Cove SDK ທຳອິດຂອງທ່ານໃຊ້ເວລາພຽງບໍ່ເທົ່າໃດນາທີ: ມັນຈະສົ່ງການແຈ້ງເຕືອນ ແລະ ເວົ້າຄຳວ່າສະບາຍດີອອກມາເປັນສຽງ. ທ່ານຕ້ອງການພຽງແຕ່ Cove ເທົ່ານັ້ນ: ໂມດູນ `cove` (ສ່ວນໜຶ່ງຂອງ Cove ທີ່ສະຄຣິບຂອງທ່ານໃຊ້ສື່ສານ) ແມ່ນມີຢູ່ໃນຕົວແລ້ວ, ສະນັ້ນຈຶ່ງບໍ່ຈຳເປັນຕ້ອງຕິດຕັ້ງຫຍັງເພີ່ມ.

## Python

ສ້າງໄຟລ໌ຊື່ `hello.py` ໃນໂຟນເດີໃດກໍໄດ້ທີ່ທ່ານເປີດຢູ່ໃນ Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

ກົດ ▶ (Run) ຢູ່ມຸມຂວາເທິງຂອງຕົວແກ້ໄຂ, ຫຼືພິມ `python3 hello.py` ໃນ terminal ຂອງ Cove. ໃນຄັ້ງທຳອິດ, iOS ຈະຖາມວ່າ Cove ສາມາດສົ່ງການແຈ້ງເຕືອນໄດ້ຫຼືບໍ່: ໃຫ້ແຕະ ອະນຸຍາດ (Allow). ຈາກນັ້ນການແຈ້ງເຕືອນຈະປະກົດຂຶ້ນ, ແລະອຸປະກອນຂອງທ່ານຈະເວົ້າວ່າ "Hello from Cove".

ໃນ Python ທຸກໆການເອີ້ນໃຊ້ຈະລໍຖ້າຈົນກວ່າຈະສຳເລັດແລ້ວຈຶ່ງສົ່ງຜົນລັບກັບຄືນມາ. ຊື່ຕ່າງໆຈະໃຊ້ເຄື່ອງໝາຍຂີດກ້ອງ, ແລະທຸກໆພາຣາມິເຕີ (ຄ່າທີ່ທ່ານສົ່ງໃຫ້ການເອີ້ນໃຊ້) ແມ່ນມີຊື່ກຳກັບ: `title="..."`.

### Cove Python ແລະ Linux Python

Cove ປະກອບມີສະພາບແວດລ້ອມ Python ສອງແບບ, ແລະໂມດູນ `cove` ສາມາດເຮັດວຽກໄດ້ທັງສອງແບບ:

- **Cove Python (`python3`, `pip`, ປຸ່ມ ▶ Run, notebooks ແລະ Shortcuts)**: Python 3.14 ທີ່ເຮັດວຽກແບບ native ພາຍໃນແອັບ. ມັນເລີ່ມຕົ້ນໄດ້ພາຍໃນສ້ຽວວິນາທີ, ເຮັດວຽກແບບອອບໄລນ໌ໄດ້ພ້ອມກັບ NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` ແລະ `apple_fm_sdk` ທີ່ຕິດຕັ້ງມາພ້ອມແລ້ວ, ແລະຊ່ວຍໃຫ້ທ່ານສາມາດຕິດຕັ້ງແພັກເກັດ pure-Python ດ້ວຍ `pip install`.
- **Linux Python (`python3-linux`, `pip-linux`, ຫຼື `COVE_PYTHON_DISABLE=1`)**: Linux Python ສະບັບເຕັມພາຍໃນສະພາບແວດລ້ອມ terminal ຂອງ Cove. ໃຫ້ໃຊ້ມັນເມື່ອແພັກເກັດຕ້ອງການການຄອມໄພລ໌ C/Rust ແບບ native ຫຼືໄລບຣາຣີລະບົບ Linux, ຫຼືເມື່ອເຮັດວຽກກັບໄຟລ໌ທີ່ຢູ່ນອກໂຟນເດີຂອງ Cove.

## JavaScript ແລະ TypeScript

ສ້າງໄຟລ໌ຊື່ `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

ກົດ ▶ (Run), ຫຼືພິມ `node hello.mjs` ໃນ terminal. ໃນ Node ທຸກໆການເອີ້ນໃຊ້ຈະສົ່ງຄືນ Promise: ເຊິ່ງເປັນວິທີຂອງ JavaScript ໃນການບອກວ່າ "ຄຳຕອບຈະມາໃນອີກບໍ່ດົນ". ໃຫ້ຂຽນ `await` ໄວ້ທາງໜ້າການເອີ້ນໃຊ້ເພື່ອລໍຖ້າມັນ. ພາຣາມິເຕີຕ່າງໆແມ່ນເປັນ object ດຽວ, `{ title: '...' }`. ນາມສະກຸນ `.mjs` ຊ່ວຍໃຫ້ທ່ານສາມາດໃຊ້ `await` ຢູ່ສ່ວນເທິງສຸດຂອງໄຟລ໌ໄດ້. ໃນໄຟລ໌ `.js`, ໃຫ້ໃຊ້ `const { notify } = require('cove')` ພາຍໃນຟັງຊັນ `async`. ມັກ TypeScript ບໍ? ໃຫ້ຕັ້ງຊື່ໄຟລ໌ວ່າ `hello.ts`: Cove ຈະຣັນມັນທັນທີ, ແລະຕົວແກ້ໄຂກໍຮູ້ຈັກປະເພດຂໍ້ມູນຂອງທຸກໆເມທອດ.

## Terminal

ໂປຣແກຣມໃດກໍໄດ້ໃນ terminal ຂອງ Cove ສາມາດໃຊ້ SDK ໄດ້ດ້ວຍ `cove call`, ດັ່ງນັ້ນມັນຈຶ່ງໃຊ້ໄດ້ຈາກ Bash, PHP, Ruby ແລະໂປຣແກຣມ Linux ຕ່າງໆເຊັ່ນກັນ:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` ຈະຮັບຊື່ເຕັມຂອງເມທອດ ແລະພາຣາມິເຕີຂອງມັນເປັນ JSON (ຂໍ້ມູນທີ່ຂຽນເປັນຂໍ້ຄວາມ, ເຊັ່ນ `{"text":"Hi"}`), ແລະພິມຜົນລັບອອກມາເປັນ JSON. ເມື່ອບໍ່ມີຜົນລັບ (`null`, ຕົວຢ່າງເຊັ່ນຫຼັງຈາກກົດຍົກເລີກ), ມັນຈະບໍ່ພິມຫຍັງອອກມາ. `cove methods` ຈະສະແດງລາຍຊື່ທຸກໆເມທອດ ແລະບອກວ່າສາມາດໃຊ້ງານໄດ້ໃນຕອນນີ້ຫຼືບໍ່.

## ຖາມຄຳຖາມ

ກ່ອງໂຕ້ຕອບກໍເຮັດວຽກໃນແບບດຽວກັນ. ສະຄຣິບນີ້ຈະຖາມຊື່ຂອງທ່ານ ແລະທັກທາຍທ່ານ:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

ເມື່ອທ່ານແຕະ ຍົກເລີກ (Cancel), ການເອີ້ນໃຊ້ຈະສົ່ງຄືນ `None` ໃນ Python ແລະ `null` ໃນ Node. ນັ້ນບໍ່ແມ່ນຂໍ້ຜິດພາດ.

## ເມື່ອມີບາງຢ່າງຜິດພາດ

ການເອີ້ນໃຊ້ທີ່ບໍ່ສາມາດເຮັດວຽກໄດ້ຈະແຈ້ງຂໍ້ຜິດພາດພ້ອມລະຫັດທີ່ບອກເຫດຜົນ:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

ລະຫັດທີ່ພົບເຫັນຫຼາຍທີ່ສຸດ: `permission-denied` (ທ່ານໄດ້ປະຕິເສດການອະນຸຍາດ; ປ່ຽນມັນໄດ້ໃນ Settings › Apps › Cove) ແລະ `needs-foreground` (ເມທອດດັ່ງກ່າວສະແດງບາງຢ່າງເທິງໜ້າຈໍ, ດັ່ງນັ້ນ Cove ຕ້ອງເປີດຢູ່). ທຸກໆລະຫັດ, ພ້ອມຄຳອະທິບາຍແບບເຂົ້າໃຈງ່າຍ ແລະສິ່ງທີ່ຕ້ອງເຮັດ: [ເມື່ອມີບາງຢ່າງຜິດພາດ](troubleshooting.md).

## ຕົວຢ່າງທີ່ພ້ອມໃຊ້ງານ

Cove ມາພ້ອມກັບສະຄຣິບຕົວຢ່າງສັ້ນໆສຳລັບທຸກສ່ວນຂອງ SDK. ເລືອກ **File › Open Examples** ໃນ Cove (ຫຼືແຕະຄ້າງໄວ້ທີ່ໄອຄອນຂອງ Cove ແລ້ວເລືອກ **Examples & Courses**), ເປີດໂຟນເດີ `cove-sdk`, ເປີດໄຟລ໌ແລ້ວກົດ ▶. [ຕົວຢ່າງ](examples.md) ຈະສະແດງລາຍຊື່ທັງໝົດ, ພ້ອມກັບສິ່ງທີ່ແຕ່ລະຕົວຢ່າງເຮັດ ແລະການອະນຸຍາດທີ່ມັນອາດຈະຮ້ອງຂໍ.

- `hello_device.py`: ສະຄຣິບຂ້າງເທິງທັງໝົດໃນໄຟລ໌ດຽວ: ຂໍ້ມູນອຸປະກອນ, ການສັ່ນເຕືອນທີ່ຮູ້ສຶກໄດ້, ແລະປະໂຫຍກທີ່ເວົ້າອອກສຽງ.
- `dialogs.py`: ຊ່ອງປ້ອນຂໍ້ຄວາມ, ລາຍການ, ວັນທີ, ການແຈ້ງເຕືອນ ແລະແບນເນີ.
- `notifications.py`: ການແຈ້ງເຕືອນທີ່ມີປຸ່ມກົດເຊິ່ງຈະຣັນສະຄຣິບອີກຄັ້ງເມື່ອທ່ານແຕະໃສ່ມັນ.
- `device_status.sh`: ແບບດຽວກັນຈາກ bash, ດ້ວຍ `cove call` ແລະ `jq`.

ແຕ່ລະຕົວຢ່າງຈະຈັດການກັບຟີເຈີທີ່ອຸປະກອນບໍ່ມີ (ຕົວຢ່າງເຊັ່ນ simulator ບໍ່ມີກ້ອງຖ່າຍຮູບ) ດ້ວຍຂໍ້ຄວາມສັ້ນໆ, ດັ່ງນັ້ນທ່ານຈຶ່ງສາມາດຣັນພວກມັນໄດ້ທັງໝົດ.

## ຂັ້ນຕອນຕໍ່ໄປ

- ສ້າງ widget ໜ້າຈໍຫຼັກ: [Widget ດື່ມນ້ຳ](guides/water-widget.md).
- ຮັບກິດຈະກຳຂອງມື້ນີ້ທຸກໆເຊົ້າ: [ກຳນົດການຕອນເຊົ້າ](guides/morning-agenda.md).
- ຣັນສະຄຣິບຈາກ Shortcuts ຫຼື Siri: [Shortcuts](guides/shortcuts.md).
- ສື່ສານກັບໂມເດວເທິງອຸປະກອນຂອງ Apple ດ້ວຍແພັກເກັດ Python ຂອງ Apple ເອງ, ເຊິ່ງເປັນໂຄ້ດດຽວກັນກັບເທິງ Mac: [ແພັກເກັດ Python ຂອງ Apple (apple_fm_sdk)](apple-foundation-models.md).
- ໃຫ້ຜູ້ຊ່ວຍ AI ຂຽນສະຄຣິບໃຫ້ທ່ານ: ຣັນ **Cove SDK: Add Instructions for AI to This Project** ຈາກ Command Palette, ຫຼືເບິ່ງ [ການໃຊ້ງານກັບຜູ້ຊ່ວຍ AI](ai-assistants.md).
- ເປີດເອກະສານເຫຼົ່ານີ້ຈາກ Cove: ຣັນ **Cove SDK: Open Documentation** ຈາກ Command Palette ຫຼືເມນູ Help. ມັນຈະເປີດພວກມັນຢູ່ໃນເວັບໄຊເປັນພາສາຂອງທ່ານ, ຫຼືສະບັບພາສາອັງກິດທີ່ມີຢູ່ໃນຕົວ Cove ເມື່ອທ່ານອອບໄລນ໌.
- ເບິ່ງທຸກໆເມທອດ: [ເອກະສານອ້າງອີງ](reference/index.md).
