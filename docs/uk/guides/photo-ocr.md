# Скопіюйте текст із фото

За допомогою `media.photoPicker.pickSingle` можна вибрати фото, а `media.scan.text` розпізнає текст на ньому просто на пристрої. Десятка рядків коду вистачить, щоб отримати текст зі знімка сторінки, вивіски чи чека й скопіювати його.

## Що ви створите

Запустіть скрипт і виберіть фото. Скрипт виведе розпізнаний текст і скопіює його в буфер обміну.

## Що знадобиться

- Cove на iPhone або iPad, відкритий на екрані, щоб показати вікно вибору фото.
- Дозволи не потрібні, адже системне вікно вибору надає доступ лише до вибраного фото. Текст розпізнається на пристрої без підключення до мережі.

<a id="in-python"></a>

## Скрипт на Python

Збережіть його як `Scripts/photo_text.py`.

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

- Метод `pick_single` копіює фото в `~/Cove SDK/Photos` і повертає `{path, type, width, height, ...}`. У разі скасування він повертає `None`.
- Метод `scan.text` повертає `{text, lines}`. Кожен рядок має `text`, `confidence` (від 0 до 1) і `box`, де розташування на зображенні задано в частках від його розмірів із відліком від верхнього лівого кута.
- Фото часто зберігаються у форматі HEIC. Метод `scan.text` підтримує HEIC, JPEG і PNG.

<a id="in-node"></a>

## Скрипт на Node

Збережіть його як `Scripts/photo-text.mjs`.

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

## Запустіть скрипт

Торкніть «Запустити» в редакторі скрипту або введіть команду в терміналі.

```sh
python3 Scripts/photo_text.py
```

Якщо зображення вже лежить у папці Cove, його можна обробити з термінала.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Шляхи можуть бути абсолютними або відносними до папки Cove («На моєму iPhone › Cove» у програмі «Файли»).

## Як поліпшити розпізнавання

- Якщо знаєте мови тексту, укажіть їх у порядку пріоритету, як у `languages=["en-US", "zh-Hans"]`. Типово мови визначаються автоматично.
- Режим `level="fast"` швидше розпізнає великий і чіткий текст. Типовий режим `accurate` краще підходить для дрібного шрифту.
- Залиште тільки рядки з достатньою впевненістю розпізнавання за допомогою `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Інші способи отримати зображення

- Виберіть кілька фото за раз. Виклик `cove.media.photo_picker.pick(limit=0)` повертає список (0 означає, що обмеження немає).
- Зробіть нове фото. Виклик `cove.media.camera.take_photo()` уперше запитає доступ до камери.
- Відскануйте документ. Виклик `cove.media.scan.document()` відкриває системний сканер документів, вирівнює кожну сторінку й повертає шляхи до зображень сторінок за порядком. Передайте кожен шлях до `scan.text`.
- Отримайте останній знімок екрана. Виклик `cove.media.photo_library.get_latest(limit=1)` повертає найновіші фото й знімки екрана без вікна вибору. Потрібен доступ до всієї фототеки, тому система запитає дозвіл під час першого виклику.
- Зчитайте QR-коди та штрихкоди із зображення за допомогою `cove.media.scan.barcode_in_image(path=...)`.

## Що може піти не так

- `needs-foreground` означає, що для вікна вибору фото Cove має бути відкрито на екрані. У фоновій швидкій команді передайте файл і викличте лише `scan.text`, якому вікно не потрібне.
- `invalid-input` означає, що шлях не вказує на файл. Укажіть абсолютний шлях або шлях відносно папки Cove.
- `permission-denied` виникає, якщо вимкнено доступ для камери, сканера документів або `photo_library.get_latest`. Увімкніть його в меню «Параметри › Програми › Cove».

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Що далі

- Готовий скрипт `photo_text.py` є в папці `cove-sdk` у прикладах Cove. Файл `camera_and_photos.py` у тій самій папці робить фото, зберігає зображення в програмі «Фото» та знаходить найновіший знімок екрана.
- Підсумуйте або перекладіть текст. [Підсумуйте вміст буфера обміну](summarize-clipboard.md) і [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Збережіть результат як нагадування за допомогою [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Усі методи сканування наведено в [довіднику з media](../reference/media.md#media.scan.text).
