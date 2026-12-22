# Tushunchalar

Ushbu sahifada Cove SDK qanday ishlashi tushuntiriladi: chaqiruv qanday oʻtadi, nima xato ketishi mumkin, qaysi ruxsatlar kerak, orqa fonda nima ishlaydi va fayllar qayerga tushadi. Uni bir marta oʻqib chiqing; qoʻllanmalar va maʼlumotnoma shu asosda qurilgan.

## Chaqiruv qanday ishlaydi

Har bir metodning bitta toʻliq nomi bor, masalan `pim.calendar.getEvents`. Cove ushbu metodlarning yagona jadvalini saqlaydi. Python, Node va terminal bir xil jadvalga murojaat qiladi, shuning uchun bir xil metod hamma joyda bir xilda ishlaydi.

- **Python** (Cove Python: Cove terminalidagi `python3`, Run tugmasi, bloknotlar, Shortcuts amallari): `import cove`. Chaqiruv tugagunicha kutadi va natijani qaytaradi. Nomlarda pastki chiziq ishlatiladi (`cove.pim.calendar.get_events`) va har bir parametr nomlanadi (`start_date="2026-12-15"`). Chaqiruv kutayotganda boshqa Python oqimlari ishlashda davom etadi.
- **Node** (Cove Node: Cove terminalidagi `node` va Run tugmasi): `import { pim } from 'cove'` yoki `const { pim } = require('cove')`. Chaqiruv Promise qaytaradi. Nomlarda camelCase ishlatiladi va parametrlar bitta obyekt sifatida beriladi (`{ startDate: '2026-12-15' }`).
- **Terminal**: `cove call <method> '<json>'` natijani `jq` uchun tayyor JSON koʻrinishida chiqaradi; natija null boʻlganda (Bekor qilish, hech narsa topilmaganda) hech narsa chiqarmaydi, shuning uchun `[ -z "$answer" ]` buni aniqlaydi. U istalgan til va istalgan Linux dasturidan ishlaydi. Chaqiruv muvaffaqiyatli boʻlsa 0, xato boʻlsa 1, metod nomi yoki parametrlar notoʻgʻri boʻlsa 2 va Ctrl+C bosilgandan keyin 130 kodi bilan yakunlanadi. Ikkita qisqa buyruq: `cove notify "Title" "Text"` va `cove methods`.

Parametrlar va natijalar JSON formatida — maʼlumotlarni matn koʻrinishida yozishning oddiy usuli: matn, sonlar, true va false, roʻyxatlar va obyektlar. Sanalar ISO 8601 matni koʻrinishida boʻladi, masalan `2026-12-15` yoki `2026-12-15T09:30` (vaqt mintaqasisiz mahalliy vaqt).

Eng koʻp ishlatiladigan metodlarning Python va Nodeʼda qisqa nomlari bor: `cove.notify`, `cove.speak`, `cove.copy` va `cove.paste`.

`cove` moduli Cove bilan birga keladi va doimo ilovaga mos boʻladi. `cove` nomli paketni `pip install` yoki `npm install` qilmang; baribir Coveʼning oʻz moduli birinchi topiladi. Agar sizdagi Cove moduldagi kerakli metoddan yangiroq boʻlsa, uni nomi bilan chaqiring: Pythonʼda `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})`, Nodeʼda `call('pim.calendar.getEvents', { startDate: '2026-12-15' })`.

Modul faqat iPhone va iPadʼdagi Cove ichida ishlaydi (`python3`, `python3-linux` va Cove `node`). Kompyuterda yoki Linuxʼdagi `node-linux` muhitida u `needs-app` xatosini beradi. Boshqa Linux dasturlari `cove call` dan foydalanishi mumkin.

<a id="errors"></a>

## Xatolar

Ishlamagan chaqiruv Pythonʼda `cove.CoveError` va Nodeʼda `CoveError` xatosini chiqaradi. Terminalda `cove call` buyrugʻi `cove: <code>: <message>` deb chiqaradi. Xatoda `code`, xabar va keyinroq qayta urinish natija berishi mumkinligini bildiruvchi `retryable` mavjud.

