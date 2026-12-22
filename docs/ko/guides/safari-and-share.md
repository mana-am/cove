# Safari 및 공유 시트에서 스크립트 실행하기

Cove에는 두 가지 iOS 확장 프로그램이 포함되어 있습니다. 웹페이지를 변경하는 사용자 스크립트와 현재 페이지에서 작동하는 Cove 스크립트를 위한 **Safari 확장 프로그램**, 그리고 모든 앱에서 텍스트, 링크, 사진 및 파일을 스크립트로 보낼 수 있는 **공유 확장 프로그램**입니다.

## 스크립트 저장 위치

파일 앱의 나의 iPhone/iPad › Cove 최상단에 있는 두 폴더에 스크립트를 넣으세요.

- `Safari Scripts`: Safari용 스크립트(`*.user.js` 페이지 스크립트 및 `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove 스크립트).
- `Share Scripts`: iOS 공유 시트에서 제공되는 Cove 스크립트.

Cove를 나갈 때마다 Cove는 스크립트 목록과 `*.user.js` 파일을 확장 프로그램으로 복사합니다. `Safari Scripts`를 즉시 동기화하고 확장 프로그램이 인식하는 항목을 확인할 수도 있습니다.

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

## Safari 사용자 스크립트 (`*.user.js`)

`Safari Scripts`에 있는 `.user.js` 파일은 표준 브라우저 API를 사용하여 Safari 내부에서 직접 실행됩니다.

- **일치하는 사이트에서 자동 실행**: `@match` 또는 `@include`(및 선택적 `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`)가 포함된 `// ==UserScript==` 헤더를 추가하세요.
- **메뉴에서 요청 시 실행**: `@match`와 `@include`를 생략하세요. Safari의 확장 프로그램 메뉴에서 스크립트를 선택할 때만 실행되며, `return`하는 값이 메뉴에 표시됩니다.
- **Cove로 전달**: 페이지 스크립트는 기기 API를 직접 사용할 수 없으므로, cove.run('script.py', data)를 호출하여 Cove를 열고 현재 페이지와 추가 `data`를 전달해 `Safari Scripts`의 Cove 스크립트를 실행하세요.

다음 내용을 `Safari Scripts/reading_mode.user.js`로 저장하세요.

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

**설정 › 앱 › Safari › 확장 프로그램 › Cove**에서 확장 프로그램을 한 번 켜고, 원하는 사이트에서 허용하세요.

## 현재 Safari 페이지에서 Cove 스크립트 실행하기

`Safari Scripts`에 있는 모든 `.py`, `.mjs`, `.js`, `.ts` 또는 `.sh` 스크립트는 Safari의 페이지 메뉴 › **Cove**에 나타납니다. 이를 선택하면 페이지의 URL, 제목, 선택한 텍스트, 일반 텍스트 및 HTML(각각 최대 1 MB)이 Cove로 전송되고 스크립트가 실행됩니다.

`extension.safari.getInput`으로 페이지를 읽고, `extension.safari.setResult`로 요약(및 Safari로 돌아갔을 때 페이지에서 다시 실행할 선택적 JavaScript)을 전송하세요.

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

## 모든 앱에서 공유된 항목 처리하기 (`Share Scripts`)

Cove 폴더 최상단의 `Share Scripts`에 스크립트를 넣은 다음, 공유 확장 프로그램이 이를 인식할 수 있도록 Cove를 한 번 나가세요.

1. 사진, Safari, 메모 또는 파일에서 **공유** › **Cove**(처음에는 **더 보기** 아래에 있음)를 탭하고 스크립트를 선택하세요.
2. 공유 시트가 항목을 저장하고 Cove를 열라는 안내를 표시합니다(iOS 공유 확장 프로그램은 스스로 앱을 전환할 수 없습니다).
3. Cove를 여세요. 5분 이내라면 스크립트가 즉시 실행되며, 5분에서 24시간 사이라면 Cove가 먼저 확인을 요청합니다.

`extension.share.getInput`으로 공유된 항목을 읽으세요. 각 항목에는 `type`(`"text"`, `"url"`, `"image"` 또는 `"file"`)이 있습니다. 이미지와 파일은 `~/Cove SDK/Shared`에 복사됩니다.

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

## 바로 사용할 수 있는 예제

Cove는 **Examples › cove-sdk**에 완성된 예제를 제공합니다.

- `Safari Scripts/reading_mode.user.js`: Wikipedia 문서의 스타일을 변경하고 저장 버튼을 추가합니다.
- `Safari Scripts/word_count.user.js`: Safari의 확장 프로그램 메뉴에서 요청 시 단어 수를 셉니다.
- `Safari Scripts/page_to_markdown.py`: 현재 Safari 페이지와 선택한 영역을 Markdown으로 저장하고 Safari에 토스트 알림을 표시합니다.
- `Share Scripts/share_inbox.py`: 공유된 텍스트, 링크, 사진 및 파일을 `Share Inbox/Share Inbox.md`에 추가합니다.

이 두 폴더를 Cove 폴더 최상단으로 복사하고 Cove를 한 번 나갔다가 돌아와 사용해 보세요. 자세한 내용은 [extension.safari](../reference/extension.md#extension.safari.getInput) 및 [extension.share](../reference/extension.md#extension.share.getInput)을 참고하세요.
