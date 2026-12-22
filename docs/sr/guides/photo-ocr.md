# Копирајте текст са фотографије

Метода `media.photoPicker.pickSingle` омогућава избор фотографије, а `media.scan.text` чита текст на самом уређају. Тако скрипта од десетак редова претвара слику странице, натписа или рачуна у текст који можете да копирате.

## Шта ћете направити

Покрените скрипту и изаберите фотографију. Скрипта ће исписати текст са ње и копирати га у привремену меморију.

## Шта вам је потребно

- Cove на уређају iPhone или iPad, отворен на екрану, јер се фотографија бира у прозору.
- Системски прозор прослеђује само изабрану фотографију, па дозволе нису потребне. Препознавање текста ради на уређају, без интернета.

<a id="in-python"></a>

## Скрипта у Python-у

Сачувајте је као `Scripts/photo_text.py`.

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

- Метода `pick_single` копира фотографију у `~/Cove SDK/Photos` и враћа `{path, type, width, height, ...}`. Ако откажете избор, враћа `None`.
- Метода `scan.text` враћа `{text, lines}`. Сваки ред има `text`, оцену поузданости `confidence` (од 0 до 1) и `box`, положај на слици изражен разломцима у односу на горњи леви угао.
- Фотографије су често у формату HEIC. Метода `scan.text` чита HEIC, JPEG и PNG.

<a id="in-node"></a>

## Скрипта у Node-у

Сачувајте је као `Scripts/photo-text.mjs`.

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

## Покрените скрипту

Додирните „Покрени“ у уређивачу или унесите у терминал:

```sh
python3 Scripts/photo_text.py
```

Ако је слика већ у фасцикли апликације Cove, можете да је обрадите директно из терминала:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Путање су апсолутне или релативне у односу на фасциклу апликације Cove (На мом iPhone-у › Cove у апликацији Датотеке).

## Како да добијете боље резултате

- Ако знате језике, наведите их по редоследу предности, на пример `languages=["en-US", "zh-Hans"]`. Подразумевано се препознају аутоматски.
- Подешавање `level="fast"` брже обрађује крупан и јасан текст. Подразумевано `accurate` боље ради са ситним словима.
- Задржите само редове које је модел препознао с довољно поузданости: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Други начини да дођете до слике

- За више фотографија одједном, `cove.media.photo_picker.pick(limit=0)` враћа листу. Вредност 0 значи да нема ограничења.
- За нову фотографију користите `cove.media.camera.take_photo()`. Први пут тражи дозволу за камеру.
- За скенирање документа, `cove.media.scan.document()` отвара системски скенер докумената, исправља сваку страницу и враћа путање слика по редоследу страница. Проследите сваку путању методи `scan.text`.
- За најновији снимак екрана, `cove.media.photo_library.get_latest(limit=1)` враћа најновије фотографије и снимке екрана без прозора за избор. Потребан је приступ целој библиотеци фотографија, па систем први пут тражи дозволу.
- За QR кодове и бар-кодове са слике користите `cove.media.scan.barcode_in_image(path=...)`.

## Шта може да пође по злу

- `needs-foreground`: прозор за избор захтева да Cove буде на екрану. Из пречице у позадини проследите датотеку и позовите само `scan.text`, који ради без прозора.
- `invalid-input`: путања не води до датотеке. Користите апсолутну путању или путању релативну у односу на фасциклу апликације Cove.
- `permission-denied`: јавља се само ако је искључен приступ камери, скенеру докумената или библиотеци за `photo_library.get_latest`. Укључите га у Подешавања › Апликације › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Следећи кораци

- Покрените готов пример `photo_text.py` из фасцикле `cove-sdk` међу Cove примерима. Скрипта `camera_and_photos.py` у истој фасцикли снима фотографију, чува слику у апликацији Фотографије и проналази најновији снимак екрана.
- Сажмите или преведите текст. [Сажимање текста из привремене меморије](summarize-clipboard.md) и [ai.translate.translate](../reference/ai.md#ai.translate.translate)
- Сачувајте резултат као подсетник. [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder)
- Све методе за скенирање потражите у [референтном приручнику за media](../reference/media.md#media.scan.text).
