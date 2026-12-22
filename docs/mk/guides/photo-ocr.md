# Копирајте текст од фотографија

Со `media.photoPicker.pickSingle` избирате фотографија, а `media.scan.text` го чита текстот на уредот. Со десет реда код, фотографија од страница, натпис или сметка станува текст што можете да го копирате.

## Што ќе направите

Стартувајте ја скриптата и изберете фотографија. Скриптата го печати текстот и го копира во привремената меморија.

## Што ви треба

- Cove отворен на екранот на iPhone или iPad, бидејќи избирачот на фотографии се отвора во прозорец.
- Системскиот избирач ја споделува само избраната фотографија и не бара дозволи. Текстот се чита на уредот, без интернет.

<a id="in-python"></a>

## Скриптата во Python

Зачувајте ја како `Scripts/photo_text.py`.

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

- `pick_single` ја копира фотографијата во `~/Cove SDK/Photos` и враќа `{path, type, width, height, ...}`. Ако откажете, враќа `None`.
- `scan.text` враќа `{text, lines}`. Секој ред има `text`, `confidence` (од 0 до 1) и `box`, неговата положба на сликата изразена како делови од ширината и висината, мерени од горниот лев агол.
- Фотографиите често се во HEIC. `scan.text` чита HEIC, JPEG и PNG.

<a id="in-node"></a>

## Скриптата во Node

Зачувајте ја како `Scripts/photo-text.mjs`.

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

## Стартувајте ја скриптата

Допрете Run во уредувачот на скриптата или внесете ја следнава команда во терминалот.

```sh
python3 Scripts/photo_text.py
```

Од терминалот можете да прочитате и слика што веќе е во папката на Cove.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Патеките се апсолутни или релативни на папката на Cove (On My iPhone › Cove во апликацијата Files).

## Подобри резултати

- Ако ги знаете јазиците, наведете ги по редослед на претпочитање со `languages=["en-US", "zh-Hans"]`. Стандардно се препознаваат автоматски.
- `level="fast"` е побрзо за крупен, јасен текст. Стандардното `accurate` е подобро за ситен текст.
- Задржете ги само редовите во кои моделот е сигурен со `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Други начини да дојдете до сликата

- За повеќе фотографии одеднаш, `cove.media.photo_picker.pick(limit=0)` враќа список (0 значи без ограничување).
- За нова фотографија, `cove.media.camera.take_photo()` при првата употреба бара пристап до камерата.
- За скенирање документ, `cove.media.scan.document()` го отвора системскиот скенер, ја исправа секоја страница и ги враќа патеките до сликите по редослед. Проследете ја секоја патека на `scan.text`.
- За најновата снимка од екранот, `cove.media.photo_library.get_latest(limit=1)` ги враќа најновите фотографии и снимки од екранот без избирач. Потребен е пристап до целата фототека, па системот бара дозвола при првата употреба.
- За QR-кодови и баркодови, `cove.media.scan.barcode_in_image(path=...)` ги чита од слика.

## Можни проблеми

- `needs-foreground` значи дека избирачот бара Cove да биде отворен на екранот. Од кратенка што работи во заднина, проследете датотека и повикајте го само `scan.text`, кој работи без прозорец.
- `invalid-input` значи дека патеката не води до датотека. Користете апсолутна патека или патека релативна на папката на Cove.
- `permission-denied` се јавува само кај камерата, скенерот за документи или `photo_library.get_latest` кога пристапот е исклучен. Вклучете го во Settings › Apps › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Следни чекори

- Во папката `cove-sdk` со примери на Cove, `photo_text.py` е подготвена за стартување. Таму е и `camera_and_photos.py`, која фотографира, зачувува слика во Photos и ја наоѓа најновата снимка од екранот.
- За резиме или превод на текстот, видете [Направете резиме на копираниот текст](summarize-clipboard.md) и [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- За да го зачувате резултатот како потсетник, видете [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Сите методи за скенирање се во [референцата за media](../reference/media.md#media.scan.text).
