# ສຳເນົາຂໍ້ຄວາມຈາກຮູບ

`media.photoPicker.pickSingle` ໃຫ້ທ່ານເລືອກຮູບ ແລະ `media.scan.text` ອ່ານຂໍ້ຄວາມຈາກຮູບນັ້ນໃນອຸປະກອນ. ສະຄຣິບສິບແຖວກໍແປງຮູບຖ່າຍໜ້າເອກະສານ, ປ້າຍ ຫຼືໃບຮັບເງິນເປັນຂໍ້ຄວາມທີ່ສຳເນົາໄດ້.

## ສິ່ງທີ່ຈະສ້າງ

ເອີ້ນໃຊ້ສະຄຣິບແລ້ວເລືອກຮູບ. ສະຄຣິບຈະພິມຂໍ້ຄວາມອອກມາ ແລະສຳເນົາໄວ້ໃນຄລິບບອດ.

## ສິ່ງທີ່ຕ້ອງມີ

- Cove ໃນ iPhone ຫຼື iPad ທີ່ເປີດຢູ່ເທິງໜ້າຈໍ ເພາະຕົວເລືອກຮູບເປັນໜ້າຕ່າງ.
- ຕົວເລືອກຮູບຂອງລະບົບສົ່ງໃຫ້ສະເພາະຮູບທີ່ເລືອກ ຈຶ່ງໃຊ້ໄດ້ໂດຍບໍ່ຂໍສິດ. ການອ່ານຂໍ້ຄວາມເຮັດໃນອຸປະກອນແບບອອຟລາຍ.

<a id="in-python"></a>

## ສະຄຣິບ Python

ບັນທຶກເປັນ `Scripts/photo_text.py`.

```python
import sys

import cove

photo = cove.media.photo_picker.pick_single(type="image")
if photo is None:
    sys.exit("No photo picked.")

result = cove.media.scan.text(path=photo["path"])
if not result["text"]:
    sys.exit("No text found in the photo.")

print(result["text"])
cove.copy(text=result["text"])
cove.ui.toast(text=f"Copied {len(result['lines'])} lines", style="success")
```

- `pick_single` ສຳເນົາຮູບໄປທີ່ `~/Cove SDK/Photos` ແລະຄືນ `{path, type, width, height, ...}`. ຖ້າຍົກເລີກ ຈະໄດ້ `None`.
- `scan.text` ຄືນ `{text, lines}`. ແຕ່ລະແຖວມີ `text`, `confidence` (0 ຫາ 1) ແລະ `box` ທີ່ບອກຕຳແໜ່ງໃນຮູບເປັນສັດສ່ວນຈາກມຸມຊ້າຍເທິງ.
- ຮູບມັກຢູ່ໃນຮູບແບບ HEIC. `scan.text` ອ່ານໄດ້ທັງ HEIC, JPEG ແລະ PNG.

<a id="in-node"></a>

## ສະຄຣິບ Node

ບັນທຶກເປັນ `Scripts/photo-text.mjs`.

```js
import { data, media, ui } from 'cove';

const photo = await media.photoPicker.pickSingle({ type: 'image' });
if (!photo) {
  console.error('No photo picked.');
  process.exit(1);
}

const result = await media.scan.text({ path: photo.path });
if (!result.text) {
  console.error('No text found in the photo.');
  process.exit(1);
}

console.log(result.text);
await data.clipboard.write({ text: result.text });
await ui.toast({ text: `Copied ${result.lines.length} lines`, style: 'success' });
```

## ເອີ້ນໃຊ້ສະຄຣິບ

ແຕະ Run ໃນຕົວແກ້ໄຂສະຄຣິບ ຫຼືພິມຄຳສັ່ງໃນເທີມິນັລ.

```sh
python3 Scripts/photo_text.py
```

ຮູບທີ່ມີຢູ່ໃນໂຟນເດີ Cove ແລ້ວກໍໃຊ້ຈາກເທີມິນັລໄດ້.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

ໃຊ້ເສັ້ນທາງໄຟລ໌ແບບເຕັມ ຫຼືແບບອ້າງອີງຈາກໂຟນເດີ Cove (On My iPhone › Cove ໃນແອັບ Files).

## ໃຫ້ອ່ານໄດ້ແມ່ນຂຶ້ນ

