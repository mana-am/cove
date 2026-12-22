# Suratdagi matndan nusxa olish

`media.photoPicker.pickSingle` bilan surat tanlaysiz, `media.scan.text` esa undagi matnni qurilmaning o‘zida o‘qiydi. O‘n qatorli skript bilan sahifa, peshlavha yoki chek suratidan nusxalashga tayyor matn olasiz.

## Skript nima qiladi?

Skriptni ishga tushirib, surat tanlang. Matn ekranga chiqariladi va almashuv buferiga nusxalanadi.

## Nimalar kerak?

- iPhone yoki iPad ekranida Cove ochiq bo‘lishi kerak, chunki surat tanlash oynasi ochiladi.
- Tizim faqat siz tanlagan suratni ulashadi, shuning uchun ruxsat kerak emas. Matn qurilmada o‘qiladi, internet ham kerak emas.

<a id="in-python"></a>

## Python skripti

`Scripts/photo_text.py` nomi bilan saqlang.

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

- `pick_single` suratni `~/Cove SDK/Photos` jildiga nusxalaydi va `{path, type, width, height, ...}` qiymatini qaytaradi. Tanlashni bekor qilsangiz, `None` qaytadi.
- `scan.text` `{text, lines}` qiymatini qaytaradi. Har bir qatorda `text`, `confidence` (0 dan 1 gacha) va `box` bor. `box` qatorning joylashuvini suratning yuqori chap burchagidan boshlab ulushlarda ifodalaydi.
- Suratlar ko‘pincha HEIC formatida bo‘ladi. `scan.text` HEIC, JPEG va PNG formatlarini o‘qiydi.

<a id="in-node"></a>

## Node skripti

`Scripts/photo-text.mjs` nomi bilan saqlang.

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

## Ishga tushirish

Skript muharririda «Ishga tushirish» tugmasini bosing yoki terminalga quyidagini kiriting:

```sh
python3 Scripts/photo_text.py
```

Cove jildida turgan suratni ham terminaldan o‘qish mumkin:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Yo‘llar mutlaq yoki Cove jildiga nisbatan yoziladi (Files ilovasida On My iPhone › Cove).

## Natijani yaxshilash

- Tillarni bilsangiz, ularni ustuvorlik tartibida ko‘rsating: `languages=["en-US", "zh-Hans"]`. Odatda tillar avtomatik aniqlanadi.
- Yirik va tiniq matn uchun `level="fast"` tezroq ishlaydi. Mayda yozuvlar uchun standart `accurate` rejimi yaxshiroq.
- Model ishonch bilan o‘qigan qatorlarnigina qoldiring: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Surat olishning boshqa usullari

- Bir nechta suratni birdan tanlash: `cove.media.photo_picker.pick(limit=0)` ro‘yxat qaytaradi (0 — cheklov yo‘q).
- Yangi surat olish: `cove.media.camera.take_photo()` birinchi safar kameradan foydalanishga ruxsat so‘raydi.
- Hujjatni skanerlash: `cove.media.scan.document()` tizim skanerini ochadi, har bir sahifani tekislaydi va sahifa tasvirlarining yo‘llarini tartib bilan qaytaradi. Har bir yo‘lni `scan.text` metodiga bering.
- Eng yangi ekran tasvirini olish: `cove.media.photo_library.get_latest(limit=1)` tanlash oynasini ochmasdan eng yangi suratlar va ekran tasvirlarini qaytaradi. Butun fotokutubxonaga kirish kerak bo‘lgani uchun tizim birinchi safar ruxsat so‘raydi.
- QR-kodlar va shtrixkodlar: `cove.media.scan.barcode_in_image(path=...)` ularni suratdan o‘qiydi.

## Yuz berishi mumkin bo‘lgan xatolar

- `needs-foreground`: tanlash oynasi uchun Cove ekranda ochiq bo‘lishi kerak. Tezkor buyruq fonda ishlasa, faylni berib, oynasiz ishlaydigan `scan.text` metodining o‘zini chaqiring.
- `invalid-input`: ko‘rsatilgan yo‘l faylga olib bormaydi. Yo‘llar mutlaq yoki Cove jildiga nisbatan yoziladi.
- `permission-denied`: kamera, hujjat skaneri yoki `photo_library.get_latest` uchun ruxsat o‘chirilganida yuz beradi. Uni Sozlamalar › Ilovalar › Cove bo‘limida yoqing.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Keyingi qadamlar

- Ishga tushirishga tayyor namuna: Cove misollaridagi `cove-sdk` jildida `photo_text.py` fayli bor. Shu yerdagi `camera_and_photos.py` suratga oladi, tasvirni Photos ilovasiga saqlaydi va eng yangi ekran tasvirini topadi.
- Matnni qisqartirish yoki tarjima qilish: [Almashuv buferidagi matnni qisqartirish](summarize-clipboard.md) va [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Natijani eslatma sifatida saqlash: [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Barcha skanerlash metodlari: [media ma’lumotnomasi](../reference/media.md#media.scan.text).
