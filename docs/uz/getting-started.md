# Ishni boshlash

Birinchi Cove SDK skriptingiz bir necha daqiqa vaqt oladi: u bildirishnoma yuboradi va ovoz chiqarib salomlashadi. Sizga faqat Cove kerak, boshqa hech narsa shart emas: `cove` moduli (skriptlaringiz Cove bilan muloqot qiladigan qism) ilovaga o‘rnatilgan, shuning uchun hech narsa yuklab olish kerak bo‘lmaydi.

## Python

Cove'da ochiq bo‘lgan istalgan jildda `hello.py` nomli fayl yarating:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Muharrirning yuqori o‘ng burchagidagi ▶ (Ishga tushirish) tugmasini bosing yoki Cove terminalida `python3 hello.py` deb yozing. Birinchi marta iOS Cove'ga bildirishnoma yuborishga ruxsat berish-bermasligingizni so‘raydi: Ruxsat berish (Allow) tugmasini bosing. Shundan so‘ng bildirishnoma chiqadi va qurilmangiz "Hello from Cove" deb gapiradi.

Python'da har bir chaqiruv tugagunicha kutadi va natijani qaytaradi. Nomlarda pastki chiziqcha ishlatiladi va har bir parametr (chaqiruvga beriladigan qiymat) nom bilan beriladi: `title="..."`.

### Cove Python va Linux Python

Cove ikkita Python muhitini o‘z ichiga oladi va `cove` moduli ikkalasida ham ishlaydi:

- **Cove Python (`python3`, `pip`, ▶ Run tugmasi, notebooklar va Shortcuts)**: ilova ichida bevosita ishlaydigan Python 3.14. U millisekundlarda ishga tushadi, NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` va `apple_fm_sdk` bilan oflayn rejimda ishlaydi hamda `pip install` orqali sof Python paketlarini o‘rnatish imkonini beradi.
- **Linux Python (`python3-linux`, `pip-linux` yoki `COVE_PYTHON_DISABLE=1`)**: Cove terminal muhitidagi to‘liq Linux Python. Paketga mahalliy C/Rust kompilyatsiyasi yoki Linux tizim kutubxonalari kerak bo‘lganda, yoxud Cove jildlaridan tashqaridagi fayllar bilan ishlaganda undan foydalaning.

## JavaScript va TypeScript

`hello.mjs` nomli fayl yarating:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (Ishga tushirish) tugmasini bosing yoki terminalda `node hello.mjs` deb yozing. Node'da har bir chaqiruv Promise qaytaradi: bu JavaScript'ning «javob birozdan keyin keladi» deyish usuli. Uni kutish uchun chaqiruvdan oldin `await` yozing. Parametrlar bitta obyekt ko‘rinishida beriladi: `{ title: '...' }`. `.mjs` kengaytmasi faylning yuqori qismida `await` ishlatish imkonini beradi. `.js` faylida esa `async` funksiyasi ichida `const { notify } = require('cove')` dan foydalaning. TypeScript'ni afzal ko‘rasizmi? Faylni `hello.ts` deb nomlang: Cove uni o‘z holicha ishga tushiradi va muharrir har bir metodning turlarini biladi.

## Terminal

Cove terminalidagi istalgan dastur SDK'dan `cove call` orqali foydalanishi mumkin, shuning uchun u Bash, PHP, Ruby va Linux dasturlaridan ham ishlaydi:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` metodning to‘liq nomini va uning parametrlarini JSON (matn ko‘rinishidagi ma’lumot, masalan `{"text":"Hi"}`) sifatida qabul qiladi hamda natijani JSON ko‘rinishida chiqaradi. Natija bo‘lmasa (`null`, masalan Bekor qilish bosilganda), hech narsa chiqarmaydi. `cove methods` barcha metodlar ro‘yxatini va ulardan hozir foydalanish mumkinligini ko‘rsatadi.

## Savol berish

Dialog oynalari ham xuddi shunday ishlaydi. Ushbu skript ismingizni so‘raydi va siz bilan salomlashadi:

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

Bekor qilish (Cancel) tugmasini bossangiz, chaqiruv Python'da `None`, Node'da esa `null` qaytaradi. Bu xato hisoblanmaydi.

## Biror narsa noto‘g‘ri ketganda

Ishlamagan chaqiruv sababini ko‘rsatuvchi kod bilan xato chiqaradi:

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

Eng ko‘p uchraydigan kodlar: `permission-denied` (ruxsatni rad etgansiz; buni Sozlamalar › Ilovalar › Cove bo‘limidan o‘zgartiring) va `needs-foreground` (metod ekranda biror narsa ko‘rsatadi, shuning uchun Cove ochiq bo‘lishi kerak). Barcha kodlar, oddiy tildagi izohlar va nima qilish kerakligi: [Biror narsa noto‘g‘ri ketganda](troubleshooting.md).

## Ishga tushirishga tayyor namunalar

Cove SDK'ning har bir qismi uchun qisqa namuna skriptlar bilan birga keladi. Cove'da **File › Open Examples** ni tanlang (yoki Cove belgisini bosib turing va **Examples & Courses** ni tanlang), `cove-sdk` jildini oching, faylni oching va ▶ tugmasini bosing. [Namunalar](examples.md) sahifasida ularning barchasi, har biri nima qilishi va qanday ruxsat so‘rashi mumkinligi keltirilgan.

- `hello_device.py`: yuqoridagi skriptlar bitta faylda: qurilma ma’lumotlari, seziladigan teginish (haptic) va ovozli jumla.
- `dialogs.py`: matn maydonlari, ro‘yxatlar, sanalar, ogohlantirishlar va bannerlar.
- `notifications.py`: bosilganda skriptni qayta ishga tushiradigan tugmali bildirishnoma.
- `device_status.sh`: xuddi shu narsa bash'da, `cove call` va `jq` bilan.

Har bir namuna qurilmada mavjud bo‘lmagan funksiyani (masalan, simulyatorda kamera yo‘q) qisqa xabar bilan qayta ishlaydi, shuning uchun ularning barchasini ishga tushirishingiz mumkin.

## Keyingi qadamlar

- Bosh ekran vidjetini yarating: [Suv vidjeti](guides/water-widget.md).
- Har kuni ertalab bugungi tadbirlarni oling: [Ertalabki kun tartibi](guides/morning-agenda.md).
- Skriptni Shortcuts yoki Siri orqali ishga tushiring: [Shortcuts](guides/shortcuts.md).
- Apple'ning qurilmadagi modeli bilan Apple'ning o‘z Python paketi orqali gaplashing, huddi Mac'dagidek kod: [Apple'ning Python paketi (apple_fm_sdk)](apple-foundation-models.md).
- AI yordamchisiga skriptlarni yozdiring: Buyruqlar palitrasidan (Command Palette) **Cove SDK: Add Instructions for AI to This Project** ni ishga tushiring yoki [AI yordamchilari bilan foydalanish](ai-assistants.md) sahifasiga qarang.
- Ushbu hujjatlarni Cove ichidan oching: Buyruqlar palitrasidan yoki Help menyusidan **Cove SDK: Open Documentation** ni ishga tushiring. U hujjatlarni veb-saytda sizning tilingizda ochadi yoki oflayn bo‘lsangiz Cove ichiga o‘rnatilgan inglizcha nusxasini ko‘rsatadi.
- Barcha metodlarni ko‘ring: [Ma’lumotnoma](reference/index.md).
