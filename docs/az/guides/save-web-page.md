# Veb-səhifəni Markdown kimi saxlayın

`web.evaluate` səhifəni arxa planda yükləyir və orada JavaScript kodunuzu işə salır; kiçik bir skript məqaləni Markdown-a çevirir, Python və ya Node skriptiniz isə onu fayl kimi saxlayır.

## Nə qurursunuz

`save_page.py https://example.com/post` Cove-un qovluğunda `Clippings/<page title>.md` faylını yazır: başlıq, ünvan və məqalənin altbaşlıqları, abzasları, siyahıları, keçidləri və kodu.

Qısa yol olmadan birbaşa Safari-nin genişlənmə menyusundan və ya iOS-un paylaşma vərəqindən skript işə salmaq üçün [Safari və Paylaşma Vərəqindən skriptləri işə salın](safari-and-share.md) səhifəsinə baxın. Aşağıda `web.evaluate` funksiyasının keçidi arxa planda yükləməsini istədiyiniz zaman istifadə olunan qısa yol üsulu verilib.

## Nə lazımdır

- iPhone və ya iPad-də Cove və şəbəkə bağlantısı.
- İcazə tələb olunmur.

## Səhifə skripti

`web.evaluate` JavaScript-i yüklənmiş səhifənin daxilində asinxron funksiyanın gövdəsi kimi işə salır və `return` etdiyi dəyəri qaytarır. Bunu `Scripts/page-to-markdown.js` kimi saxlayın; həm Python, həm də Node skriptləri ondan istifadə edir.

```js
const root = document.querySelector('article') || document.querySelector('main') || document.body;
const skip = new Set(['SCRIPT', 'STYLE', 'NAV', 'FOOTER', 'HEADER', 'ASIDE', 'NOSCRIPT', 'FORM']);
const tick = String.fromCharCode(96);

function inline(node) {
  let out = '';
  for (const child of node.childNodes) {
    if (child.nodeType === Node.TEXT_NODE) { out += child.textContent.replace(/\s+/g, ' '); continue; }
    if (child.nodeType !== Node.ELEMENT_NODE || skip.has(child.tagName)) continue;
    const text = inline(child);
    if (child.tagName === 'A' && child.href) out += '[' + text.trim() + '](' + child.href + ')';
    else if (child.tagName === 'STRONG' || child.tagName === 'B') out += '**' + text + '**';
    else if (child.tagName === 'EM' || child.tagName === 'I') out += '*' + text + '*';
    else if (child.tagName === 'CODE') out += tick + child.textContent + tick;
    else if (child.tagName === 'BR') out += '\n';
    else out += text;
  }
  return out;
}

function block(node, lines) {
  for (const child of node.children) {
    const tag = child.tagName;
    if (skip.has(tag)) continue;
    if (/^H[1-6]$/.test(tag)) lines.push('#'.repeat(Number(tag[1])) + ' ' + inline(child).trim());
    else if (tag === 'P') lines.push(inline(child).trim());
    else if (tag === 'UL' || tag === 'OL') {
      [...child.children].forEach((li, i) => lines.push((tag === 'OL' ? (i + 1) + '. ' : '- ') + inline(li).trim()));
    } else if (tag === 'PRE') lines.push(tick.repeat(3) + '\n' + child.textContent.trimEnd() + '\n' + tick.repeat(3));
    else if (tag === 'IMG' && child.src) lines.push('![' + (child.alt || '') + '](' + child.src + ')');
    else block(child, lines);
  }
  return lines;
}

return { title: document.title, url: location.href, markdown: block(root, []).filter((l) => l.trim()).join('\n\n') };
```

Məqsədli şəkildə qısa yazılıb. Özünü JavaScript ilə quran səhifələr üçün skript işə düşməzdən əvvəl gözləniləcək CSS selektoru — `wait_for` (Python) və ya `waitFor` (Node) lazım ola bilər.

<a id="in-python"></a>

## Python-da skript

Bunu `Scripts/save_page.py` kimi saxlayın.

```python
import re
import sys
from pathlib import Path

import cove

here = Path(__file__).parent
url = sys.argv[1] if len(sys.argv) > 1 else cove.shortcuts.get_input()
if not url:
    url = cove.ui.prompt(title="Save which page?", fields=[{"placeholder": "https://", "keyboard": "url"}])
if not url:
    sys.exit("No page given.")

page = cove.web.evaluate(url=url.strip(), script=(here / "page-to-markdown.js").read_text(), timeout=60)

name = re.sub(r"[^\w\- ]+", "", page["title"]).strip()[:80] or "page"
folder = here.parent / "Clippings"
folder.mkdir(exist_ok=True)
path = folder / f"{name}.md"
path.write_text(f"# {page['title']}\n\n<{page['url']}>\n\n{page['markdown']}\n")

print(path)
cove.shortcuts.set_output(value=str(path))
```