| Kod | Nima sodir boʻldi | Qayta urinish mumkinmi |
| --- | --- | --- |
| `permission-denied` | Foydalanuvchi ruxsat bermadi (tizim ruxsati yoki terminalga kirish). | yoʻq |
| `needs-foreground` | Cove ekranda ochiq boʻlishi kerak, lekin ochiq emas (vidjet tugmasi, orqa fonda ishga tushgan Shortcuts). | ha |
| `capability-unavailable` | Ushbu qurilma yoki tizim buni bajara olmaydi: kamera yoʻq, eski iOS, Apple Intelligence oʻchiq, tarmoq yoʻq. | yoʻq |
| `invalid-input` | Parametr yetishmayapti, turi notoʻgʻri yoki qabul qilinmaydigan qiymat berilgan. | yoʻq |
| `busy` | Hozir undan boshqa narsa foydalanmoqda. | ha |
| `timeout` | Metod ruxsat berganidan koʻproq vaqt oldi. Cove uni toʻxtatdi. | ha |
| `cancelled` | Dastur uni toʻxtatdi: Ctrl+C bosildi yoki dastur oldinroq tugadi. | yoʻq |
| `unknown-method` | Ushbu Coveʼda bunday metod yoʻq. Coveʼni yangilang yoki nomini tekshiring. | yoʻq |
| `native-error` | iOS xato haqida xabar berdi. Xabarda nima boʻlgani yozilgan. | yoʻq |
| `needs-app` | Modul Coveʼdan tashqarida ishlamoqda. | yoʻq |

Har biri boʻyicha nima qilish kerakligi oddiy tilda: [Biror narsa xato ketganda](troubleshooting.md).

Foydalanuvchi bekor qilishi xato emas. Kimdir muloqot oynasida Bekor qilishni bossa, tanlagichni yoki ulashish oynasini yopsa, chaqiruv Pythonʼda `None`, Nodeʼda esa `null` qaytaradi. Doimo buni tekshiring.

```python
import cove

try:
    photo = cove.media.photo_picker.pick_single()
    if photo is None:
        print("No photo chosen.")
except cove.CoveError as error:
    if error.code == "needs-foreground":
        print("Open Cove and run this again.")
    else:
        raise
```

## Ctrl+C bilan bekor qilish

Chaqiruv kutayotganda terminalda Ctrl+C bossangiz, chaqiruv ham bekor qilinadi: ochiq muloqot oynasi yopiladi, nutq toʻxtaydi, veb-sahifa yuklanishi toʻxtaydi. Pythonʼda odatiy `KeyboardInterrupt` chiqadi. `cove call` 130 kodi bilan yakunlanadi. Node dasturi tugaganda, uning tugallanmagan chaqiruvlari bekor qilinadi.

Har bir metodning vaqt chegarasi ham bor. Vaqt tugaganda, Cove chaqiruvni bekor qiladi va u `timeout` bilan xato beradi. Muloqot oynalari va tanlagichlar oʻn daqiqagacha kutadi; boshqa aksariyat chaqiruvlar 30 soniya. Maʼlumotnomada har bir metodning chegarasi keltirilgan.

## Ruxsatlar

Shaxsiy maʼlumotlarni oʻqiydigan yoki apparat vositalaridan foydalanadigan metodlar birinchi marta tizim ruxsatini talab qiladi: Taqvimlar, Eslatmalar, Kontaktlar, Joylashuv, Rasmlar, Kamera, Mikrofon, Nutqni aniqlash, Bildirishnomalar, Harakat va fitnes, Bluetooth, Sogʻliq va Budilniklar. Maʼlumotnomada har bir metodga qaysi ruxsat kerakligi aytilgan.

- Birinchi chaqiruv tizim soʻrovini koʻrsatadi. Ushbu birinchi chaqiruvni Cove ekranda ochiq turganda bajaring, masalan skriptni muharrirdan bir marta ishga tushirib.
- Agar foydalanuvchi rad etsa, chaqiruvlar `permission-denied` bilan xato beradi. Foydalanuvchi buni Sozlamalar › Ilovalar › Cove boʻlimida oʻzgartirishi mumkin.
- Ayrim boʻlimlarda faqat soʻraydigan metod bor, masalan `pim.calendar.requestAccess`. Sizga u kerak emas: istalgan chaqiruv kerak boʻlganda oʻzi soʻraydi.

Coveʼdagi skriptlar sizniki, shuning uchun Cove har bir skript uchun qayta-qayta soʻramaydi. iOS butun Cove uchun bir marta qaror qiladi.

