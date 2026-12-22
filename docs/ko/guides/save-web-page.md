# 웹 페이지를 Markdown으로 저장하기

`web.evaluate`는 보이지 않는 곳에서 페이지를 불러와 그 안에서 JavaScript를 실행합니다. 페이지 내의 작은 스크립트가 본문을 Markdown으로 변환하면, Python 또는 Node 스크립트가 이를 파일로 저장합니다.

## 만들 내용

`save_page.py https://example.com/post`를 실행하면 Cove 폴더 안에 `Clippings/<page title>.md` 파일이 생성됩니다. 여기에는 제목, 주소, 그리고 글의 제목(헤딩), 단락, 목록, 링크, 코드가 포함됩니다.

단축어 없이 Safari의 확장 프로그램 메뉴나 iOS의 공유 시트에서 직접 스크립트를 실행하려면 [Safari 및 공유 시트에서 스크립트 실행하기](safari-and-share.md)를 참고하세요. 아래는 `web.evaluate`를 사용해 백그라운드에서 링크를 가져오고 싶을 때 사용하는 단축어 방식입니다.

## 준비물

- iPhone 또는 iPad의 Cove, 그리고 네트워크 연결.
- 별도 권한은 필요하지 않습니다.

## 페이지 스크립트

`web.evaluate`는 불러온 페이지 내부에서 JavaScript를 비동기 함수의 본문으로 실행하고 `return`된 값을 반환합니다. 이 코드를 `Scripts/page-to-markdown.js`로 저장하세요. Python과 Node 스크립트 모두 이 파일을 사용합니다.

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

이 코드는 의도적으로 짧게 작성되었습니다. JavaScript로 화면을 구성하는 페이지의 경우 스크립트가 실행되기 전에 대기할 CSS 선택자로 `wait_for`(Python) 또는 `waitFor`(Node)가 필요할 수 있습니다.

<a id="in-python"></a>

## Python 스크립트

이 코드를 `Scripts/save_page.py`로 저장하세요.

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

페이지는 첫 번째 인수, 단축어의 입력, 또는 화면의 질문 창 순서로 전달받습니다. 취소를 탭하면 `ui.prompt`는 `None`을 반환합니다.

Python 자체 도구를 선호한다면 `cove.web.get_html(url=...)`로 JavaScript가 실행된 후의 페이지 HTML을 가져온 뒤, 기본 설치된 Beautiful Soup으로 파싱할 수도 있습니다.

<a id="in-node"></a>

## Node 스크립트

이 코드를 `Scripts/save-page.mjs`로 저장하세요.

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

## 실행하기

Cove의 터미널에서 Cove 폴더를 기준으로 다음을 실행하세요.

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

또는 스크립트를 열고 실행을 탭하면 주소를 묻는 창이 나타납니다.

## Safari 공유 메뉴에서 실행하기

공유 메뉴에 단축어를 등록해 페이지를 스크립트로 넘길 수 있습니다.

1. 단축어 앱에서 새 단축어를 만듭니다. 세부 사항에서 **공유 시트에 보기**를 켜고 URL을 받도록 설정합니다.
2. Cove의 **Run Shell Command** 동작을 추가합니다. 명령어: `python3 Scripts/save_page.py`, 입력: 단축어 입력.
3. 필요에 따라 저장된 파일 경로를 확인할 수 있도록 결과 보기를 추가합니다.

Safari에서 공유를 탭하고 해당 단축어를 선택하세요. Cove를 열지 않고도 Cove 폴더에서 명령이 실행됩니다. 스크립트는 `shortcuts.getInput()`으로 주소를 읽고 `shortcuts.set_output()`으로 경로를 반환합니다. 자세한 내용은 [단축어에서 스크립트 실행하기](shortcuts.md)를 참고하세요.

공유 메뉴에서 실행할 때는 스크립트에 창이 없으므로 `ui.prompt`는 `needs-foreground` 오류로 실패합니다. 이 코드는 주소가 전달되지 않았을 때만 실행됩니다.

## 다른 곳에 사본 저장하기

Cove에서 직접 실행할 때는 파일을 내보낼 수도 있습니다.

- `cove.data.file_export.save(path=str(path))`를 사용하면 파일 앱의 원하는 위치에 사본을 저장할 수 있습니다.
- `cove.device.share_sheet.share(paths=[str(path)])`는 공유 시트(메모, Mail, AirDrop)를 엽니다.

두 메서드 모두 화면에 Cove가 열려 있어야 하며, 창을 닫으면 `None`을 반환합니다.

## 문제 해결

- `timeout`: 제한 시간 내에 페이지가 로드되지 않았습니다. `timeout`을 늘리거나(최대 290초) 네트워크 상태를 확인하세요.
- `busy`: 동시에 4개 이상의 `web.*` 페이지를 불러오고 있습니다. 잠시 후 다시 시도하세요.
- `invalid-input`: 주소가 http 또는 https 링크가 아닙니다.
- Markdown이 비어 있거나 메뉴가 포함되어 있음: 페이지의 본문이 `article`과 `main` 바깥에 있습니다. 페이지 스크립트의 첫 번째 줄을 알맞은 CSS 선택자로 변경하세요.

## 다음 단계

- 더 짧은 예제: Cove의 Examples 내 `cove-sdk` 폴더에 있는 `web_summary.mjs`는 `web.evaluate`로 페이지의 제목과 텍스트를 가져와 기기에서 요약합니다.
- 대신 페이지 스크린샷 찍기: [web.screenshot](../reference/web.md#web.screenshot)
- 저장한 텍스트를 기기에서 요약하기: [클립보드 내용 요약하기](summarize-clipboard.md)
