# Fotodakı mətni köçürün

`media.photoPicker.pickSingle` foto seçməyə imkan verir, `media.scan.text` isə fotodakı mətni cihazda oxuyur. On sətirlik skript səhifənin, lövhənin və ya qəbzin şəklindən köçürə biləcəyiniz mətn çıxarır.

## Nə hazırlayacaqsınız

Skripti işə salıb foto seçin. Fotodakı mətn çap olunur və mübadilə buferinə köçürülür.

## Nə lazımdır

- iPhone və ya iPad-də Cove ekranda açıq olmalıdır, çünki foto seçimi ayrıca pəncərədə aparılır.
- İcazə lazım deyil, çünki sistem yalnız seçdiyiniz fotonu paylaşır. Mətn cihazda oxunduğu üçün şəbəkə də lazım deyil.

<a id="in-python"></a>

## Python skripti

Faylı `Scripts/photo_text.py` adı ilə saxlayın.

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

- `pick_single` fotonu `~/Cove SDK/Photos` qovluğuna köçürür və `{path, type, width, height, ...}` qaytarır. Seçimi ləğv etdikdə `None` qaytarır.
- `scan.text` `{text, lines}` qaytarır. Hər sətirdə `text`, `confidence` (0-dan 1-ə qədər) və şəklin yuxarı sol küncündən hesablanan nisbi koordinatlarla sətrin yerini göstərən `box` var.
- Fotolar çox vaxt HEIC formatında olur. `scan.text` HEIC, JPEG və PNG formatlarını oxuyur.

<a id="in-node"></a>

## Node skripti

Faylı `Scripts/photo-text.mjs` adı ilə saxlayın.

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

## Skripti işə salın

Skripti redaktorda açıb «İşə sal» düyməsinə toxunun və ya terminalda bu əmri yazın:

```sh
python3 Scripts/photo_text.py
```

Şəkil artıq Cove qovluğundadırsa, onu terminaldan da oxuya bilərsiniz:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Fayl yolu mütləq və ya Cove qovluğuna (Files tətbiqində On My iPhone › Cove) nəzərən nisbi ola bilər.

## Daha yaxşı nəticələr

- Mətnin dillərini bilirsinizsə, onları üstünlük sırası ilə göstərin: `languages=["en-US", "zh-Hans"]`. Standart olaraq dillər avtomatik müəyyən edilir.
- İri və aydın mətn üçün `level="fast"` daha sürətlidir. Xırda yazılar üçün standart `accurate` daha uyğundur.
- Yalnız modelin əmin olduğu sətirləri saxlayın: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Şəkli əldə etməyin başqa yolları

- Bir dəfəyə bir neçə foto seçin. `cove.media.photo_picker.pick(limit=0)` siyahı qaytarır (0 məhdudiyyət olmadığını bildirir).
- Yeni foto çəkin. `cove.media.camera.take_photo()` ilk dəfə kamera icazəsi istəyir.
- Sənədi skan edin. `cove.media.scan.document()` sistemin sənəd skanerini açır, hər səhifəni düzləşdirir və səhifə şəkillərinin fayl yollarını ardıcıllıqla qaytarır. Hər yolu `scan.text` metoduna ötürün.
- Ən son ekran şəklini tapın. `cove.media.photo_library.get_latest(limit=1)` seçim pəncərəsi açmadan ən yeni fotoları və ekran şəkillərini qaytarır. Bütün foto arxivinə giriş lazım olduğu üçün sistem ilk dəfə icazə istəyir.
- QR kodları və ştrix-kodları oxuyun. `cove.media.scan.barcode_in_image(path=...)` onları şəkildən oxuyur.

## Mümkün problemlər

- `needs-foreground`: foto seçimi üçün Cove ekranda açıq olmalıdır. Arxa planda işləyən qısayoldan fayl ötürün və yalnız `scan.text` çağırın. Bu metod pəncərəsiz işləyir.
- `invalid-input`: göstərilən yol fayla aparmır. Yol mütləq və ya Cove qovluğuna nəzərən nisbi olmalıdır.
- `permission-denied`: bu xəta yalnız kamera, sənəd skaneri və ya `photo_library.get_latest` üçün giriş söndürüldükdə yaranır. İcazəni Parametrlər › Tətbiqlər › Cove bölməsində aktiv edin.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Növbəti addımlar

- Cove-un Nümunələr bölməsindəki `cove-sdk` qovluğunda hazır `photo_text.py` skripti var. Həmin qovluqdakı `camera_and_photos.py` foto çəkir, şəkli Photos tətbiqində saxlayır və ən yeni ekran şəklini tapır.
- Mətni xülasə edin və ya tərcümə edin. [Mübadilə buferindəki mətni xülasə edin](summarize-clipboard.md), [ai.translate.translate](../reference/ai.md#ai.translate.translate)
- Nəticəni xatırlatma kimi saxlayın. [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder)
- Bütün skan metodlarına baxın. [media arayışı](../reference/media.md#media.scan.text)
