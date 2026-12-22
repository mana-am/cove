# Biror narsa noto'g'ri ketganda

Quyida ko'rgan xabaringizni toping. Har bir bo'limda uning oddiy tildagi ma'nosi va nima qilish kerakligi tushuntirilgan.

## Xatolar qisqacha

Chaqiruv ishlamasa, skriptingiz qisqa kodli xato bilan to'xtaydi. Python va Node `CoveError` ni ko'rsatadi, terminal esa `cove: <code>: <message>` deb chiqaradi.

| Kod | Ma'nosi | Nima qilish kerak |
| --- | --- | --- |
| `permission-denied` | Siz (yoki skriptdan foydalanayotgan kishi) ruxsat berishni rad etdingiz. | Uni Settings › Apps › Cove bo'limida yoqing. [Batafsil](#permission-denied) |
| `needs-foreground` | Metod ekranda biror narsa ko'rsatadi, lekin Cove ochiq emas. | Cove ni ochib, skriptni o'sha yerda ishga tushiring. [Batafsil](#needs-foreground) |
| `capability-unavailable` | Bu qurilma yoki iOS versiyasi buni bajara olmaydi. | `cove methods` bilan tekshiring. [Batafsil](#capability-unavailable) |
| `timeout` | Juda uzoq davom etdi, shuning uchun Cove uni to'xtatdi. | Qayta urinib ko'ring yoki ko'proq vaqt bering. [Batafsil](#timeout) |
| `invalid-input` | Siz bergan qiymat yetishmayapti, xato yozilgan yoki turi noto'g'ri. | Ma'lumotnomadagi metod sahifasi bilan solishtiring. [Batafsil](#invalid-input) |
| `busy` | Hozir undan boshqa narsa foydalanmoqda. | Biroz kuting va qayta urinib ko'ring. |
| `cancelled` | Dastur chaqiruvni to'xtatdi: Ctrl+C bosildi yoki u oldinroq tugadi. | Node da har bir chaqiruvda `await` ishlating. |
| `unknown-method` | Ushbu Cove da bunday metod yo'q. | Yozilishini tekshiring yoki Cove ni yangilang. |
| `native-error` | iOS muammo haqida xabar berdi. | Xabarni o'qing: unda iOS nima degani yozilgan. |
| `needs-app` | Skript Cove tashqarisida ishlamoqda. | Uni Cove ichida ishga tushiring. [Batafsil](#needs-app) |

Muloqot oynasi yoki tanlov oynasida Cancel tugmasini bosish xato emas. Chaqiruv Python da `None`, Node da esa `null` qaytaradi, shuning uchun buni tekshiring.

<a id="permission-denied"></a>

## `permission-denied`: ruxsat bermadingiz

Cove shaxsiy ma'lumotlaringizdan (taqvimlar, eslatmalar, kontaktlar, suratlar, joylashuv, kamera, mikrofon va hokazo) foydalanishidan oldin iOS bir marta so'raydi. Agar Don't Allow tugmasini bosgan bo'lsangiz, keyingi barcha chaqiruvlar `permission-denied` bilan tugaydi va iOS boshqa so'ramaydi.

Buni tuzatish uchun Settings ilovasini oching, **Apps › Cove** bo'limiga o'ting va kerakli ruxsatni yoqing. So'ngra skriptni qayta ishga tushiring.

> Ruxsat faqat Cove ekranda ochiq turganda so'raladi. Yangi skriptni vidjet yoki Shortcuts orqali ishga tushirishdan oldin uni Cove da bir marta ishga tushirib, savollarga javob bering.

<a id="terminal-approval"></a>

## Terminal "Allow terminal programs to use …?" deb so'raydi

Cove terminalida istalgan Linux dasturi, jumladan o'zingiz o'rnatgan dasturlar ham ishlashi mumkin. Shu sababli terminal dasturi `cove call` orqali biror turdagi shaxsiy ma'lumotni (masalan, taqvimingizni) birinchi marta o'qiganda, Cove sizdan bir marta ruxsat so'raydi. Javobingiz ushbu ma'lumot turi uchun saqlab qo'yiladi.

- Cove ichidagi Python va Node skriptlari (`python3`, `node`, Run tugmasi) buni so'ramaydi. Faqat boshqa terminal dasturlari so'raydi.
- Javoblaringizni ko'rish: `cove call app.terminalAccess.list`.
- Fikringizni o'zgartirish: `cove call app.terminalAccess.reset` barcha javoblarni unutadi, shuning uchun keyingi safar yana so'raladi. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` esa faqat bittasini unutadi.

Agar rad etgan bo'lsangiz, chaqiruv `permission-denied` xatosi bilan tugaydi.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove ekranda emas

Ba'zi metodlar ekranda biror narsa ko'rsatadi: ogohlantirishlar, ro'yxatlar, tanlov oynalari, kamera, ulashish oynasi. Boshqalari esa joriy joylashuvni olish yoki buferni o'qish kabi sabablarga ko'ra Cove ekranda bo'lishini talab qiladi. Ular faqat Cove ochiq bo'lganda ishlaydi.

Vidjet tugmasidan, vidjetni yangilash skriptidan yoki Cove ni ochmaydigan Shortcuts amalidan ishga tushirilgan skriptlar oynasiz ishlaydi. U yerda bunday metodlar `needs-foreground` xatosi bilan tugaydi.

- Buning o'rniga skriptni Cove da ▶ tugmasi yoki terminal orqali ishga tushiring.
- Shortcuts da **Run Command in Cove** dan foydalaning: u avval Cove ni ochadi.
- Yoki avval tekshirib ko'rib, bildirishnoma yuborish kabi tinchroq amal bajaring. `app.capabilities.get` hozir nima ishlashini aytib beradi. [Oldingi va fon rejimi](concepts.md#foreground-and-background) bo'limiga qarang.

<a id="capability-unavailable"></a>

## `capability-unavailable`: bu qurilma buni bajara olmaydi

Metod mavjud, lekin bu qurilma yoki iOS versiyasi uni bajara olmaydi. Keng tarqalgan sabablar:

- Qurilmada kerakli apparat yo'q: iPad NFC teglarini o'qiy olmaydi yoki haptik naqshlarni ijro eta olmaydi, simulyatorda esa kamera yo'q.
- iOS juda eski: qurilmadagi AI (`ai.local`), tarjima (`ai.translate`) va budilniklar (`pim.alarm`) uchun iOS 26 yoki undan keyingi versiya kerak.
- Sozlama o'chirilgan: qurilmadagi AI uchun Settings da Apple Intelligence yoqilgan bo'lishi kerak.
- Internet yo'q: ob-havo va xaritalar uchun internet kerak.

Terminalda `cove methods` deb yozing va barcha metodlarni hamda ular hozir bu qurilmada ishlash-ishlamasligini ko'ring. Skriptda `app.capabilities.get` xuddi shu ro'yxatni sababi bilan birga qaytaradi. [Misollar](examples.md) mavjud bo'lmagan funksiyani qisqa xabar bilan o'tkazib yuboradi, shuning uchun ularning usulidan nusxa olishingiz mumkin.

<a id="timeout"></a>

## `timeout`: juda uzoq davom etdi

Skript abadiy kutib qolmasligi uchun har bir metodning vaqt chegarasi bor. Ogohlantirishlar va tanlov oynalari sizni o'n daqiqagacha kutadi; boshqa aksariyat chaqiruvlar esa 30 soniya. Ma'lumotnomadagi har bir metod sahifasida uning chegarasi ko'rsatilgan.

- Qayta urinib ko'ring: ko'pincha sekin tarmoq yoki band qurilma sabab bo'ladi.
- Veb-sahifalar (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` va iCloud yuklab olishlari `timeout` parametrini qabul qiladi: ularga ko'proq soniya bering.

<a id="invalid-input"></a>

## `invalid-input`: qiymat noto'g'ri

Parametr yetishmayapti, xato yozilgan yoki turi noto'g'ri (raqam kerak bo'lgan joyda matn berilgan). Avval quyidagilarni tekshiring:

- Nomlar: Python da pastki chiziq (`start_date`), Node da bitta obyekt ichida camelCase (`{ startDate }`) ishlatiladi, terminalda esa Node dagi kabi nomlar JSON shaklida beriladi.
- Sanalar `2026-12-15` yoki `2026-12-15T09:30` kabi matn ko'rinishida bo'ladi.
- Terminalda JSON ni yakka tirnoqlar ichiga oling: `cove call ui.toast '{"text":"Hi"}'`.

Xato xabarida parametr nomi ko'rsatiladi. [Ma'lumotnoma](reference/index.md)dagi har bir metod sahifasida uning parametrlari keltirilgan.

## Bildirishnomalar ko'rinmayapti

- Cove uchun bildirishnomalar o'chirilgan bo'lishi mumkin. Settings › Apps › Cove › Notifications bo'limini tekshiring yoki `cove call extension.notification.getStatus` buyrug'ini bajaring.
- Do Not Disturb yoki Sleep kabi Focus rejimi ularni yashirayotgan bo'lishi mumkin.
- `delay` yoki `date` berilgan bildirishnoma keyinroq keladi. `extension.notification.getPending` hali kutayotgan bildirishnomalar ro'yxatini ko'rsatadi.
- Xuddi shu `id` bilan qayta yuborish yangisini qo'shish o'rniga avvalgisini almashtiradi.

<a id="files"></a>

## Fayllarim qayerda?

SDK siz uchun yaratadigan fayllar, masalan tanlangan suratlar, skanlar, yozuvlar va veb-sahifa skrinshotlari terminalning uy papkasidagi `Cove SDK` papkasiga tushadi: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` va hokazo. Metodlar har bir faylning to'liq yo'lini qaytaradi va bu yo'l Python, Node hamda terminalda ishlaydi.

Files ilovasi bu papkani ko'rsatmaydi. Faylni saqlab qolish uchun uni Cove papkasiga yoki loyihaga ko'chiring, yoxud foydalanuvchiga `data.fileExport.save` bilan saqlash imkonini bering. Keraksiz fayllarni o'chirib tashlang.

Metodga fayl yo'lini berganingizda, to'liq yo'l eng xavfsiz hisoblanadi. Nisbiy yo'llar [Fayllar va yo'llar](concepts.md#files-and-paths) bo'limida tushuntirilgan.

<a id="needs-app"></a>

## `needs-app` yoki "No module named cove"

`cove` moduli faqat iPhone va iPad dagi Cove ichida ishlaydi.

- Kompyuterda u ishlay olmaydi: murojaat qilish uchun qurilma yo'q. Skriptni kompyuterda yozing, keyin Cove da ishga tushiring.
- `pip install cove` yoki `npm install cove` qilmang. Ular xuddi shu nomdagi boshqa odamlarning paketlari. Cove ning o'z moduli allaqachon o'rnatilgan.
- Cove terminalida Linux ning `node-linux` da u mavjud emas (`python3-linux` da bor). Cove ning `python3` yoki `node` idan, yoxud boshqa istalgan Linux dasturidan `cove call` orqali foydalaning.

## Hali ham muammo bormi?

- `cove methods` va `cove call app.capabilities.get` buyruqlarini ishga tushirib, ular metod haqida nima deyishini ko'ring.
- Mos keladigan [misol](examples.md)ni sinab ko'ring. Agar u ishlasa, skriptingiz bilan solishtiring.
- Bizdan so'rang: [Qo'llab-quvvatlash](https://coveide.app/support/).
