# Как скопировать текст с фотографии

`media.photoPicker.pickSingle` позволяет выбрать фото, а `media.scan.text` распознаёт на нём текст прямо на устройстве. Десять строк кода помогут скопировать текст со снимка страницы, вывески или чека.

## Что получится

Запустите скрипт и выберите фото. Скрипт выведет распознанный текст и скопирует его в буфер обмена.

## Что понадобится

- Cove на iPhone или iPad. Приложение должно быть открыто на экране, чтобы показать окно выбора фото.
- Разрешения не нужны. Системное окно передаёт только выбранное фото. Подключение к интернету не требуется: текст распознаётся на устройстве.

<a id="in-python"></a>

## Скрипт на Python

Сохраните его как `Scripts/photo_text.py`.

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

- `pick_single` копирует фотографию в `~/Cove SDK/Photos` и возвращает `{path, type, width, height, ...}`. Если отменить выбор, метод возвращает `None`.
- `scan.text` возвращает `{text, lines}`. Для каждой строки указаны `text`, `confidence` (от 0 до 1) и `box` — положение на фото в долях его размеров, с отсчётом от левого верхнего угла.
- Фотографии часто сохраняются в HEIC. `scan.text` поддерживает HEIC, JPEG и PNG.

<a id="in-node"></a>

## Скрипт на Node

Сохраните его как `Scripts/photo-text.mjs`.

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

## Как запустить

Нажмите «Запустить» в редакторе скрипта или введите в терминале:

```sh
python3 Scripts/photo_text.py
```

Если изображение уже лежит в папке Cove, его тоже можно обработать из терминала:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Можно указывать абсолютные пути или пути относительно папки Cove (На iPhone › Cove в приложении «Файлы»).

## Как улучшить распознавание

- Если знаете языки текста, перечислите их в порядке предпочтения: `languages=["en-US", "zh-Hans"]`. По умолчанию языки определяются автоматически.
- `level="fast"` быстрее обрабатывает крупный и чёткий текст. Для мелкого шрифта лучше подходит режим по умолчанию `accurate`.
- Оставьте только строки, которые модель распознала с достаточной уверенностью: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Другие способы получить изображение

- Несколько фото сразу. `cove.media.photo_picker.pick(limit=0)` возвращает список (0 означает, что ограничения нет).
- Новый снимок. `cove.media.camera.take_photo()` при первом вызове запросит доступ к камере.
- Скан документа. `cove.media.scan.document()` открывает системный сканер, выравнивает каждую страницу и возвращает пути к изображениям страниц по порядку. Передайте каждый путь в `scan.text`.
- Последний снимок экрана. `cove.media.photo_library.get_latest(limit=1)` возвращает самые свежие фото и снимки экрана без окна выбора. Нужен доступ ко всей медиатеке, поэтому при первом вызове система запросит разрешение.
- QR-коды и штрихкоды. `cove.media.scan.barcode_in_image(path=...)` считывает их с изображения.

## Возможные проблемы

- `needs-foreground` — для окна выбора фото нужен открытый Cove. При запуске команды в фоне передайте файл и вызовите только `scan.text`. Этому методу окно не нужно.
- `invalid-input` — путь не указывает на файл. Укажите абсолютный путь или путь относительно папки Cove.
- `permission-denied` возникает только при отключённом доступе для камеры, сканера документов или `photo_library.get_latest`. Включите нужное разрешение в разделе «Настройки › Приложения › Cove».

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Что дальше

- Готовый скрипт `photo_text.py` находится в папке `cove-sdk` в примерах Cove. Там же есть `camera_and_photos.py`, который делает снимок, сохраняет изображение в приложении «Фото» и находит последний снимок экрана.
- Сократите или переведите текст. См. [Краткий пересказ текста из буфера обмена](summarize-clipboard.md) и [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Сохраните результат как напоминание с помощью [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Все методы сканирования собраны в [справочнике по media](../reference/media.md#media.scan.text).
