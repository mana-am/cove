# Skriptlarni Shortcuts va havolalar orqali ishga tushirish

Cove’ning Shortcuts amallari Python, Node yoki shell skriptlarini Cove’ni ochmasdan ishga tushiradi. `shortcuts.getInput` va `shortcuts.setOutput` matnni qabul qilish va qaytarish uchun ishlatiladi. `shortcuts.run` skriptdan yorliqni ishga tushiradi, `cove://run` havolalari esa skriptni istalgan joydan ishga tushirish imkonini beradi.

## Shortcuts’dagi Cove amallari

| Amal | Vazifasi |
| --- | --- |
| **Run Python Code** | Siz kiritgan kodni Cove’ni ochmasdan Cove Python’da ishlatadi. Arguments qiymatlari `sys.argv[1:]` orqali uzatiladi. Kod chiqargan matnni qaytaradi. |
| **Run Python Script** | Cove jildidagi `.py` faylini, masalan, `Scripts/report.py` ni Cove’ni ochmasdan ishga tushiradi. Arguments qiymatlari `sys.argv[1:]` orqali uzatiladi. |
| **Run Shell Command** | Buyruqni Cove’ni ochmasdan, Cove’ning Linux muhitida va Cove jildida bajaradi. Input qiymati standart kirish oqimiga uzatiladi. Node (`node Scripts/tool.mjs`), Bash va boshqa tillar uchun ishlating. |
| **Run Command in Cove** | Cove’ni ochadi va buyruqni yangi terminalda bajaradi. Natijani terminalda ko‘rasiz. |

Barcha amallar shaxsiy avtomatlashtirishlarda va Siri orqali ishlaydi. Dastlabki uchtasida Stop if It Fails parametrini yoqish mumkin. Shunda skript xato bilan tugasa, yorliq to‘xtaydi.

## Kirish va chiqish qiymatlari

`shortcuts.getInput()` yorliq skriptga uzatgan matnni, ya’ni **Run Shell Command** amalining Input qiymatini qaytaradi. Skript Shortcuts orqali ishga tushmagan bo‘lsa, `None` (Node’da `null`) qaytaradi. Python amallarida matnni Arguments orqali uzating va `sys.argv` dan o‘qing.

`shortcuts.setOutput` amal qaytaradigan qiymatni belgilaydi. Shu qiymat skript ekranga chiqargan matn o‘rnida ishlatiladi. Matn o‘z holicha, ro‘yxat va obyektlar esa JSON matni sifatida qaytadi. Skriptni Shortcuts ishga tushirmagan bo‘lsa, false qaytadi.

Quyidagi Python skriptini **Run Shell Command** amalida `python3 Scripts/words.py` buyrug‘i bilan bajaring va Input maydoniga matn kiriting.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Yorliq `{"words": 12, "characters": 64}` qiymatini oladi. Qiymatlarni o‘qish uchun Get Dictionary from Input amalidan foydalaning.

Shu ishni Node’da `node Scripts/words.mjs` buyrug‘i bilan bajaring.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bash’da terminal buyrug‘i orqali quyidagicha bajaring.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Oynasiz nimalar ishlaydi

Yuqoridagi amallar, vidjet tugmalari va x-callback-url havolalari skriptni Cove’ni ochmasdan ishga tushiradi. Bunday holatda quyidagilarni hisobga oling.

- Oyna talab qilmaydigan metodlar ishlaydi. Bularga bildirishnomalar, taqvim, eslatmalar, kontaktlar, fayllar, Keychain, iCloud, `web.evaluate`, qurilmadagi model va vidjetlar kiradi.
- Ekranda nimadir ko‘rsatadigan yoki Cove ochiq bo‘lishini talab qiladigan metodlar `needs-foreground` xatosini beradi. Bularga `ui.*`, tanlash oynalari, kamera, ulashish oynasi, almashish buferini o‘qish, joriy joylashuv, tebranish va `shortcuts.run` kiradi.
- Ruxsat faqat Cove ochiq paytda so‘raladi. Avval skriptni Cove’da bir marta ishga tushirib, so‘rovlarga javob bering, keyin uni avtomatlashtiring.
- Fonda ishlaydigan ilovalarga kamroq xotira ajratiladi. Tizim katta NumPy massivlari yoki Pandas jadvallari bilan ishlaydigan skriptlarni to‘xtatishi mumkin. Bunday skriptlar uchun **Run Command in Cove** amalini ishlating.