- ຖ້າຮູ້ພາສາ ໃຫ້ລະບຸຕາມລຳດັບທີ່ຕ້ອງການ ເຊັ່ນ `languages=["en-US", "zh-Hans"]`. ຕາມຄ່າເລີ່ມຕົ້ນ ລະບົບຈະກວດຫາພາສາເອງ.
- `level="fast"` ອ່ານຕົວໜັງສືໃຫຍ່ແລະຊັດໄດ້ໄວກວ່າ. ຄ່າເລີ່ມຕົ້ນ `accurate` ເໝາະກັບຕົວໜັງສືນ້ອຍ.
- ເກັບສະເພາະແຖວທີ່ໂມເດວໝັ້ນໃຈດ້ວຍ `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## ວິທີອື່ນໃນການເອົາຮູບ

- ເລືອກຫຼາຍຮູບພ້ອມກັນດ້ວຍ `cove.media.photo_picker.pick(limit=0)`. ຜົນທີ່ໄດ້ເປັນລາຍການ (0 ໝາຍເຖິງບໍ່ຈຳກັດຈຳນວນ).
- ຖ່າຍຮູບໃໝ່ດ້ວຍ `cove.media.camera.take_photo()`. ເທື່ອທຳອິດຈະຂໍສິດໃຊ້ກ້ອງ.
- ສະແກນເອກະສານດ້ວຍ `cove.media.scan.document()`. ຕົວສະແກນຂອງລະບົບຈະປັບໜ້າໃຫ້ຊື່ ແລະຄືນເສັ້ນທາງໄຟລ໌ຮູບຕາມລຳດັບໜ້າ. ສົ່ງແຕ່ລະເສັ້ນທາງໃຫ້ `scan.text`.
- ດຶງຮູບແລະຮູບຈັບໜ້າຈໍຫຼ້າສຸດດ້ວຍ `cove.media.photo_library.get_latest(limit=1)` ໂດຍກົງ. ລະບົບຈະຂໍສິດເຂົ້າເຖິງຄັງຮູບທັງໝົດໃນເທື່ອທຳອິດ.
- ອ່ານລະຫັດ QR ແລະບາໂຄດຈາກຮູບດ້ວຍ `cove.media.scan.barcode_in_image(path=...)`.

## ບັນຫາທີ່ອາດພົບ

- `needs-foreground` ຕົວເລືອກຮູບຕ້ອງໃຫ້ Cove ຢູ່ເທິງໜ້າຈໍ. ຖ້າເອີ້ນທາງລັດເບື້ອງຫຼັງ ໃຫ້ສົ່ງໄຟລ໌ເຂົ້າ `scan.text` ໂດຍກົງ ເພາະເມທອດນີ້ໃຊ້ໄດ້ໂດຍບໍ່ເປີດໜ້າຕ່າງ.
- `invalid-input` ເສັ້ນທາງບໍ່ໄດ້ຊີ້ໄປຫາໄຟລ໌. ໃຊ້ເສັ້ນທາງແບບເຕັມ ຫຼືແບບອ້າງອີງຈາກໂຟນເດີ Cove.
- `permission-denied` ເກີດເມື່ອປິດສິດໃຊ້ກ້ອງ, ຕົວສະແກນເອກະສານ ຫຼື `photo_library.get_latest`. ເປີດສິດໃນ Settings › Apps › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## ຂັ້ນຕໍ່ໄປ

- ລອງ `photo_text.py` ໃນໂຟນເດີ `cove-sdk` ຂອງ Examples ໃນ Cove. `camera_and_photos.py` ໃນໂຟນເດີດຽວກັນຖ່າຍຮູບ, ບັນທຶກຮູບລົງ Photos ແລະຊອກຫາຮູບຈັບໜ້າຈໍຫຼ້າສຸດ.
- ສະຫຼຸບ ຫຼືແປຂໍ້ຄວາມດ້ວຍ [ສະຫຼຸບຄລິບບອດ](summarize-clipboard.md) ແລະ [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- ບັນທຶກຜົນເປັນລາຍການເຕືອນດ້ວຍ [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- ເບິ່ງເມທອດສະແກນທັງໝົດໃນ [ເອກະສານອ້າງອີງ media](../reference/media.md#media.scan.text).
