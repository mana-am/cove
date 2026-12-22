# Almashuv buferidagi matnni qurilmadagi model bilan qisqartirish

`ai.local.generate` so‘rovga Apple’ning qurilmadagi modeli orqali javob beradi. Skript nusxalagan matningizni o‘qiydi, qisqacha mazmunini yozadi va uni almashuv buferiga qaytaradi. Bularning barchasi qurilmada, internetsiz bajariladi.

## Nima yaratasiz

Maqola yoki uzun xabarni nusxalab, skriptni ishga tushiring. Muloqot oynasida uch jumlalik xulosa chiqadi. «Nusxalash» tugmasini bossangiz, buferdagi matn o‘rniga xulosa yoziladi.

## Nimalar kerak

- iOS yoki iPadOS 26 yoki undan yangi versiya, Apple Intelligence’ni qo‘llaydigan qurilma va Sozlamalarda yoqilgan Apple Intelligence.
- Cove ekranda ochiq bo‘lishi kerak. Bu buferni o‘qish va muloqot oynasini ko‘rsatish uchun zarur.
- Internet ham, API kaliti ham kerak emas. Hech qanday ma’lumot qurilmadan chiqmaydi.

Model kichik. U matnni qisqartirish, qayta yozish va kerakli tafsilotlarni ajratishda yaxshi ishlaydi. Tashqi faktlarga oid savollarga javob berishda imkoniyati cheklangan.

## Model mavjudligini tekshiring

```python
import cove

print(cove.ai.local.get_status())
```

Model ishlatishga tayyor bo‘lsa, `available` qiymati true bo‘ladi. Aks holda `reason` sababni ko‘rsatadi: `os` (tizim versiyasi 26 dan eski) yoki `device`. `detail` batafsilroq ma’lumot beradi, masalan, `appleIntelligenceNotEnabled` yoki `modelNotReady` (model hali yuklanmoqda). `message` foydalanuvchiga ko‘rsatish mumkin bo‘lgan jumla.

<a id="in-python"></a>

## Python skripti

Uni `Scripts/summarize.py` nomi bilan saqlang.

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

- `cove.paste()` va `cove.copy()` mos ravishda `cove.data.clipboard.read()` va `cove.data.clipboard.write()` metodlarining qisqa nomlari.
- `ui.alert` bosilgan tugmaning indeksini qaytaradi. 0 «Nusxalash» tugmasiga mos keladi. Oyna hech narsa tanlanmasdan yopilsa, `None` qaytadi.
- Matnning dastlabki 12 000 belgisi olinadi. Model bir safar cheklangan hajmdagi matnni o‘qiy oladi. Juda uzun matnlar xatoga olib keladi.

<a id="in-node"></a>

## Node skripti

Uni `Scripts/summarize.mjs` nomi bilan saqlang.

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

## Skriptni ishga tushiring

Matnni nusxalang, Cove’ga o‘ting va «Ishga tushirish» tugmasini bosing yoki terminalga quyidagini kiriting:

```sh
python3 Scripts/summarize.py
```

Tizim Cove’ga boshqa ilovadan matn joylashga ruxsat berish-bermasligingizni so‘rashi mumkin. «Joylashga ruxsat berish» tugmasini bosing.

## Tuzilmali javoblar

`ai.local.generate_object` (Node’da `ai.local.generateObject`) matn o‘rniga JSON Schema shaklidagi ma’lumotlarni qaytaradi. Masalan, xabardagi bajariladigan ishlar ro‘yxatini olish mumkin:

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

Javob har doim shu shaklda bo‘ladi. Har bir xususiyatning `description` qiymati modelga yo‘l ko‘rsatadi.

## Qanday xatolar chiqishi mumkin

- `capability-unavailable`: bu yerda modeldan foydalanib bo‘lmaydi. Sababini `ai.local.getStatus()` ko‘rsatadi.
- `needs-foreground`: buferni o‘qish va muloqot oynasini ko‘rsatish uchun Cove ekranda ochiq bo‘lishi kerak. Shu sababli skript vidjet tugmasidan yoki fonda ishlaydigan tezkor buyruqdan ishga tushmaydi. Matnni tezkor buyruqqa kirish ma’lumoti sifatida uzating va xulosani bildirishnoma orqali yuboring.
- `invalid-input`: so‘rov va javob model uchun juda uzun yoki matn model qo‘llamaydigan tilda (`status["languages"]` qo‘llanadigan tillarni ko‘rsatadi).

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Keyingi qadamlar

- Cove misollarining `cove-sdk` jildida tayyor skriptlar bor: `web_summary.mjs` (veb-sahifani qisqartiradi yoki model nega ishlamasligini tushuntiradi) va `clipboard.mjs` (nusxalangan matnni tartibga keltiradi).
- Xulosani [ai.translate.translate](../reference/ai.md#ai.translate.translate) yordamida internetsiz tarjima qiling.
- Xulosani ovoz chiqarib o‘qing: `cove.speak(text=summary)`.
- Veb-sahifalarni qisqartirish uchun [Veb-sahifani Markdown sifatida saqlash](save-web-page.md) qo‘llanmasiga qarang.
