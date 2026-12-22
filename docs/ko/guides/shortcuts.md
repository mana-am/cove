# 단축어와 링크에서 스크립트 실행하기

단축어의 Cove 동작으로 Cove를 열지 않고 Python, Node, 셸 스크립트를 실행할 수 있습니다. `shortcuts.getInput`과 `shortcuts.setOutput`으로 텍스트를 주고받고, `shortcuts.run`으로 스크립트에서 단축어를 호출할 수 있습니다. `cove://run` 링크로는 어디서든 스크립트를 시작할 수 있습니다.

## 단축어의 Cove 동작

| 동작 | 하는 일 |
| --- | --- |
| **Python 코드 실행** | 입력한 코드를 Cove를 열지 않고 Cove Python에서 실행합니다. 인수는 `sys.argv[1:]`로 전달되고, 코드가 출력한 내용이 반환됩니다. |
| **Python 스크립트 실행** | `Scripts/report.py`처럼 Cove 폴더에 있는 `.py` 파일을 Cove를 열지 않고 실행합니다. 인수는 `sys.argv[1:]`로 전달됩니다. |
| **셸 명령 실행** | Cove를 열지 않고 Cove 폴더에서 Cove의 Linux 명령을 실행합니다. 입력은 표준 입력으로 전달됩니다. Node(`node Scripts/tool.mjs`), Bash 등에서 사용할 수 있습니다. |
| **Cove에서 명령 실행** | Cove를 열고 새 터미널에서 명령을 실행합니다. 터미널에서 출력을 볼 수 있습니다. |

모든 동작은 개인용 자동화와 Siri에서 사용할 수 있습니다. 처음 세 동작은 실패 시 중단을 켜서 스크립트가 오류로 종료되면 단축어도 멈추게 할 수 있습니다.

## 입력과 출력

`shortcuts.getInput()`은 단축어가 이번 실행에 넘긴 텍스트, 즉 **셸 명령 실행** 동작의 입력을 반환합니다. 단축어에서 시작한 실행이 아니면 `None`(Node에서는 `null`)을 반환합니다. Python 동작에서는 텍스트를 인수로 전달한 뒤 `sys.argv`에서 읽으세요.

`shortcuts.setOutput`으로 동작의 반환값을 지정하면 스크립트가 출력한 전체 내용 대신 지정한 값이 반환됩니다. 텍스트는 그대로, 목록과 객체는 JSON 문자열로 반환됩니다. 단축어에서 시작한 실행이 아니면 false를 반환합니다.

**셸 명령 실행**의 명령을 `python3 Scripts/words.py`로 설정하고 입력에 텍스트를 넣어 다음 Python 스크립트를 실행해 보세요.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

단축어는 `{"words": 12, "characters": 64}`를 받습니다. 입력에서 사전 가져오기 동작으로 값을 읽으세요.

Node에서도 `node Scripts/words.mjs` 명령으로 같은 작업을 할 수 있습니다.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bash에서는 다음 터미널 명령을 사용하세요.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## 창 없이 사용할 수 있는 기능

앞에서 소개한 백그라운드 동작, 위젯 버튼, x-callback-url 링크는 Cove를 열지 않고 스크립트를 실행합니다. 이때는 다음 사항이 적용됩니다.

- 화면 표시가 필요 없는 메서드는 작동합니다. 알림, 캘린더, 미리 알림, 연락처, 파일, 키체인, iCloud, `web.evaluate`, 온디바이스 모델, 위젯을 사용할 수 있습니다.
- 화면에 무언가를 표시하거나 Cove가 화면에 열려 있어야 하는 메서드는 `needs-foreground` 오류를 반환합니다. `ui.*`, 선택 창, 카메라, 공유 시트, 클립보드 읽기, 현재 위치, 햅틱, `shortcuts.run`이 해당합니다.
- 권한 요청은 Cove가 열려 있을 때만 표시됩니다. 자동화하기 전에 Cove에서 스크립트를 한 번 실행하고 권한 요청에 응답하세요.
- 백그라운드 앱에는 메모리가 적게 할당됩니다. 큰 NumPy 배열이나 Pandas 테이블을 다루는 스크립트는 시스템에서 종료될 수 있으므로 **Cove에서 명령 실행**을 사용하세요.

실행 전에 확인할 수 있습니다. 창이 없으면 `cove.app.capabilities.get()["methods"]["ui.alert"]`는 `{"available": false, "reason": "needs-foreground"}`를 반환합니다.

## 스크립트에서 단축어 실행하기

