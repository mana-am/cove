# Safari ve Paylaşım Sayfasından Betik Çalıştırma

Cove iki iOS genişletmesiyle birlikte gelir: bir **Safari genişletmesi** (web sayfalarını değiştiren kullanıcı betikleri ve o anki sayfada çalışan Cove betikleri için) ve bir **Paylaşım genişletmesi** (herhangi bir uygulamadan metin, bağlantı, fotoğraf ve dosyaları betiklerinize göndermek için).

## Betiklerin bulunduğu yer

Betiklerinizi Cove klasörünün en üstündeki iki klasöre koyun (Dosyalar uygulamasında iPhone'umda/iPad'imde › Cove):

- `Safari Scripts`: Safari için betikler (`*.user.js` sayfa betikleri ve `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove betikleri).
- `Share Scripts`: iOS paylaşım sayfasında sunulan Cove betikleri.

Cove'dan her çıktığınızda Cove, betik listesini ve `*.user.js` dosyalarını genişletmelerine kopyalar. Ayrıca `Safari Scripts` klasörünü hemen eşitleyebilir ve genişletmenin neleri gördüğünü kontrol edebilirsiniz:

```python
import cove
print(cove.extension.safari.get_scripts())
```

```js
import { extension } from 'cove';
console.log(await extension.safari.getScripts());
```

```sh
cove call extension.safari.getScripts
```

## Safari kullanıcı betikleri (`*.user.js`)

`Safari Scripts` içindeki bir `.user.js` dosyası, standart tarayıcı API'leriyle doğrudan Safari içinde çalışır.

- **Eşleşen sitelerde otomatik**: `@match` veya `@include` (ve isteğe bağlı olarak `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`) içeren bir `// ==UserScript==` başlığı ekleyin.
- **Menüden isteğe bağlı**: `@match` ve `@include` satırlarını eklemeyin. Betik yalnızca Safari'nin genişletme menüsünden seçtiğinizde çalışır ve `return` ettiği değer menüde gösterilir.
- **Cove'a devretme**: Bir sayfa betiği cihaz API'lerini doğrudan kullanamaz; bu nedenle Cove'u açmak ve `Safari Scripts` içindeki bir Cove betiğini o anki sayfa ile ek `data` verinizle çalıştırmak için cove.run('script.py', data) çağrısını yapın.

Bunu `Safari Scripts/reading_mode.user.js` olarak kaydedin:

```js
// ==UserScript==
// @name        Reading mode
// @description Easier-to-read Wikipedia articles
// @match       *://*.wikipedia.org/wiki/*
// @exclude     *://*.wikipedia.org/wiki/Special:*
// @run-at      document-end
// ==/UserScript==

const style = document.createElement('style');
style.textContent = '#mw-content-text { font-size: 1.08em; line-height: 1.7; max-width: 42em; }';
document.head.append(style);

const button = document.createElement('button');
button.textContent = 'Save in Cove';
button.style.cssText = 'position:fixed;right:12px;bottom:16px;z-index:2147483647;padding:8px 12px;border-radius:10px;border:0;background:#0a84ff;color:#fff;font:14px -apple-system,sans-serif';
button.addEventListener('click', () => cove.run('save_from_safari.py', { from: 'reading mode' }));
document.body.append(button);
```

Genişletmeyi **Ayarlar › Uygulamalar › Safari › Genişletmeler › Cove** yolundan bir kez açın ve istediğiniz sitelerde izin verin.

## O anki Safari sayfasında bir Cove betiği çalıştırma

`Safari Scripts` içindeki herhangi bir `.py`, `.mjs`, `.js`, `.ts` veya `.sh` betiği Safari'nin sayfa menüsünde › **Cove** altında görünür. Seçtiğinizde sayfanın URL'si, başlığı, seçili metni, düz metni ve HTML'i (her biri en fazla 1 MB) Cove'a gönderilir ve betik çalıştırılır.

Sayfayı `extension.safari.getInput` ile okuyun ve bir özeti (artı Safari'ye döndüğünüzde sayfada çalıştırılacak isteğe bağlı JavaScript'i) `extension.safari.setResult` ile gönderin:

```python
from pathlib import Path
import cove

page = cove.extension.safari.get_input()
if page is None:
    print("Pick this script from Safari's page menu › Cove.")
else:
    out = Path(__file__).resolve().parents[1] / "Web Clips" / "latest.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text(f"# {page['title']}\n\n<{page['url']}>\n\n{page['text']}\n")
    note = f"Saved {len(page['text'].split())} words to Web Clips/latest.md"
    cove.extension.safari.set_result(value=note, js="alert(result);")
```

```js
import { mkdirSync, writeFileSync } from 'node:fs';
import { extension } from 'cove';

const page = await extension.safari.getInput();
if (!page) {
  console.log("Pick this script from Safari's page menu › Cove.");
} else {
  const dir = new URL('../Web Clips/', import.meta.url);
  mkdirSync(dir, { recursive: true });
  writeFileSync(new URL('latest.md', dir), `# ${page.title}\n\n<${page.url}>\n\n${page.text}\n`);
  const note = `Saved ${page.text.split(/\s+/).length} words to Web Clips/latest.md`;
  await extension.safari.setResult({ value: note, js: 'alert(result);' });
}
```

## Herhangi bir uygulamadan paylaşılan öğeleri işleme (`Share Scripts`)

Cove klasörünün en üstündeki `Share Scripts` klasörüne bir betik koyun, ardından paylaşım genişletmesinin bunu tanıması için Cove'dan bir kez çıkın.

1. Fotoğraflar, Safari, Notlar veya Dosyalar uygulamasında **Paylaş** › **Cove** (ilk seferde **Daha Fazla** altında) öğesine dokunun ve betiğinizi seçin.
2. Paylaşım sayfası öğeleri kaydeder ve Cove'u açmanızı söyler (iOS paylaşım genişletmeleri kendi başlarına uygulama değiştiremez).
3. Cove'u açın: 5 dakikadan az süre geçtiyse betiğiniz hemen çalışır; 5 dakika ile 24 saat arasındaysa Cove önce size sorar.

Paylaşılan öğeleri `extension.share.getInput` ile okuyun. Her öğenin `type` alanı vardır (`"text"`, `"url"`, `"image"` veya `"file"`). Görseller ve dosyalar `~/Cove SDK/Shared` içine kopyalanır:

```python
import cove

