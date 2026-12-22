# Uruchamiaj skrypty z Safari i arkusza udostępniania

Cove zawiera dwa rozszerzenia dla iOS: **rozszerzenie Safari** (do skryptów użytkownika modyfikujących strony internetowe oraz skryptów Cove działających na bieżącej stronie) i **rozszerzenie Udostępnij** (do wysyłania tekstu, linków, zdjęć i plików z dowolnej aplikacji do Twoich skryptów).

## Gdzie znajdują się skrypty

Umieść swoje skrypty w dwóch folderach na najwyższym poziomie folderu Cove (Na moim iPhonie/iPadzie › Cove w aplikacji Pliki):

- `Safari Scripts`: skrypty dla Safari (skrypty stron `*.user.js` oraz skrypty Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: skrypty Cove dostępne w arkuszu udostępniania iOS.

Za każdym razem, gdy opuszczasz Cove, aplikacja kopiuje listę skryptów i pliki `*.user.js` do swoich rozszerzeń. Możesz też od razu zsynchronizować `Safari Scripts` i sprawdzić, co widzi rozszerzenie:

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

## Skrypty użytkownika w Safari (`*.user.js`)

Plik `.user.js` w `Safari Scripts` działa bezpośrednio w Safari ze standardowymi interfejsami API przeglądarki.

- **Automatycznie na pasujących stronach**: dodaj nagłówek `// ==UserScript==` z `@match` lub `@include` (oraz opcjonalnie `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Na żądanie z menu**: pomiń `@match` i `@include`. Skrypt uruchomi się tylko wtedy, gdy wybierzesz go w menu rozszerzenia Safari, a wszystko, co zwróci przez `return`, zostanie pokazane w menu.
- **Przekazywanie do Cove**: skrypt strony nie może bezpośrednio korzystać z interfejsów API urządzenia, więc wywołaj cove.run('script.py', data), aby otworzyć Cove i uruchomić skrypt Cove w `Safari Scripts` z bieżącą stroną i Twoimi dodatkowymi danymi `data`.

Zapisz to jako `Safari Scripts/reading_mode.user.js`:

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

Włącz rozszerzenie raz w **Ustawienia › Aplikacje › Safari › Rozszerzenia › Cove** i zezwól mu na dostęp do wybranych witryn.

## Uruchamianie skryptu Cove na bieżącej stronie Safari

Dowolny skrypt `.py`, `.mjs`, `.js`, `.ts` lub `.sh` w `Safari Scripts` pojawia się w menu strony Safari › **Cove**. Wybranie go wysyła adres URL strony, tytuł, zaznaczony tekst, zwykły tekst i kod HTML (po maksymalnie 1 MB każdy) do Cove i uruchamia skrypt.

Odczytaj stronę za pomocą `extension.safari.getInput` i wyślij podsumowanie (oraz opcjonalny kod JavaScript do uruchomienia na stronie po powrocie do Safari) za pomocą `extension.safari.setResult`:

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

## Obsługa udostępnionych elementów z dowolnej aplikacji (`Share Scripts`)

Umieść skrypt w `Share Scripts` na najwyższym poziomie folderu Cove, a następnie opuść Cove raz, aby rozszerzenie udostępniania go wykryło.

1. W aplikacji Zdjęcia, Safari, Notatki lub Pliki stuknij **Udostępnij** › **Cove** (za pierwszym razem pod **Więcej**) i wybierz swój skrypt.
2. Arkusz udostępniania zapisuje elementy i prosi o otwarcie Cove (rozszerzenia udostępniania iOS nie mogą samodzielnie przełączać aplikacji).
3. Otwórz Cove: jeśli minęło mniej niż 5 minut, skrypt uruchomi się od razu; między 5 minutami a 24 godzinami Cove najpierw zapyta.

Odczytaj udostępnione elementy za pomocą `extension.share.getInput`. Każdy element ma właściwość `type` (`"text"`, `"url"`, `"image"` lub `"file"`). Obrazy i pliki są kopiowane do `~/Cove SDK/Shared`:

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

## Gotowe przykłady

Cove zawiera kompletne przykłady w **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: zmienia styl artykułów Wikipedii i dodaje przycisk Zapisz.
- `Safari Scripts/word_count.user.js`: zlicza słowa na żądanie z menu rozszerzenia Safari.
- `Safari Scripts/page_to_markdown.py`: zapisuje bieżącą stronę Safari i zaznaczenie jako Markdown oraz wyświetla powiadomienie w Safari.
- `Share Scripts/share_inbox.py`: dopisuje udostępniony tekst, linki, zdjęcia i pliki do `Share Inbox/Share Inbox.md`.

Skopiuj te dwa foldery na najwyższy poziom folderu Cove i opuść Cove raz, aby je wypróbować. Pełne szczegóły: [extension.safari](../reference/extension.md#extension.safari.getInput) oraz [extension.share](../reference/extension.md#extension.share.getInput).