`shortcuts.run`은 단축어 앱을 열고 이름이 정확히 일치하는 단축어를 실행한 뒤 Cove로 돌아와 결과를 텍스트로 반환합니다. Cove가 화면에 열려 있어야 합니다.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

단축어에서 결과를 반환하지 않았거나 실행을 중단했다면 `None`(`null`)을 반환합니다. 단축어에서 돌아오지 않으면 `timeout`에 지정한 시간(기본 300초)이 지난 뒤 `timeout` 오류가 발생합니다. `shortcuts.open(name="Log Water")`는 단축어를 화면에 표시하기만 합니다.

## 링크로 스크립트 시작하기

앱, 웹 페이지, 단축어의 URL 열기 동작에서 다음 링크로 Cove 폴더의 스크립트를 시작할 수 있습니다.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script`에는 Cove 폴더 기준의 상대 경로나 절대 경로를 지정합니다. Python, Node(`.js`, `.mjs`, `.ts`), PHP, Ruby, 셸 스크립트를 지원합니다.
- 각 `arg`는 인수 하나로 전달됩니다(`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=`으로 전달한 텍스트는 스크립트의 `cove.context["input"]`에서 읽을 수 있습니다.
- Cove가 열리고 새 터미널에서 스크립트가 실행됩니다. 처음에는 실행, 항상 허용, 취소 중 하나를 선택하라는 메시지가 표시됩니다. 모든 웹 페이지에서 이런 링크를 열 수 있으므로 신뢰하는 스크립트만 이 방식으로 실행하도록 허용하세요.

터미널을 열지 않고 스크립트를 실행해 출력을 받으려면 x-callback-url 형식을 사용하세요.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

스크립트가 종료 상태 0으로 끝나면 Cove가 `result=<what it printed>`를 담아 `x-success`를 엽니다. 그 외에는 `errorMessage`와 `errorCode`를 담아 `x-error`를 엽니다.

## 스크립트가 시작된 경로 확인하기

`cove.context`(Python)와 `context`(Node)는 스크립트가 어떻게 시작됐는지 알려 줍니다. 직접 실행했거나 단축어 동작에서 실행한 경우에는 `{}`를 반환합니다. 단축어에서 받은 입력은 `shortcuts.getInput()`으로 읽으세요.

| `source` | 실행 계기 | 함께 제공되는 컨텍스트 |
| --- | --- | --- |
| `link` | `cove://run` 링크 | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run` 링크 | `url`, `input` |
| `notification` | `run`으로 보낸 알림을 탭함 | `notification`의 `{id, action}`에 `open` 또는 버튼 ID가 들어감 |
| `widget` | 위젯 버튼 또는 새로 고침 스크립트 | `widget`(위젯 ID), `action`(`button` 또는 `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

컨텍스트는 환경 변수 `COVE_CONTEXT`에 JSON으로 저장되므로 셸 스크립트나 다른 언어에서도 읽을 수 있습니다.

## 문제 해결

- 동작이 아무 값도 반환하지 않으면 스크립트에 출력이 없고 `setOutput`도 호출하지 않은 경우입니다. Cove의 최근 실행에서 무슨 일이 있었는지 확인하세요. 최근 실행은 위젯으로도 볼 수 있습니다.
- `needs-foreground`: 스크립트가 Cove를 화면에 열어야 하는 메서드를 사용했습니다. 위 목록을 확인하세요.
- `permission-denied`: 권한 요청이 거부되었습니다. 설정 › 앱 › Cove에서 허용하세요.
- 링크를 열어도 아무 일도 일어나지 않으면 Cove 폴더에 `script`가 가리키는 경로가 없거나 실행 요청에서 취소를 탭한 경우입니다.

## 다음 단계

- Cove 예제의 `cove-sdk` 폴더에서 `shortcuts_io.sh`와 `run_from_link.py`를 바로 실행할 수 있습니다. 첫 번째는 셸 명령 실행의 입출력을 보여 주고, 두 번째는 스크립트를 시작하는 `cove://run` 링크와 Spotlight 항목, 그리고 `cove.context` 값을 보여 줍니다.
- [아침 알림 하나로 오늘 일정 확인하기](morning-agenda.md)는 자동화로 매일 아침 실행됩니다.
- [웹 페이지를 Markdown으로 저장하기](save-web-page.md)는 Safari 공유 메뉴에서 단축어로 실행할 수 있습니다.
- 권한, 백그라운드 실행, 오류에 관한 자세한 내용은 [기본 개념](../concepts.md)을 참고하세요.
