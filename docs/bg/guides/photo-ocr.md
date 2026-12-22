# Копиране на текст от снимка

`media.photoPicker.pickSingle` ви позволява да изберете снимка, а `media.scan.text` разпознава текста в нея на самото устройство. Така с десет реда код можете да копирате текст от снимка на страница, табела или касова бележка.

## Какво ще направите

Стартирайте скрипта и изберете снимка. Текстът от нея се извежда и се копира в клипборда.

## Какво ви трябва

- Cove на iPhone или iPad, отворено на екрана, за да се покаже прозорецът за избор на снимка.
- Системният прозорец споделя само избраната снимка и не изисква разрешения. Текстът се разпознава на устройството без интернет.

<a id="in-python"></a>

## Скриптът на Python

Запазете го като `Scripts/photo_text.py`.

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

- `pick_single` копира снимката в `~/Cove SDK/Photos` и връща `{path, type, width, height, ...}`. При отказ връща `None`.
- `scan.text` връща `{text, lines}`. Всеки ред има `text`, `confidence` (от 0 до 1) и `box`, позицията му в изображението като относителни координати спрямо горния ляв ъгъл.
- Снимките често са във формат HEIC. `scan.text` разчита HEIC, JPEG и PNG.

<a id="in-node"></a>

## Скриптът на Node

Запазете го като `Scripts/photo-text.mjs`.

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

## Стартиране

Докоснете Run в редактора на скрипта или въведете в терминала:

```sh
python3 Scripts/photo_text.py
```

Ако снимката вече е в папката на Cove, можете да я обработите и направо от терминала:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Пътищата са абсолютни или относителни спрямо папката на Cove (На моя iPhone › Cove в приложението Файлове).

## За по-добри резултати

- Ако знаете езиците, посочете ги по ред на предпочитание с `languages=["en-US", "zh-Hans"]`. По подразбиране се разпознават автоматично.
- `level="fast"` е по-бърз при едър и ясен текст. Стандартният режим `accurate` е по-подходящ за дребен шрифт.
- Запазете само редовете с достатъчно висока увереност на модела: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Други начини да получите изображение

- Няколко снимки наведнъж с `cove.media.photo_picker.pick(limit=0)`. Методът връща списък, а 0 означава, че няма ограничение.
- Нова снимка с `cove.media.camera.take_photo()`. При първото използване се иска достъп до камерата.
- Сканиране на документ с `cove.media.scan.document()`. Методът отваря системния скенер, изправя всяка страница и връща пътищата до изображенията по ред. Подайте всеки от тях на `scan.text`.
- Най-новата екранна снимка с `cove.media.photo_library.get_latest(limit=1)`. Методът връща най-новите снимки и екранни снимки без прозорец за избор. Нужен е достъп до цялата фотобиблиотека и системата го иска при първото използване.
- QR кодове и баркодове с `cove.media.scan.barcode_in_image(path=...)`. Методът ги разчита от изображение.

## Възможни проблеми

- `needs-foreground` означава, че Cove трябва да е на екрана, за да се отвори прозорецът за избор. Ако стартирате от команда в бекграунд, подайте файл и извикайте само `scan.text`, тъй като този метод не отваря прозорец.
- `invalid-input` означава, че пътят не сочи към файл. Пътищата са абсолютни или относителни спрямо папката на Cove.
- `permission-denied` се появява само при изключен достъп за камерата, скенера на документи или `photo_library.get_latest`. Включете достъпа в Настройки › Приложения › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Следващи стъпки

- Готов за изпълнение вариант ще намерите в `photo_text.py` в папката `cove-sdk` с примери на Cove. В същата папка `camera_and_photos.py` заснема снимка, запазва изображение в Снимки и намира най-новата екранна снимка.
- Обобщете или преведете текста с [Обобщаване на текста в клипборда](summarize-clipboard.md) и [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Запазете резултата като напомняне с [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Вижте всички методи за сканиране в [справочника за media](../reference/media.md#media.scan.text).