### Terminalning bir martalik tasdigʻi

Cove terminalida istalgan Linux dasturi, jumladan siz oʻrnatgan paketlar ham ishlashi mumkin. Shu sababli terminal dasturi (`cove call` yoki uni ishga tushiradigan dastur) birinchi marta taqvim yoki joylashuv kabi shaxsiy maʼlumotlarning bir turini oʻqiganda, Cove sizdan soʻraydi: "Terminal dasturlariga taqvimdan foydalanishga ruxsat berilsinmi?". Javobingiz ushbu turdagi maʼlumotlar uchun saqlab qolinadi.

- Cove Python va Cove Node dasturlari (`python3`, `node`, Run tugmasi) bunga muhtoj emas; faqat boshqa terminal dasturlari uchun kerak.
- Javoblaringizni `cove call app.terminalAccess.list` orqali koʻring. Qayta soʻralishi uchun ularni `cove call app.terminalAccess.reset` bilan unuting.
- Agar rad etgan boʻlsangiz, chaqiruv `permission-denied` bilan xato beradi. Savol chiqishi uchun Cove ekranda boʻlishi kerak; aks holda chaqiruv `needs-foreground` bilan xato beradi.

<a id="foreground-and-background"></a>

## Old va orqa fon

Ayrim metodlar ekranda biror narsa koʻrsatadi: muloqot oynalari, roʻyxatlar, tanlagichlar, ulashish oynasi, kamera, faylni oldindan koʻrish. Baʼzilari esa boshqa sabablarga koʻra, masalan joriy joylashuvni olish uchun Cove ekranda boʻlishini talab qiladi. Ular faqat Cove ekranda ochiq turganda ishlaydi.

Skriptlar oynasiz ham ishlashi mumkin: Coveʼni ochmaydigan Shortcuts amalidan, bosh ekrandagi vidjet tugmasidan, vidjetning yangilash skriptidan. U yerda bunday metodlar `needs-foreground` bilan xato beradi. Qolgan hamma narsa ishlaydi: bildirishnomalar, taqvim (ruxsat berilgandan keyin), vaqtinchalik xotiraga yozish, Keychain, fayllar, koʻrinmas veb-sahifalar, vidjetlar.

Chaqirishdan oldin tekshiring. `app.capabilities.get` har bir metod uchun hozir va shu yerda undan foydalanish mumkinmi yoki yoʻqligini va nega mumkin emasligini qaytaradi:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Sababi `device` (ushbu qurilmada bu yoʻq), `os` (yangiroq iOS kerak), `needs-foreground` (Cove ekranda emas) yoki `entry` (ishga tushirishning bu usulida undan foydalanib boʻlmaydi) boʻladi. Terminaldan `cove methods` xuddi shu roʻyxatni koʻrsatadi.

<a id="files-and-paths"></a>

## Fayllar va yoʻllar

SDK siz uchun yaratadigan fayllar `~/Cove SDK/<kind>` manziliga tushadi: muharrirda qaysi jild ochiq boʻlishidan qatʼi nazar, Linuxʼda doimo mavjud boʻladigan terminalning uy jildidagi (`~`) Cove SDK jildi. U ilova ichida joylashgan, shuning uchun Fayllar ilovasi uni koʻrsatmaydi: faylni saqlab qolish uchun uni Cove jildiga yoki loyihaga koʻchiring yoxud `data.fileExport.save` orqali foydalanuvchiga saqlash imkonini bering. Masalan:

- `Photos`: siz tanlagan rasmlar yoki kutubxonangizdagi eng yangi rasmlar.
- `Camera`: siz olgan rasmlar va videolar.
- `Scans`: skanerlangan hujjat sahifalari.
- `Imports`: tizim fayl tanlagichi bilan tanlagan fayllaringiz.
- `Clipboard`: vaqtinchalik xotiradan olingan rasmlar.
- `Recordings`: siz yozib olgan ovozlar.

Veb-sahifalarning skrinshotlari (`web.screenshot`) ham u yerda oʻz jildiga ega boʻladi. Metodlar har bir faylning toʻliq yoʻlini qaytaradi. Qaysi jildni ochganingizdan qatʼi nazar, bir xil yoʻl Cove Python, Cove Node va terminalda ishlaydi. Ushbu fayllar kerak boʻlmay qolganda ularni koʻchiring yoki oʻchiring.

