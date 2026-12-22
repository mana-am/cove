# Хуулсан текстийг төхөөрөмж дээрх загвараар хураангуйлах

`ai.local.generate` нь Apple-ийн төхөөрөмж дээрх загвараар хүсэлтэд хариулна. Скрипт таны хуулсан текстийг уншиж, хураангуйлаад санах ойд буцааж хуулна. Бүх үйлдэл төхөөрөмж дээр, интернэтгүй хийгдэнэ.

## Юу хийх вэ

Нийтлэл эсвэл урт зурвас хуулаад скриптийг ажиллуулна. Гарч ирэх цонхонд гурван өгүүлбэртэй хураангуй харагдана. «Copy» дээр товшиход хураангуй өмнө хуулсан текстийг орлоно.

## Юу хэрэгтэй вэ

- iOS эсвэл iPadOS 26 ба түүнээс дээш хувилбар, Apple Intelligence дэмждэг төхөөрөмж. Тохиргоонд Apple Intelligence-ийг идэвхжүүлнэ.
- Cove дэлгэц дээр нээлттэй байх ёстой. Хуулсан текстийг унших, цонх харуулахад аль алинд нь шаардлагатай.
- Сүлжээ болон API түлхүүр шаардахгүй. Өгөгдөл төхөөрөмжөөс гарахгүй.

Жижиг загвар тул хураангуйлах, дахин найруулах, дэлгэрэнгүй мэдээлэл ялгахад сайн. Урьдчилан мэдлэг шаардсан баримтын асуултад сул.

## Загвар ашиглах боломжтой эсэхийг шалгах

```python
import cove

print(cove.ai.local.get_status())
```

Ашиглах боломжтой бол `available` нь true байна. Боломжгүй бол `reason` нь `os` (системийн хувилбар 26-аас өмнөх) эсвэл `device` гэсэн шалтгаан өгнө. `detail` нь `appleIntelligenceNotEnabled` эсвэл `modelNotReady` (татаж дуусаагүй) гэх мэт дэлгэрэнгүй мэдээлэл өгнө. `message` нь хэрэглэгчид харуулж болох өгүүлбэр юм.

<a id="in-python"></a>

## Python скрипт

`Scripts/summarize.py` нэрээр хадгална.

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

- `cove.paste()` болон `cove.copy()` нь `cove.data.clipboard.read()` болон `cove.data.clipboard.write()`-ийн товч нэр юм.
- `ui.alert` товшсон товчны индексийг буцаана. 0 нь «Copy» товч. Сонголт хийлгүй цонхыг хаавал `None` буцаана.
- Текстийн эхний 12,000 тэмдэгтийг авна. Загвар нэг удаад хязгаартай хэмжээний текст уншдаг тул хэт урт текст өгвөл алдаа гарна.

<a id="in-node"></a>

## Node скрипт

`Scripts/summarize.mjs` нэрээр хадгална.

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

## Ажиллуулах

Текст хуулаад Cove руу шилжиж, «Ажиллуулах» дээр товшино уу. Эсвэл терминалд дараах командыг бичнэ.

```sh
python3 Scripts/summarize.py
```

Систем Cove-д өөр аппын хуулсан өгөгдлийг буулгах зөвшөөрөл өгөх эсэхийг асууж магадгүй. «Allow Paste» дээр товшино уу.

## Бүтэцтэй хариулт

`ai.local.generate_object` (Node-д `ai.local.generateObject`) нь JSON Schema-д нийцсэн өгөгдөл буцаана. Жишээ нь зурвасаас хийх ажлуудыг ялгаж болно.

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

Хариулт үргэлж заасан бүтэцтэй байна. Шинж чанар бүрийн `description` нь загварт чиглэл өгнө.

## Гарч болох асуудал

- `capability-unavailable` гарвал загварыг энд ашиглах боломжгүй. Шалтгааныг `ai.local.getStatus()` харуулна.
- `needs-foreground` гарвал хуулсан текстийг унших, цонх харуулахад Cove дэлгэц дээр нээлттэй байх шаардлагатай. Иймээс энэ скриптийг виджетийн товч эсвэл далд горимын товчлолоор ажиллуулах боломжгүй. Текстийг товчлолын оролтоор өгч, хураангуйг мэдэгдлээр илгээж болно.
- `invalid-input` гарвал хүсэлт, хариулт загварт хэт урт эсвэл текстийн хэлийг загвар дэмжихгүй байна. Дэмждэг хэлийг `status["languages"]` жагсаана.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Дараагийн алхам

- Cove-ийн жишээнүүдийн `cove-sdk` хавтсанд шууд ажиллуулах хоёр жишээ бий. `web_summary.mjs` вэб хуудсыг хураангуйлж, загвар ажиллахгүй бол шалтгааныг харуулна. `clipboard.mjs` хуулсан текстийг цэгцэлнэ.
- Хураангуйг интернэтгүй орчуулах [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Чангаар уншуулах `cove.speak(text=summary)`.
- Вэб хуудас хураангуйлах [Вэб хуудсыг Markdown хэлбэрээр хадгалах](save-web-page.md).
