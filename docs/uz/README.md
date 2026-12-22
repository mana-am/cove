# Cove SDK

Bir necha qator kod bilan iPhone yoki iPad'ingizga turli vazifalarni bajartiring: har tonggi eslatma, tugmali vidjet, rasmdagi matn. Cove SDK Cove'ning ichiga o'rnatilgan. Hech narsa o'rnatish shart emas, oflayn ishlaydi va Python, Node hamda terminalda bir xil ko'rinishga ega.

## Nimalar yaratish mumkin

Bularning har biri nusxalab olishga tayyor, to'liq skriptli qisqa yo'riqnomadir.

- **[Tugmali vidjet](guides/water-widget.md)**: Cove'ni ochmasdan, Asosiy ekrandan ichilgan suv stakanlarini sanang.
- **[Bir bildirishnomada kuningiz](guides/morning-agenda.md)**: Har tong taqvimingizdagi bugungi tadbirlar.
- **[Rasmdan matn olish](guides/photo-ocr.md)**: Rasmni tanlang va undagi matnni nusxalang.
- **[Nusxalangan matnni qisqartirish](guides/summarize-clipboard.md)**: Apple'ning qurilmadagi bepul va maxfiy AI modeli.
- **[Veb-sahifani saqlash](guides/save-web-page.md)**: Istalgan maqolani toza Markdown ko'rinishida saqlang.
- **[Safari va Ulashish oynasi](guides/safari-and-share.md)**: Safari'da foydalanuvchi skriptlarini ishga tushiring va sahifa, matn yoki rasmlarni Cove'ga yuboring.
- **[Shortcuts yoki Siri orqali ishga tushirish](guides/shortcuts.md)**: Kirish ma'lumotini yuboring va natijani qaytarib oling.
- **[Men qayerdaman va ob-havo](guides/location-weather.md)**: Manzilingiz, ob-havo ma'lumoti va yaqin atrofdagi qahvaxona.
- **[Tayyor namunalar](examples.md)**: Qurilmangizda allaqachon mavjud. Birini oching va Ishga tushirish tugmasini bosing.

## Birinchi skriptingiz

Bu bir daqiqadan kamroq vaqt oladi. Cove'ni oching, `hello.py` (yoki Node uchun `hello.mjs`) nomli yangi fayl yarating va quyidagini joylashtiring:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
```

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
```

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
```

Muharrirning yuqori o'ng burchagidagi ▶ (Ishga tushirish) tugmasini bosing. Birinchi marta iOS Cove'ga bildirishnoma yuborishga ruxsat berish-bermasligingizni so'raydi: Ruxsat berish tugmasini bosing. Bildirishnoma paydo bo'ladi va qurilmangiz salomlashadi.

SDK chaqiruvi shundan iborat: nom (masalan, `notify`) va bir nechta qiymatlar (masalan, sarlavha). [Boshlash](getting-started.md) bo'limida savol va javob bilan bir qadam oldinga o'tamiz.

## U nimalar qila oladi

- Bildirishnomalar, Asosiy ekran vidjetlari, Live Activities va Spotlight qidiruvi.
- Taqvimlaringiz, eslatmalar va kontaktlar, joylashuvingiz, xaritalar, budilnik va taymerlar, ob-havo va Salomatlik.
- Rasmlar va kamera, matn va QR kodlarni o'qish, gapirish va tinglash, ovoz ijro etish va yozib olish.
- Vaqtinchalik xotira, parollar va kalitlar uchun Keychain, fayl tanlagich va iCloud Drive.
- Ekranda ogohlantirishlar, ro'yxatlar, sana tanlagichlar, fayllarni oldindan ko'rish va veb-sahifalar.
- Shortcuts va Siri, skriptlaringizni ishga tushiruvchi havolalar hamda Apple'ning qurilmadagi AI va tarjimasi.

Hamma narsa qurilmangizda ishlaydi. Cove'ning orasida hech qanday server yo'q: agar o'z skriptingiz ularni biror joyga yubormasa, taqvimingiz, rasmlaringiz va joylashuvingiz hech qachon iPhone yoki iPad'ingizdan tashqariga chiqmaydi.

## Siz duch keladigan atamalar

- **Method**: SDK bajara oladigan bitta amal, masalan `pim.calendar.getEvents` (taqvim tadbirlarini o'qish). Oxirgi nuqtadan oldingi qism uning guruhidir: shaxsiy ma'lumotlar uchun `pim`, rasm va ovoz uchun `media` va hokazo.
- **Parameter**: metodga beriladigan qiymat, masalan bildirishnomaning `title` qiymati.
- **Permission**: Cove taqvim, rasm, joylashuv va boshqa shaxsiy ma'lumotlardan foydalanishidan oldin iOS sizdan bir marta ruxsat so'raydi. Javobingizni keyinroq Sozlamalar › Ilovalar › Cove bo'limida o'zgartirishingiz mumkin.
- **JSON**: ma'lumotlarni matn ko'rinishida yozishning oddiy usuli, masalan `{"title": "Hi"}`. Terminal undan parametrlar va natijalar uchun foydalanadi.
- **Promise va await**: Node'da chaqiruv Promise qaytaradi, bu "javob birozdan keyin keladi" degan ma'noni anglatadi. Uni kutish uchun chaqiruv oldidan `await` yozing.

## Keyingi qadamlar

- [Boshlash](getting-started.md): Python, Node va terminaldagi ilk skriptlaringiz, qadamma-qadam.
- [Namunalar](examples.md): tayyor skriptlar, ularning har biri nima qilishi va qanday ochilishi.
- [Biror narsa noto'g'ri ketganda](troubleshooting.md): har bir xatoning sodda tushuntirishi va nima qilish kerakligi.
- [AI yordamchilar bilan foydalanish](ai-assistants.md): ChatGPT, Claude, Codex yoki Cursor siz uchun Cove skriptlarini yozib bersin.
- [Tushunchalar](concepts.md): chaqiruvlar, ruxsatlar, fon rejimi va fayllar qanday ishlashi.
- [Scriptable'dan o'tish](from-scriptable.md): har bir Scriptable API'si va uning o'rniga Cove'da nimadan foydalanish kerakligi.
- [Pythonista'dan o'tish](from-pythonista.md): Cove'dagi Pythonista modullari, nima ishlaydi va nima ishlamaydi.
- [Apple'ning Python paketi (apple_fm_sdk)](apple-foundation-models.md): Apple'ning qurilmadagi modeli uchun Cove'ga o'rnatilgan rasmiy paketi: suhbatlar, striming va vositalar, Mac'dagi bilan bir xil kod.
- [Ma'lumotnoma](reference/index.md): har bir metod, Python, Node va terminalda qo'llanilishi hamda misoli bilan.

Cove'dan ushbu hujjatlarni ochish uchun Yordam menyusidan yoki Buyruqlar palitrasidan (Cove'ning barcha buyruqlarining qidiruvli ro'yxati; klaviaturada ⇧⌘P) **Cove SDK: Open Documentation** buyrug'ini ishga tushiring. U ushbu veb-saytda sizning tilingizda ochiladi. Oflayn bo'lganingizda foydalanish uchun inglizcha nusxasi Cove'ning ichiga o'rnatilgan.
