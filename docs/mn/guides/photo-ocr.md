# Зургаас текст хуулах

`media.photoPicker.pickSingle`-ээр зургаа сонгоно. `media.scan.text` доторх текстийг төхөөрөмж дээр танина. Ингээд аравхан мөр скриптээр номын хуудас, хаяг самбар, төлбөрийн баримтын зургаас хуулж болох текст авна.

## Юу хийх вэ

Скриптийг ажиллуулаад зургаа сонгоход текст нь хэвлэгдэж, түр санах ойд хуулагдана.

## Юу хэрэгтэй вэ

- iPhone эсвэл iPad дээр Cove дэлгэцэд нээлттэй байх ёстой. Зураг сонгогч тусдаа цонхоор гарна.
- Системийн зураг сонгогч зөвхөн таны сонгосон зургийг дамжуулдаг тул зөвшөөрөл хэрэггүй. Текстийг төхөөрөмж дээр таньдаг тул интернэт ч хэрэггүй.

<a id="in-python"></a>

## Python скрипт

`Scripts/photo_text.py` нэрээр хадгалаарай.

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

- `pick_single` зургийг `~/Cove SDK/Photos` хавтаст хуулж, `{path, type, width, height, ...}` буцаана. Сонголтыг цуцалбал `None` буцаана.
- `scan.text` нь `{text, lines}` буцаана. Мөр бүр `text`, `confidence` (0-ээс 1 хүртэл), зүүн дээд булангаас хэмжсэн харьцангуй байрлалыг заах `box` талбартай.
- Зураг ихэвчлэн HEIC форматтай байдаг. `scan.text` нь HEIC, JPEG, PNG гурвууланг нь уншина.

<a id="in-node"></a>

## Node скрипт

`Scripts/photo-text.mjs` нэрээр хадгалаарай.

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

## Ажиллуулах

Скриптийн засварлагч дээр Run товчийг дарах эсвэл терминалд дараах командыг бичээрэй.

```sh
python3 Scripts/photo_text.py
```

Cove-ийн хавтаст байгаа зургийг терминалаас шууд уншуулж болно.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Файлын бүтэн зам эсвэл Cove-ийн хавтастай харьцангуй замыг ашиглана. Тус хавтас нь Files аппын On My iPhone › Cove хэсэгт бий.

## Танилтыг сайжруулах

- Хэлийг нь мэдэж байвал давуу байдлын дарааллаар зааж өгнө. Жишээ нь `languages=["en-US", "zh-Hans"]`. Хэл заагаагүй бол автоматаар танина.
- Том, тод текстэд `level="fast"` илүү хурдан. Жижиг үсэгт үндсэн `accurate` тохиргоо илүү сайн.
- Загварын итгэл өндөртэй мөрүүдийг л үлдээгээрэй. `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Зураг авах бусад арга

- Олон зураг зэрэг сонгоход `cove.media.photo_picker.pick(limit=0)` жагсаалт буцаана (0 бол хязгааргүй).
- Шинэ зураг авахад `cove.media.camera.take_photo()` эхний удаа камер ашиглах зөвшөөрөл асууна.
- Баримт скан хийхэд `cove.media.scan.document()` системийн сканнерыг нээж, хуудас бүрийг тэгшлээд зургийн замуудыг дарааллаар буцаана. Зам бүрийг `scan.text`-д өгнө.
- Сүүлийн дэлгэцийн агшныг авахад `cove.media.photo_library.get_latest(limit=1)` зураг сонгогч нээлгүйгээр хамгийн сүүлийн зураг болон дэлгэцийн агшнуудыг буцаана. Зургийн санд бүхэлд нь хандах эрх шаардлагатай тул систем эхний удаа зөвшөөрөл асууна.
- QR код, зураасан кодыг `cove.media.scan.barcode_in_image(path=...)`-ээр зургаас уншина.

## Алдаа гарвал

- `needs-foreground` — зураг сонгогч ажиллахын тулд Cove дэлгэцэд нээлттэй байх ёстой. Арын горимд ажилладаг товчлолоос файлын зам өгөөд цонх шаарддаггүй `scan.text`-ийг дангаар нь дуудаарай.
- `invalid-input` — зам нь файл заахгүй байна. Бүтэн зам эсвэл Cove-ийн хавтастай харьцангуй зам ашиглаарай.
- `permission-denied` — камер, баримт сканнер эсвэл `photo_library.get_latest`-ийн хандалтыг хаасан байна. Settings › Apps › Cove хэсгээс зөвшөөрлөө асаана уу.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Дараагийн алхам

- Шууд ажиллуулах `photo_text.py` жишээ Cove-ийн Examples доторх `cove-sdk` хавтаст бий. Мөн тэнд буй `camera_and_photos.py` нь зураг авч, Photos-д зураг хадгалж, хамгийн сүүлийн дэлгэцийн агшныг олно.
- Текстийг хураангуйлах, орчуулах. [Түр санах ойн текстийг хураангуйлах](summarize-clipboard.md) болон [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Үр дүнг сануулга болгон хадгалах. [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder)
- Скан хийх бүх метод. [media лавлах](../reference/media.md#media.scan.text)