Səhifə ardıcıllıqla buradan götürülür: birinci arqument, qısa yolun girişi və ya ekrandakı sual. Ləğv düyməsinə toxunduqda `ui.prompt` `None` qaytarır.

Python-un öz alətlərinə üstünlük verirsinizsə, `cove.web.get_html(url=...)` JavaScript işə düşdükdən sonra səhifənin HTML-ni qaytarır və Beautiful Soup (əvvəlcədən quraşdırılıb) onu hissələrə ayıra bilər.

<a id="in-node"></a>

## Node-da skript

Bunu `Scripts/save-page.mjs` kimi saxlayın.

```js
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { shortcuts, ui, web } from 'cove';

const here = new URL('./', import.meta.url);
let url = process.argv[2] ?? (await shortcuts.getInput());
if (!url) url = await ui.prompt({ title: 'Save which page?', fields: [{ placeholder: 'https://', keyboard: 'url' }] });
if (!url) {
  console.error('No page given.');
  process.exit(1);
}

const script = readFileSync(new URL('page-to-markdown.js', here), 'utf8');
const page = await web.evaluate({ url: url.trim(), script, timeout: 60 });

const name = page.title.replace(/[^\w\- ]+/g, '').trim().slice(0, 80) || 'page';
const folder = new URL('../Clippings/', here);
mkdirSync(folder, { recursive: true });
const path = new URL(encodeURIComponent(name) + '.md', folder);
writeFileSync(path, `# ${page.title}\n\n<${page.url}>\n\n${page.markdown}\n`);

console.log(decodeURIComponent(path.pathname));
await shortcuts.setOutput({ value: decodeURIComponent(path.pathname) });
```

## İşə salın

Cove-un terminalında, Cove qovluğundan:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Yaxud skripti açın və İşə sal düyməsinə toxunun: sizdən ünvanı soruşacaq.

## Safari-nin paylaşma menyusundan

Qısa yol paylaşma menyusunda yerləşə və səhifəni skriptinizə ötürə bilər:

1. Qısa yollarda yeni qısa yol yaradın. Təfərrüatlarda **Paylaşma vərəqində göstər** seçimini aktiv edin və URL-ləri qəbul etməsinə icazə verin.
2. Cove-un **Run Shell Command** əməlini əlavə edin. Əmr: `python3 Scripts/save_page.py`. Giriş: Qısa yol girişi.
3. İstəsəniz, saxlanmış faylın yolunu görmək üçün Nəticəni göstər əməlini əlavə edin.

Safari-də Paylaş düyməsinə toxunun və qısa yolu seçin. Əmr Cove-u açmadan Cove qovluğunda işə düşür. Skript ünvanı `shortcuts.getInput()` ilə oxuyur və yolu `shortcuts.set_output()` ilə qaytarır. Ətraflı məlumat üçün [Qısa yollardan skriptləri işə salın](shortcuts.md) səhifəsinə baxın.

Paylaşma menyusundan işə salındıqda skriptin pəncərəsi olmur, buna görə də `ui.prompt` `needs-foreground` xətası ilə uğursuz olacaq. O, yalnız heç bir ünvan daxil edilmədikdə işə düşür.

## Başqa yerdə surətini saxlayın

Onu Cove-da işə saldığınız zaman faylı da təklif edə bilərsiniz:

- `cove.data.file_export.save(path=str(path))` Fayllar tətbiqində istənilən yerdə surətini saxlamağa imkan verir.
- `cove.device.share_sheet.share(paths=[str(path)])` paylaşma vərəqini (Qeydlər, Mail, AirDrop) açır.

Hər ikisi üçün Cove ekranda açıq olmalıdır və onları bağladığınız zaman `None` qaytarırlar.

## Nə səhv gedə bilər

- `timeout`: səhifə vaxtında yüklənmədi. `timeout` dəyərini artırın (290 saniyəyə qədər) və ya şəbəkəni yoxlayın.
- `busy`: eyni anda dörddən çox `web.*` səhifəsi yüklənir. Gözləyin və yenidən cəhd edin.
- `invalid-input`: ünvan http və ya https keçidi deyil.
- Markdown boşdur və ya içində menyular var: səhifə mətnini `article` və `main` elementlərindən kənarda saxlayır. Səhifə skriptinin ilk sətrini düzgün CSS selektoruna dəyişin.

## Növbəti addımlar

- Daha qısa nümunə: Cove-un Nümunələr bölməsindəki `cove-sdk` qovluğunda yerləşən `web_summary.mjs` `web.evaluate` ilə səhifənin başlığını və mətnini götürür və onu cihazda xülasə edir.
- Bunun əvəzinə səhifənin şəklini çəkin: [web.screenshot](../reference/web.md#web.screenshot).
- Saxlanmış mətni cihazda xülasə edin: [Buferi xülasə edin](summarize-clipboard.md).
