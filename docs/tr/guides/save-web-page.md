# Bir web sayfasını Markdown olarak kaydedin

`web.evaluate` bir sayfayı arka planda yükler ve içinde JavaScript kodunuzu çalıştırır; oradaki küçük bir betik makaleyi Markdown'a dönüştürür, Python veya Node betiğiniz de bunu dosya olarak kaydeder.

## Ne oluşturursunuz

`save_page.py https://example.com/post`, Cove klasörüne `Clippings/<page title>.md` dosyasını yazar: başlık, adres ve makalenin başlıkları, paragrafları, listeleri, bağlantıları ve kodları.

Kestirme olmadan doğrudan Safari'nin genişletme menüsünden veya iOS paylaşım sayfasından betik çalıştırmak için [Safari ve Paylaşım Sayfasından betik çalıştırma](safari-and-share.md) bölümüne bakın. Aşağıda, `web.evaluate`'in bir bağlantıyı arka planda getirmesini istediğinizde kullanacağınız kestirme yolu yer almaktadır.

## Gerekenler

- iPhone veya iPad'de Cove ve ağ bağlantısı.
- İzin gerekmez.

## Sayfa betiği

`web.evaluate`, JavaScript kodunu yüklenen sayfanın içinde bir async işlevin gövdesi olarak çalıştırır ve `return` ettiği değeri döndürür. Bunu `Scripts/page-to-markdown.js` olarak kaydedin; hem Python hem de Node betikleri bunu kullanır.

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

Bilinçli olarak kısa tutulmuştur. Kendini JavaScript ile oluşturan sayfalar için `wait_for` (Python) veya `waitFor` (Node) gerekebilir: betik çalışmadan önce beklenecek bir CSS seçici.

<a id="in-python"></a>

## Python'daki betik

Bunu `Scripts/save_page.py` olarak kaydedin.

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

Sayfa sırasıyla şunlardan gelir: ilk argüman, bir kestirmenin girdisi veya ekrandaki bir soru. Vazgeç'e dokunduğunuzda `ui.prompt` `None` döndürür.

Python'ın kendi araçlarını tercih ederseniz, `cove.web.get_html(url=...)` JavaScript çalıştıktan sonraki sayfa HTML'ini döndürür ve önceden yüklenmiş olan Beautiful Soup bunu ayrıştırabilir.

<a id="in-node"></a>

## Node'daki betik

Bunu `Scripts/save-page.mjs` olarak kaydedin.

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

## Çalıştırın

Cove'un terminalinde, Cove klasörünün içinden:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Veya betiği açıp Çalıştır'a dokunun: adresi soracaktır.

## Safari'nin paylaşım menüsünden

Bir kestirme paylaşım menüsünde durup sayfayı betiğinize aktarabilir:

1. Kestirmeler'de yeni bir kestirme oluşturun. Ayrıntılarında **Paylaşım Sayfasında Göster**'i açın ve URL'leri almasına izin verin.
2. Cove'un **Kabuk Komutu Çalıştır** eylemini ekleyin. Komut: `python3 Scripts/save_page.py`. Girdi: Kestirme Girdisi.
3. İsteğe bağlı olarak kaydedilen dosyanın yolunu görmek için Sonucu Göster ekleyin.

Safari'de Paylaş'a dokunun ve kestirmeyi seçin. Komut, Cove'u açmadan Cove klasöründe çalışır. Betik adresi `shortcuts.getInput()` ile okur ve yolu `shortcuts.set_output()` ile döndürür. Daha fazlası için [Kestirmelerden betik çalıştırma](shortcuts.md) bölümüne bakın.

Paylaşım menüsünden çalıştırıldığında betiğin penceresi yoktur, bu yüzden `ui.prompt` `needs-foreground` hatasıyla başarısız olur. Yalnızca hiçbir adres gelmediğinde bu noktaya ulaşılır.

## Başka bir yerde kopya tutun

Cove'da çalıştırdığınızda dosyayı dışa aktarma seçeneği de sunabilirsiniz:

- `cove.data.file_export.save(path=str(path))` Dosyalar uygulamasında istediğiniz yere bir kopya kaydetmenizi sağlar.
- `cove.device.share_sheet.share(paths=[str(path)])` paylaşım sayfasını açar (Notlar, Mail, AirDrop).

Her ikisi de Cove'un ekranda açık olmasını gerektirir ve kapattığınızda `None` döndürür.

## Neler ters gidebilir

- `timeout`: sayfa zamanında yüklenmedi. `timeout` değerini artırın (290 saniyeye kadar) veya ağı kontrol edin.
- `busy`: aynı anda dörtten fazla `web.*` sayfası yükleniyor. Bekleyip tekrar deneyin.
- `invalid-input`: adres bir http veya https bağlantısı değil.
- Markdown boş veya içinde menüler var: sayfa metnini `article` ve `main` dışında tutuyor. Sayfa betiğinin ilk satırını doğru CSS seçicisiyle değiştirin.

## Sonraki adımlar

- Daha kısa bir örnek: Cove'un Örnekler klasöründeki `cove-sdk` içinde yer alan `web_summary.mjs`, `web.evaluate` ile bir sayfanın başlığını ve metnini alır ve aygıtta özetler.
- Bunun yerine sayfanın görüntüsünü alın: [web.screenshot](../reference/web.md#web.screenshot).
- Kaydedilen metni aygıtta özetleyin: [Panoyu özetleyin](summarize-clipboard.md).