Oldindan tekshirib ko‘ring. Oyna bo‘lmasa, `cove.app.capabilities.get()["methods"]["ui.alert"]` qiymati `{"available": false, "reason": "needs-foreground"}` bo‘ladi.

## Skriptdan yorliqni ishga tushirish

`shortcuts.run` Shortcuts ilovasini ochadi, nomi aynan mos keladigan yorliqni ishga tushiradi, Cove’ga qaytadi va natijani matn sifatida beradi. Cove ekranda ochiq bo‘lishi kerak.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Yorliq natija bermasa yoki uni to‘xtatsangiz, `None` (`null`) qaytadi. Shortcuts’dan Cove’ga qaytilmasa, `timeout` soniyadan keyin (standart qiymati 300) `timeout` xatosi yuz beradi. `shortcuts.open(name="Log Water")` yorliqni faqat ko‘rsatadi.

## Skriptni havola orqali ishga tushirish

Istalgan ilova, veb-sahifa yoki yorliq (Open URLs amali orqali) Cove jildidagi skriptni ishga tushira oladi.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` Cove jildiga nisbatan yoki mutlaq yo‘lni bildiradi. Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby va shell skriptlari ishlaydi.
- Har bir `arg` alohida argument bo‘ladi (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` orqali uzatilgan matnni skript `cove.context["input"]` dan oladi.
- Cove ochilib, skriptni yangi terminalda ishga tushiradi. Birinchi safar Run, Always Allow yoki Cancel variantlarini taklif qiladi. Bunday havolani istalgan veb-sahifa ocha oladi. Shu usulda faqat ishonchli skriptlarni ishga tushirishga ruxsat bering.

Terminalni ochmasdan skriptni ishga tushirish va natijani olish uchun x-callback-url shaklidan foydalaning.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Skript 0 holat kodi bilan tugasa, Cove `x-success` manzilini `result=<what it printed>` bilan ochadi. Aks holda `x-error` manzilini `errorMessage` va `errorCode` bilan ochadi.

## Skript qayerdan ishga tushirilganini aniqlash

`cove.context` (Python) va `context` (Node) skript qanday ishga tushirilganini bildiradi. Skriptni qo‘lda yoki Shortcuts amali orqali ishga tushirsangiz, qiymat `{}` bo‘ladi. Shortcuts amalida kirish qiymatini `shortcuts.getInput()` bilan o‘qing.

| `source` | Ishga tushirish manbasi | Kontekstdagi boshqa maydonlar |
| --- | --- | --- |
| `link` | `cove://run` havolasi | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run` havolasi | `url`, `input` |
| `notification` | `run` bilan yuborilgan bildirishnoma bosilgan | `notification`: `{id, action}` (`open` yoki tugma identifikatori) |
| `widget` | vidjet tugmasi yoki yangilash skripti | `widget` (vidjet identifikatori), `action` (`button` yoki `refresh`) |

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

Kontekst `COVE_CONTEXT` muhit o‘zgaruvchisida JSON sifatida saqlanadi, shuning uchun uni shell skriptlari va boshqa tillardagi dasturlar ham o‘qiy oladi.

## Qanday muammolar chiqishi mumkin

- Amal natija qaytarmasa, skript matn chiqarmagan va `setOutput` ni chaqirmagan. Nima bo‘lganini Cove’dagi Recent Runs bo‘limida ko‘ring. U vidjet sifatida ham mavjud.
- `needs-foreground` — skript Cove ekranda ochiq bo‘lishini talab qiladigan metodni ishlatgan. Yuqoridagi ro‘yxatga qarang.
- `permission-denied` — ruxsat berilmagan. Uni Settings › Apps › Cove bo‘limida yoqing.
- Havola hech narsa qilmasa, `script` yo‘li Cove jildida mavjudligini tekshiring. Cancel tugmasi bosilgan bo‘lishi ham mumkin.

## Keyingi qadamlar

- Cove misollaridagi `cove-sdk` jildida tayyor skriptlar bor. `shortcuts_io.sh` Run Shell Command orqali qiymat qabul qilish va qaytarishni ko‘rsatadi. `run_from_link.py` esa skriptni `cove://run` havolasi va Spotlight elementi orqali ishga tushirishni hamda `cove.context` qiymatini ko‘rsatadi.
- [Ertalabki kun tartibi](morning-agenda.md) har kuni avtomatik ishga tushadi.
- [Veb-sahifani Markdown shaklida saqlash](save-web-page.md) Safari’ning ulashish menyusidan yorliq orqali ishlaydi.
- Ruxsatlar, fon rejimi va xatolar haqida batafsil o‘qing. [Tushunchalar](../concepts.md).
