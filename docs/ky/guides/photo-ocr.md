# Сүрөттөгү текстти көчүрүү

`media.photoPicker.pickSingle` сүрөт тандоого мүмкүндүк берет, ал эми `media.scan.text` андагы текстти түзмөктүн өзүндө тааныйт. Ошентип, он саптай скрипт барактын, көрнөктүн же дүмүрчөктүн сүрөтүн көчүрүп алууга боло турган текстке айлантат.

## Эмне жасайсыз

Скриптти иштетип, сүрөт тандаңыз. Андагы текст экранга чыгарылып, алмашуу буферине көчүрүлөт.

## Эмне керек

- iPhone же iPad'да экранда ачык турган Cove. Сүрөт тандоо үчүн терезе ачылат.
- Уруксат талап кылынбайт, анткени тутум сиз тандаган сүрөттү гана берет. Интернет да кереги жок, анткени текст түзмөктүн өзүндө таанылат.

<a id="in-python"></a>

## Python скрипти

`Scripts/photo_text.py` деген ат менен сактаңыз.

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

- `pick_single` сүрөттү `~/Cove SDK/Photos` папкасына көчүрүп, `{path, type, width, height, ...}` кайтарат. Тандоону жокко чыгарсаңыз, `None` кайтарат.
- `scan.text` `{text, lines}` кайтарат. Ар бир сапта `text`, `confidence` (0дөн 1ге чейин) жана жогорку сол бурчтан тартып сүрөттүн өлчөмүнө салыштырмалуу жайгашуусун көрсөткөн `box` бар.
- Сүрөттөр көбүнчө HEIC форматында болот. `scan.text` HEIC, JPEG жана PNG форматтарын окуйт.

<a id="in-node"></a>

## Node скрипти

`Scripts/photo-text.mjs` деген ат менен сактаңыз.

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

## Иштетүү

Редактордо Run баскычын басыңыз же терминалга төмөнкү буйрукту жазыңыз:

```sh
python3 Scripts/photo_text.py
```

Cove папкасында турган сүрөттү терминалдан да окуй аласыз:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Файлдын толук жолун же Files колдонмосундагы Cove папкасына (On My iPhone › Cove) салыштырмалуу жолун бериңиз.

## Натыйжаны жакшыртуу

- Тексттин тилдерин билсеңиз, артыкчылык тартибинде көрсөтүңүз: `languages=["en-US", "zh-Hans"]`. Көрсөтүлбөсө, тилдер автоматтык түрдө аныкталат.
- `level="fast"` чоң, даана текстти тезирээк окуйт. Майда жазуу үчүн демейки `accurate` ылайыктуу.
- Модель ишенимдүү тааныган саптарды гана калтырыңыз: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Сүрөт алуунун башка жолдору

- Бир эле учурда бир нече сүрөт тандоо. `cove.media.photo_picker.pick(limit=0)` тизме кайтарат (0 чектөө жок экенин билдирет).
- Жаңы сүрөт тартуу. `cove.media.camera.take_photo()` биринчи жолу камерага уруксат сурайт.
- Документ сканерлөө. `cove.media.scan.document()` тутумдун сканерин ачып, ар бир баракты түздөйт жана сүрөт файлдарынын жолдорун ирети менен кайтарат. Ар бир жолду `scan.text` методуна бериңиз.
- Эң акыркы экран сүрөтүн алуу. `cove.media.photo_library.get_latest(limit=1)` тандоо терезесин ачпай эле эң жаңы сүрөттөрдү жана экран сүрөттөрүн кайтарат. Бүт сүрөтканага кирүү керек болгондуктан, тутум биринчи жолу уруксат сурайт.
- QR коддорду жана штрихкоддорду окуу. `cove.media.scan.barcode_in_image(path=...)` аларды сүрөттөн окуйт.

## Кандай көйгөйлөр чыгышы мүмкүн

- `needs-foreground` — сүрөт тандоо үчүн Cove экранда ачык болушу керек. Фондо иштеген жарлыкта даяр файлды берип, терезе талап кылбаган `scan.text` методун гана чакырыңыз.
- `invalid-input` — көрсөтүлгөн жол файлга алып барбайт. Толук жолду же Cove папкасына салыштырмалуу жолду бериңиз.
- `permission-denied` — камерага, документ сканерине же `photo_library.get_latest` үчүн керек болгон уруксат өчүрүлгөн. Аны Settings › Apps › Cove бөлүмүнөн күйгүзүңүз.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Кийинки кадамдар

- Даяр мисал Cove'дун мисалдарындагы `cove-sdk` папкасында жайгашкан: `photo_text.py`. Ошол жердеги `camera_and_photos.py` сүрөт тартат, сүрөттү Photos колдонмосуна сактайт жана эң акыркы экран сүрөтүн табат.
- Текстти кыскартып же которуп көрүңүз. [Алмашуу буфериндеги текстти кыскача баяндоо](summarize-clipboard.md) жана [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Натыйжаны эскертме катары сактаңыз. [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Сканерлөөнүн бардык методдору [media маалымдамасында](../reference/media.md#media.scan.text).
