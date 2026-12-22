# Safari və Paylaşım vərəqindən skriptləri işlətmək

Cove iki iOS genişlənməsi ilə təchiz olunub: **Safari genişlənməsi** (veb səhifələri dəyişdirən istifadəçi skriptləri və cari səhifə üzərində işləyən Cove skriptləri üçün) və **Paylaşım genişlənməsi** (istənilən tətbiqdən mətn, link, foto və faylları skriptlərinizə göndərmək üçün).

## Skriptlər harada yerləşir

Skriptlərinizi Cove qovluğunun yuxarı hissəsindəki iki qovluğa yerləşdirin (Fayllar tətbiqində iPhone-umda/iPad-imdə › Cove):

- `Safari Scripts`: Safari üçün skriptlər (`*.user.js` səhifə skriptləri və `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove skriptləri).
- `Share Scripts`: iOS paylaşım vərəqində təklif olunan Cove skriptləri.

Cove-dan hər dəfə çıxanda, Cove skript siyahısını və `*.user.js` fayllarını genişlənmələrinə kopyalayır. Siz həmçinin `Safari Scripts` qovluğunu dərhal sinxronizasiya edib genişlənmənin nəyi gördüyünü yoxlaya bilərsiniz:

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

## Safari istifadəçi skriptləri (`*.user.js`)

`Safari Scripts` qovluğundakı `.user.js` faylı standart brauzer API-ləri ilə birbaşa Safari daxilində işləyir.

- **Uyğun saytlarda avtomatik**: `@match` və ya `@include` (üstəgəl istəyə bağlı `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`) ilə `// ==UserScript==` başlığı əlavə edin.
- **Menyudan tələb üzrə**: `@match` və `@include` sətirlərini buraxın. Skript yalnız Safari-nin genişlənmə menyusundan seçdiyiniz zaman işləyir və onun `return` etdiyi nəticə menyuda göstərilir.
- **Cove-a ötürmə**: səhifə skripti cihaz API-lərindən birbaşa istifadə edə bilməz, buna görə də Cove-u açmaq və `Safari Scripts` qovluğundakı Cove skriptini cari səhifə və əlavə `data` ilə işlətmək üçün cove.run('script.py', data) çağırın.

Bunu `Safari Scripts/reading_mode.user.js` kimi yadda saxlayın:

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

Genişlənməni bir dəfə **Parametrlər › Tətbiqlər › Safari › Genişlənmələr › Cove** bölməsindən yandırın və istədiyiniz saytlarda ona icazə verin.

## Cari Safari səhifəsində Cove skriptini işlətmək

`Safari Scripts` qovluğundakı istənilən `.py`, `.mjs`, `.js`, `.ts` və ya `.sh` skripti Safari-nin səhifə menyusunda › **Cove** bölməsində görünür. Onu seçdikdə səhifənin URL-i, başlığı, seçilmiş mətni, adi mətni və HTML-i (hər biri 1 MB-a qədər) Cove-a göndərilir və skript işə düşür.

Səhifəni `extension.safari.getInput` ilə oxuyun və xülasəni (üstəgəl Safari-yə qayıtdıqda səhifədə işlədiləcək istəyə bağlı JavaScript-i) `extension.safari.setResult` ilə göndərin:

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

## İstənilən tətbiqdən paylaşılan elementləri idarə etmək (`Share Scripts`)

Cove qovluğunun yuxarı hissəsindəki `Share Scripts` qovluğuna bir skript qoyun, sonra paylaşım genişlənməsinin onu tanıması üçün Cove-dan bir dəfə çıxın.

1. Fotolar, Safari, Qeydlər və ya Fayllar tətbiqində **Paylaş** › **Cove** (ilk dəfə **Daha çox** altında) toxunun və skriptinizi seçin.
2. Paylaşım vərəqi elementləri yadda saxlayır və Cove-u açmağı bildirir (iOS paylaşım genişlənmələri tətbiqləri özbaşına dəyişə bilmir).
3. Cove-u açın: 5 dəqiqədən az vaxt keçibsə, skriptiniz dərhal işləyir; 5 dəqiqə ilə 24 saat arasındadırsa, Cove əvvəlcə soruşur.

Paylaşılan elementləri `extension.share.getInput` ilə oxuyun. Hər elementin `type` (`"text"`, `"url"`, `"image"` və ya `"file"`) sahəsi var. Şəkillər və fayllar `~/Cove SDK/Shared` qovluğuna kopyalanır:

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

## Hazır nümunələr

Cove **Examples › cove-sdk** qovluğunda tam nümunələr təqdim edir:

- `Safari Scripts/reading_mode.user.js`: Wikipedia məqalələrinin üslubunu yeniləyir və Yadda saxla düyməsi əlavə edir.
- `Safari Scripts/word_count.user.js`: Safari-nin genişlənmə menyusundan tələb üzrə sözləri sayır.
- `Safari Scripts/page_to_markdown.py`: cari Safari səhifəsini və seçimi Markdown kimi yadda saxlayır və Safari-də bildiriş göstərir.
- `Share Scripts/share_inbox.py`: paylaşılan mətn, link, foto və faylları `Share Inbox/Share Inbox.md` faylına əlavə edir.

Onları sınamaq üçün bu iki qovluğu Cove qovluğunun yuxarı hissəsinə kopyalayın və Cove-dan bir dəfə çıxın. Tam təfərrüatlar: [extension.safari](../reference/extension.md#extension.safari.getInput) və [extension.share](../reference/extension.md#extension.share.getInput).