items = cove.extension.share.get_input()
if items is None:
    print("Share text, links, photos or files to Cove and pick this script.")
else:
    for item in items:
        if item["type"] == "text":
            print("Text:", item["text"])
        elif item["type"] == "url":
            print("URL:", item["url"])
        else:
            print(item["type"], item["name"], "->", item["path"])
    cove.ui.toast(text=f"Received {len(items)} item(s)", style="success")
```

```js
import { extension, ui } from 'cove';

const items = await extension.share.getInput();
if (!items) {
  console.log('Share text, links, photos or files to Cove and pick this script.');
} else {
  for (const item of items) {
    if (item.type === 'text') console.log('Text:', item.text);
    else if (item.type === 'url') console.log('URL:', item.url);
    else console.log(item.type, item.name, '->', item.path);
  }
  await ui.toast({ text: `Received ${items.length} item(s)`, style: 'success' });
}
```

## Hazır örnekler

Cove, **Examples › cove-sdk** içinde eksiksiz örnekler sunar:

- `Safari Scripts/reading_mode.user.js`: Wikipedia makalelerini yeniden stillendirir ve bir Kaydet düğmesi ekler.
- `Safari Scripts/word_count.user.js`: Safari'nin genişletme menüsünden isteğe bağlı olarak sözcük sayar.
- `Safari Scripts/page_to_markdown.py`: o anki Safari sayfasını ve seçimi Markdown olarak kaydeder ve Safari'de bir bildirim gösterir.
- `Share Scripts/share_inbox.py`: paylaşılan metin, bağlantı, fotoğraf ve dosyaları `Share Inbox/Share Inbox.md` dosyasına ekler.

Denemek için bu iki klasörü Cove klasörünün en üstüne kopyalayın ve Cove'dan bir kez çıkın. Tüm ayrıntılar: [extension.safari](../reference/extension.md#extension.safari.getInput) ve [extension.share](../reference/extension.md#extension.share.getInput).
