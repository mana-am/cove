# Zapisywanie strony WWW jako Markdown

`web.evaluate` ładuje stronę w tle i wykonuje w niej Twój kod JavaScript; mały skrypt zamienia tam artykuł na Markdown, a Twój skrypt w Pythonie lub Node zapisuje go jako plik.

## Co zbudujesz

`save_page.py https://example.com/post` zapisuje plik `Clippings/<page title>.md` w folderze Cove: tytuł, adres oraz nagłówki, akapity, listy, linki i kod z artykułu.

Aby uruchomić skrypt bezpośrednio z menu rozszerzeń Safari lub arkusza udostępniania iOS bez użycia skrótu, zobacz [Uruchamianie skryptów z Safari i arkusza udostępniania](safari-and-share.md). Poniżej opisano sposób ze skrótem, gdy chcesz, aby `web.evaluate` pobrało link w tle.

## Czego potrzebujesz

- Cove na iPhonie lub iPadzie oraz połączenia z siecią.
- Żadnych uprawnień.

## Skrypt strony

`web.evaluate` uruchamia kod JavaScript jako treść funkcji asynchronicznej wewnątrz załadowanej strony i zwraca to, co zwróci `return`. Zapisz go jako `Scripts/page-to-markdown.js` — korzystają z niego oba skrypty, w Pythonie i Node.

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

Celowo jest krótki. Strony budowane za pomocą JavaScriptu mogą wymagać parametru `wait_for` (Python) lub `waitFor` (Node): selektora CSS, na który należy poczekać przed uruchomieniem skryptu.

<a id="in-python"></a>

## Skrypt w Pythonie

Zapisz go jako `Scripts/save_page.py`.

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

Adres strony pochodzi kolejno z: pierwszego argumentu, danych wejściowych skrótu lub pytania na ekranie. `ui.prompt` zwraca `None`, gdy stukniesz Anuluj.

Jeśli wolisz własne narzędzia Pythona, `cove.web.get_html(url=...)` zwraca kod HTML strony po wykonaniu jej skryptów JavaScript, a Beautiful Soup (preinstalowane) potrafi go przeanalizować.

<a id="in-node"></a>

## Skrypt w Node

Zapisz go jako `Scripts/save-page.mjs`.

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

## Uruchamianie

W terminalu Cove, z folderu Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Możesz też otworzyć skrypt i stuknąć Uruchom: zapyta o adres.

## Z menu udostępniania Safari

Skrót może znajdować się w menu udostępniania i przekazywać stronę do Twojego skryptu:

1. W aplikacji Skróty utwórz nowy skrót. W jego szczegółach włącz opcję **Pokazuj w arkuszu udostępniania** i pozwól mu odbierać adresy URL.
2. Dodaj czynność Cove **Run Shell Command**. Polecenie: `python3 Scripts/save_page.py`. Dane wejściowe: Dane wejściowe skrótu.
3. Opcjonalnie dodaj Pokaż wynik, aby zobaczyć ścieżkę zapisanego pliku.

W Safari stuknij Udostępnij i wybierz skrót. Polecenie wykona się w folderze Cove bez otwierania aplikacji Cove. Skrypt odczytuje adres za pomocą `shortcuts.getInput()` i zwraca ścieżkę za pomocą `shortcuts.set_output()`. Więcej informacji znajdziesz w [Uruchamianie skryptów ze Skrótów](shortcuts.md).

Z poziomu menu udostępniania skrypt nie ma okna, więc `ui.prompt` zakończyłoby się błędem `needs-foreground`. Jest ono wywoływane tylko wtedy, gdy nie przekazano żadnego adresu.

## Zachowaj kopię w innym miejscu

Gdy uruchamiasz skrypt w Cove, możesz również udostępnić plik:

- `cove.data.file_export.save(path=str(path))` pozwala zapisać kopię w dowolnym miejscu w aplikacji Pliki.
- `cove.device.share_sheet.share(paths=[str(path)])` otwiera arkusz udostępniania (Notatki, Poczta, AirDrop).

Obie funkcje wymagają otwartej aplikacji Cove na ekranie i zwracają `None` po ich zamknięciu.

## Co może pójść nie tak

- `timeout`: strona nie załadowała się na czas. Zwiększ `timeout` (do 290 sekund) lub sprawdź sieć.
- `busy`: jednocześnie ładuje się więcej niż cztery strony `web.*`. Poczekaj i spróbuj ponownie.
- `invalid-input`: adres nie jest linkiem http ani https.
- Markdown jest pusty lub zawiera menu: strona przechowuje tekst poza elementami `article` i `main`. Zmień pierwszą linię skryptu strony na odpowiedni selektor CSS.

## Następne kroki

- Krótszy przykład: `web_summary.mjs` w folderze `cove-sdk` w Przykładach Cove pobiera tytuł i tekst strony za pomocą `web.evaluate` i podsumowuje je na urządzeniu.
- Zrób zamiast tego zrzut strony: [web.screenshot](../reference/web.md#web.screenshot).
- Podsumuj zapisany tekst na urządzeniu: [Podsumowywanie zawartości schowka](summarize-clipboard.md).