Metodga fayl yoʻlini berganingizda:

- Toʻliq yoʻllar eng xavfsizi: Pythonʼda `os.path.abspath("notes.txt")`, Nodeʼda `path.resolve('notes.txt')`.
- Maʼlumotnomada turi `path` boʻlgan parametrlar nisbiy yoʻlni dasturning joriy jildiga nisbatan oladi (`cove call` uchun terminalning joriy jildi).
- Boshqa fayl parametrlari nisbiy yoʻlni Cove jildiga (Documents) nisbatan oʻqiydi, masalan `Scripts/water.py`. Vidjet tugmasi, bildirishnoma yoki `cove://run` havolasi orqali koʻrsatilgan skriptlar ham xuddi shunday ishlaydi.
- Terminaldan fayl faqat Linux ichida (masalan `/tmp`) emas, balki Cove ochgan jildda (masalan Coveʼning oʻz jildi yoki siz ochgan loyiha) boʻlishi kerak. Uy jildi `~` ham ishlaydi, yuqoridagi fayllar aynan oʻsha yerda joylashgan.

## Ishga tushirish qayerdan kelgani

Skriptlaringiz muharrirdan tashqaridan ham boshlanishi mumkin: havola, bosh ekran vidjetining tugmasi, bosilgan bildirishnoma yoki Shortcuts. Skript qanday boshlanganini `cove.context` (Python) yoki `context` (Node) orqali bilib oladi. U `COVE_CONTEXT` muhit oʻzgaruvchisidan oʻqiladi, shuning uchun boshqa tillardagi dasturlar ham uni oʻqiy oladi. Skriptni qoʻlda ishga tushirganingizda u boʻsh boʻladi.

| `source` | Nima ishga tushirdi | Boshqa maydonlar |
| --- | --- | --- |
| `link` | `cove://run?script=...` havolasi | `url`, `input` |
| `x-callback-url` | boshqa ilovadan `cove://x-callback-url/run?script=...` havolasi | `url`, `input` |
| `notification` | `run` bilan yuborilgan bildirishnomani bosish | `notification`: `{ id, action }` |
| `widget` | vidjet tugmasi yoki uning yangilash skripti | `widget`, `action` (`button` yoki `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Havolalar:

- `cove://run?script=Scripts/report.py&arg=today` skriptni yangi terminalda ishga tushiradi, shunda uning natijasini koʻrasiz. Koʻproq argumentlar uchun `arg` ni takrorlang; ular `sys.argv[1:]` yoki `process.argv.slice(2)` sifatida keladi.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` uni oynasiz ishga tushiradi va `result=<output>` bilan `x-success` ni ochadi (xato boʻlganda `errorMessage=` bilan `x-error` ni). x-callback-url ni tushunadigan ilovalar undan foydalanishi mumkin.
- Havola birinchi marta skript nomini koʻrsatganda, Cove uni ishga tushirish kerakmi deb soʻraydi. "Doimo ruxsat berish" ushbu skriptni eslab qoladi.

Shortcutsʼdan Coveʼning Run Shell Command, Run Python Code va Run Python Script amallari skriptingizni Coveʼni ochmasdan ishga tushiradi. Skript tezkor buyruq kirishini `shortcuts.getInput` bilan oʻqiydi va amal natijasini `shortcuts.setOutput` bilan oʻrnatadi. [Shortcuts qoʻllanmasi](guides/shortcuts.md)ga qarang.

## Nima ishlashini tekshirish

- Terminalda `cove methods` har bir metodni va undan hozir foydalanish mumkinmi-yoʻqligini roʻyxatga chiqaradi.
- `app.capabilities.get` skript ichida SDK versiyasi va tizim versiyasi bilan birga xuddi shuni beradi.
- Har bir metodning maʼlumotnoma yozuvida u qayerda ishlashi, qaysi ruxsat kerakligi, vaqt chegarasi va uni qoʻshgan Cove versiyasi aytilgan.

Coveʼning oʻzi ustida ishlayotganlar uchun: SDKʼda Cove manba kodining `sdk/tests` qismida oʻz-oʻzini tekshirish testi mavjud. U simulyatorda Python, Node va terminalda iloji boricha barcha metodlarni ishga tushiradi va faqat inson tekshirishi mumkin boʻlgan tekshiruvlar roʻyxatini chiqaradi.
