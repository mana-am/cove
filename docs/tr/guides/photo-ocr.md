# Fotoğraftaki metni kopyalayın

`media.photoPicker.pickSingle` bir fotoğraf seçmenizi sağlar, `media.scan.text` ise içindeki yazıyı aygıtta okur. Böylece on satırlık bir betikle bir sayfanın, tabelanın veya fişin fotoğrafını kopyalanabilir metne dönüştürebilirsiniz.

## Ne yapacaksınız?

Betiği çalıştırıp bir fotoğraf seçtiğinizde betik, fotoğraftaki metni yazdırır ve panoya kopyalar.

## Gerekenler

- iPhone veya iPad’de Cove ekranda açık olmalıdır. Fotoğraf seçici bir pencere açar.
- Sistem fotoğraf seçicisi yalnızca seçtiğiniz fotoğrafı paylaşır, bu yüzden izin gerekmez. Metin aygıtta okunduğu için internet bağlantısı da gerekmez.

<a id="in-python"></a>

## Python betiği

`Scripts/photo_text.py` adıyla kaydedin.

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

- `pick_single`, fotoğrafı `~/Cove SDK/Photos` klasörüne kopyalar ve `{path, type, width, height, ...}` döndürür. Vazgeçerseniz `None` döndürür.
- `scan.text`, `{text, lines}` döndürür. Her satırda `text`, `confidence` (0 ile 1 arasında) ve satırın görseldeki yerini sol üst köşeye göre oransal değerlerle belirten `box` bulunur.
- Fotoğraflar genellikle HEIC biçimindedir. `scan.text` HEIC, JPEG ve PNG biçimlerini okuyabilir.

<a id="in-node"></a>

## Node betiği

`Scripts/photo-text.mjs` adıyla kaydedin.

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

## Çalıştırın

Betik düzenleyicisinde Çalıştır’a dokunun veya terminalde şu komutu girin.

```sh
python3 Scripts/photo_text.py
```

Cove klasöründe zaten bulunan bir görseli de terminalden işleyebilirsiniz.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Dosya yolları mutlak veya Cove klasörüne (Dosyalar uygulamasında iPhone’umda › Cove) göreli olabilir.

## Daha iyi sonuçlar

- Dilleri biliyorsanız tercih sırasına göre verin (`languages=["en-US", "zh-Hans"]`). Varsayılan olarak diller otomatik algılanır.
- `level="fast"`, büyük ve net yazılarda daha hızlıdır. Varsayılan `accurate` seçeneği küçük yazılarda daha iyi sonuç verir.
- Yalnızca modelin yeterince emin olduğu satırları alın (`[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`).

## Görsel almanın diğer yolları

- Birden fazla fotoğraf seçmek için `cove.media.photo_picker.pick(limit=0)` kullanın. Sonuç bir listedir ve 0 sınır olmadığı anlamına gelir.
- Yeni bir fotoğraf çekmek için `cove.media.camera.take_photo()` kullanın. İlk seferde kamera erişimi istenir.
- Belge taramak için `cove.media.scan.document()` kullanın. Bu yöntem, sistemin belge tarayıcısını açar, her sayfayı düzeltir ve sayfa görsellerinin yollarını sırasıyla döndürür. Her yolu `scan.text` yöntemine verin.
- En yeni ekran resmini bulmak için `cove.media.photo_library.get_latest(limit=1)` kullanın. Bu yöntem seçici açmadan en yeni fotoğrafları ve ekran resimlerini döndürür. Fotoğraf arşivinin tamamına erişmesi gerektiği için sistem ilk seferde izin ister.
- Görseldeki QR kodlarını ve barkodları okumak için `cove.media.scan.barcode_in_image(path=...)` kullanın.

## Karşılaşabileceğiniz sorunlar

- `needs-foreground`, fotoğraf seçicinin Cove açıkken gösterilebildiğini belirtir. Arka plandaki bir kestirmeden çalıştırıyorsanız dosyayı doğrudan verip pencere gerektirmeyen `scan.text` yöntemini tek başına çağırın.
- `invalid-input`, yolun bir dosyaya işaret etmediğini belirtir. Mutlak veya Cove klasörüne göreli bir yol kullanın.
- `permission-denied` yalnızca kamera, belge tarayıcısı veya `photo_library.get_latest` için erişim kapalıyken görülür. Ayarlar › Uygulamalar › Cove bölümünden erişimi açın.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Sonraki adımlar

- Cove’un Örnekler bölümündeki `cove-sdk` klasöründe çalıştırmaya hazır `photo_text.py` dosyasını bulabilirsiniz. Aynı klasördeki `camera_and_photos.py` bir fotoğraf çeker, Fotoğraflar’a bir görsel kaydeder ve en yeni ekran resmini bulur.
- Metni özetleyin veya çevirin. [Panodaki metni özetleyin](summarize-clipboard.md) ve [ai.translate.translate](../reference/ai.md#ai.translate.translate)
- Sonucu anımsatıcı olarak kaydedin. [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder)
- Tüm tarama yöntemlerine göz atın. [media başvuru kılavuzu](../reference/media.md#media.scan.text)
