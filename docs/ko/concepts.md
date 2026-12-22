# 개념

이 페이지에서는 Cove SDK의 작동 방식을 설명합니다. 호출이 어떻게 전달되는지, 어떤 문제가 발생할 수 있는지, 어떤 권한이 필요한지, 백그라운드에서 무엇이 작동하는지, 파일이 어디에 저장되는지 알아봅니다. 한 번 읽어 두시면 가이드와 레퍼런스를 이해하는 데 도움이 됩니다.

## 호출 작동 방식

모든 메서드에는 `pim.calendar.getEvents`와 같은 하나의 전체 이름이 있습니다. Cove는 이러한 메서드의 테이블을 하나만 유지합니다. Python, Node, 터미널 모두 같은 테이블을 참조하므로, 동일한 메서드는 어디서나 똑같이 동작합니다.

- **Python** (Cove Python: Cove 터미널의 `python3`, 실행 버튼, 노트북, 단축어 동작): `import cove`. 호출은 완료될 때까지 기다린 후 결과를 반환합니다. 이름에는 밑줄을 사용하며(`cove.pim.calendar.get_events`), 모든 매개변수는 이름으로 전달합니다(`start_date="2026-12-15"`). 호출이 대기하는 동안 다른 Python 스레드는 계속 실행됩니다.
- **Node** (Cove Node: Cove 터미널 및 실행 버튼의 `node`): `import { pim } from 'cove'` 또는 `const { pim } = require('cove')`. 호출은 Promise를 반환합니다. 이름에는 camelCase를 사용하며 매개변수는 하나의 객체로 전달합니다(`{ startDate: '2026-12-15' }`).
- **터미널**: `cove call <method> '<json>'`은 결과를 `jq`에서 바로 쓸 수 있는 JSON으로 출력합니다. 결과가 null(취소, 검색 결과 없음)인 경우에는 아무것도 출력하지 않으므로 `[ -z "$answer" ]`로 확인할 수 있습니다. 모든 언어와 모든 Linux 프로그램에서 사용할 수 있습니다. 호출이 성공하면 0, 실패하면 1, 메서드 이름이나 매개변수가 잘못되었으면 2, Ctrl+C 후에는 130으로 종료됩니다. 두 가지 짧은 명령어도 있습니다: `cove notify "Title" "Text"` 및 `cove methods`.

매개변수와 결과는 데이터를 텍스트로 간단히 표현하는 JSON 형식(텍스트, 숫자, true/false, 목록, 객체)을 사용합니다. 날짜는 `2026-12-15` 또는 `2026-12-15T09:30`(시간대 없는 현지 시간)과 같은 ISO 8601 텍스트입니다.

가장 자주 쓰이는 메서드에는 Python과 Node용 짧은 이름이 있습니다: `cove.notify`, `cove.speak`, `cove.copy`, `cove.paste`.

`cove` 모듈은 Cove에 내장되어 있으며 항상 앱 버전과 일치합니다. `cove`라는 패키지를 `pip install` 또는 `npm install`하지 마세요. 어차피 Cove 자체 모듈이 먼저 로드됩니다. 사용 중인 Cove에 필요한 메서드가 모듈보다 최신 버전이라면 이름으로 직접 호출할 수 있습니다. Python에서는 `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})`, Node에서는 `call('pim.calendar.getEvents', { startDate: '2026-12-15' })`를 사용하세요.

이 모듈은 iPhone 및 iPad의 Cove 내부(`python3`, `python3-linux` 및 Cove `node`)에서만 작동합니다. 컴퓨터나 Linux `node-linux`에서는 `needs-app` 오류가 발생합니다. 다른 Linux 프로그램은 `cove call`을 사용할 수 있습니다.

<a id="errors"></a>

## 오류

호출이 실패하면 Python에서는 `cove.CoveError`, Node에서는 `CoveError`가 발생합니다. 터미널에서 `cove call`은 `cove: <code>: <message>`를 출력합니다. 오류에는 `code`, 메시지, 그리고 나중에 다시 시도하면 성공할 수 있는지를 나타내는 `retryable`이 포함됩니다.

| 코드 | 원인 | 재시도 가능 |
| --- | --- | --- |
| `permission-denied` | 사용자가 허용하지 않았습니다(시스템 권한 또는 터미널 접근 권한). | 아니요 |
| `needs-foreground` | 화면에 Cove가 열려 있어야 하는데 열려 있지 않습니다(위젯 버튼, 백그라운드 단축어 실행 등). | 예 |
| `capability-unavailable` | 이 기기나 시스템에서 지원하지 않습니다(카메라 없음, 구형 iOS, Apple Intelligence 꺼짐, 네트워크 없음 등). | 아니요 |
| `invalid-input` | 매개변수가 누락되었거나, 타입이 잘못되었거나, 허용되지 않는 값입니다. | 아니요 |
| `busy` | 다른 작업이 현재 사용 중입니다. | 예 |
| `timeout` | 메서드에 허용된 시간을 초과하여 Cove가 중단했습니다. | 예 |
| `cancelled` | 프로그램이 중단했습니다(Ctrl+C 또는 프로그램이 먼저 종료됨). | 아니요 |
| `unknown-method` | 이 버전의 Cove에 해당 메서드가 없습니다. Cove를 업데이트하거나 이름을 확인하세요. | 아니요 |
| `native-error` | iOS가 오류를 보고했습니다. 메시지에 원인이 표시됩니다. | 아니요 |
| `needs-app` | 모듈이 Cove 외부에서 실행되었습니다. | 아니요 |

각 오류에 대한 쉬운 대처 방법은 [문제가 발생했을 때](troubleshooting.md)를 참고하세요.

사용자가 취소한 것은 오류가 아닙니다. 대화상자에서 취소를 누르거나, 선택기 또는 공유 시트를 닫으면 Python에서는 `None`, Node에서는 `null`을 반환합니다. 항상 이를 확인하세요.

```python
import cove

try:
    photo = cove.media.photo_picker.pick_single()
    if photo is None:
        print("No photo chosen.")
except cove.CoveError as error:
    if error.code == "needs-foreground":
        print("Open Cove and run this again.")
    else:
        raise
```

## Ctrl+C로 취소하기

호출이 대기하는 동안 터미널에서 Ctrl+C를 누르면 호출도 함께 취소됩니다. 열려 있던 대화상자가 닫히고, 말하기가 멈추며, 웹 페이지 로딩이 중단됩니다. Python에서는 일반적인 `KeyboardInterrupt`가 발생합니다. `cove call`은 130으로 종료됩니다. Node 프로그램이 종료되면 완료되지 않은 호출은 취소됩니다.

모든 메서드에는 제한 시간도 있습니다. 시간이 초과되면 Cove가 호출을 취소하고 `timeout` 오류로 실패합니다. 대화상자와 선택기는 최대 10분까지 대기하며, 대부분의 다른 호출은 30초입니다. 각 메서드의 제한 시간은 레퍼런스에 나와 있습니다.

## 권한

개인 데이터를 읽거나 하드웨어를 사용하는 메서드는 처음 실행할 때 시스템 권한이 필요합니다: 캘린더, 미리 알림, 연락처, 위치, 사진, 카메라, 마이크, 음성 인식, 알림, 동작 및 피트니스, 블루투스, 건강, 알람. 각 메서드에 필요한 권한은 레퍼런스에 나와 있습니다.

- 첫 번째 호출 시 시스템 프롬프트가 표시됩니다. 에디터에서 스크립트를 한 번 실행하는 등 화면에 Cove가 열린 상태에서 첫 호출을 진행하세요.
- 사용자가 거부하면 호출은 `permission-denied`로 실패합니다. 사용자는 설정 › 앱 › Cove에서 권한을 변경할 수 있습니다.
- 일부 영역에는 `pim.calendar.requestAccess`처럼 권한만 요청하는 메서드가 있습니다. 하지만 별도로 호출할 필요 없이, 필요한 메서드를 호출하면 자동으로 권한을 요청합니다.

Cove의 스크립트는 사용자 본인의 것이므로 스크립트마다 매번 다시 묻지 않습니다. iOS가 Cove 전체에 대해 한 번만 결정합니다.

### 터미널의 일회성 승인

Cove 터미널에서는 사용자가 설치한 패키지를 포함해 어떤 Linux 프로그램이든 실행할 수 있습니다. 따라서 터미널 프로그램(`cove call` 또는 이를 실행하는 프로그램)이 캘린더나 위치 같은 개인 데이터를 처음 읽을 때, Cove는 "터미널 프로그램이 캘린더를 사용하도록 허용할까요?"라고 묻습니다. 응답은 해당 데이터 유형에 대해 저장됩니다.

- Cove Python 및 Cove Node의 프로그램(`python3`, `node`, 실행 버튼)은 이 승인이 필요하지 않으며, 다른 터미널 프로그램에만 적용됩니다.
- `cove call app.terminalAccess.list`로 승인 내역을 확인할 수 있습니다. `cove call app.terminalAccess.reset`으로 초기화하면 다시 묻습니다.
- 거부한 경우 호출은 `permission-denied`로 실패합니다. 이 질문은 화면에 Cove가 열려 있어야 표시되므로, 그렇지 않으면 `needs-foreground`로 실패합니다.

<a id="foreground-and-background"></a>

## 포그라운드와 백그라운드

일부 메서드는 화면에 대화상자, 목록, 선택기, 공유 시트, 카메라, 파일 미리보기 등을 표시합니다. 현재 위치처럼 다른 이유로 Cove가 화면에 있어야 하는 메서드도 있습니다. 이러한 메서드는 Cove가 화면에 열려 있을 때만 작동합니다.

스크립트는 창 없이도 실행될 수 있습니다. Cove를 열지 않는 단축어 동작, 홈 화면 위젯의 버튼, 위젯의 새로고침 스크립트 등이 이에 해당합니다. 이때 위 메서드들은 `needs-foreground` 오류로 실패합니다. 그 외의 모든 기능(알림, 이미 허용된 캘린더, 클립보드 쓰기, 키체인, 파일, 보이지 않는 웹 페이지, 위젯)은 정상 작동합니다.

호출하기 전에 확인하세요. `app.capabilities.get`은 모든 메서드에 대해 지금 이 환경에서 사용할 수 있는지 여부와 불가능한 이유를 반환합니다:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

이유는 `device`(이 기기에 해당 기능 없음), `os`(더 최신 iOS 필요), `needs-foreground`(Cove가 화면에 없음), `entry`(현재 실행 방식에서는 사용 불가) 중 하나입니다. 터미널에서는 `cove methods`가 동일한 목록을 보여줍니다.

<a id="files-and-paths"></a>

## 파일 및 경로

SDK가 생성하는 파일은 에디터에서 어떤 폴더를 열어 두었든 상관없이, Linux가 항상 접근할 수 있는 터미널 홈 폴더(`~`) 내의 `~/Cove SDK/<kind>`에 저장됩니다. 앱 내부에 있으므로 파일 앱에는 표시되지 않습니다. 파일을 보관하려면 Cove의 폴더나 프로젝트로 옮기거나, `data.fileExport.save`를 사용해 사용자가 직접 저장하도록 하세요. 예시는 다음과 같습니다:

- `Photos`: 선택한 사진 또는 보관함의 최신 사진.
- `Camera`: 촬영한 사진 및 동영상.
- `Scans`: 스캔한 문서 페이지.
- `Imports`: 시스템 파일 선택기로 선택한 파일.
- `Clipboard`: 클립보드에서 가져온 이미지.
- `Recordings`: 녹음한 소리.

웹 페이지 스크린샷(`web.screenshot`)도 이곳에 폴더가 생성됩니다. 메서드는 각 파일의 전체 경로를 반환합니다. 어떤 폴더를 열어 두었든 Cove Python, Cove Node, 터미널에서 모두 같은 경로를 사용할 수 있습니다. 더 이상 필요하지 않은 파일은 옮기거나 삭제하세요.

메서드에 파일 경로를 전달할 때는 다음을 참고하세요:

- 전체 경로를 사용하는 것이 가장 안전합니다. Python에서는 `os.path.abspath("notes.txt")`, Node에서는 `path.resolve('notes.txt')`를 사용하세요.
- 레퍼런스에서 타입이 `path`인 매개변수는 상대 경로를 프로그램의 현재 폴더(`cove call`의 경우 터미널의 현재 폴더) 기준으로 해석합니다.
- 그 외의 파일 매개변수는 상대 경로를 `Scripts/water.py`처럼 Cove의 폴더(Documents) 기준으로 해석합니다. 위젯 버튼, 알림 또는 `cove://run` 링크로 지정된 스크립트도 같은 방식으로 작동합니다.
- 터미널에서는 파일이 `/tmp`처럼 Linux 내부에만 있는 것이 아니라 Cove가 연 폴더(Cove 자체 폴더 또는 사용자가 연 프로젝트) 안에 있어야 합니다. 위에서 설명한 파일들이 저장되는 홈 폴더 `~`도 사용할 수 있습니다.

## 실행 출처 확인하기

스크립트는 에디터 외부에서도 시작될 수 있습니다: 링크, 홈 화면 위젯의 버튼, 알림 탭, 단축어 등. 스크립트는 Python의 `cove.context` 또는 Node의 `context`에서 어떻게 시작되었는지 확인할 수 있습니다. 이 값은 `COVE_CONTEXT` 환경 변수에서 읽어 오므로 다른 언어의 프로그램에서도 읽을 수 있습니다. 스크립트를 직접 수동으로 실행하면 비어 있습니다.

| `source` | 시작 경로 | 기타 필드 |
| --- | --- | --- |
| `link` | `cove://run?script=...` 링크 | `url`, `input` |
| `x-callback-url` | 다른 앱에서 실행한 `cove://x-callback-url/run?script=...` 링크 | `url`, `input` |
| `notification` | `run`으로 보낸 알림 탭 | `notification`: `{ id, action }` |
| `widget` | 위젯의 버튼 또는 새로고침 스크립트 | `widget`, `action` (`button` 또는 `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

링크:

- `cove://run?script=Scripts/report.py&arg=today`는 출력을 볼 수 있도록 새 터미널에서 스크립트를 실행합니다. 인수를 더 전달하려면 `arg`를 반복해서 붙이세요. 인수는 `sys.argv[1:]` 또는 `process.argv.slice(2)`로 전달됩니다.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...`는 창 없이 스크립트를 실행하고 `result=<output>`과 함께 `x-success`를 엽니다(실패 시 `errorMessage=`와 함께 `x-error` 실행). x-callback-url을 지원하는 앱에서 사용할 수 있습니다.
- 링크가 특정 스크립트를 처음 지정할 때, Cove는 실행 여부를 묻습니다. "항상 허용"을 선택하면 해당 스크립트를 기억합니다.

단축어에서는 Cove의 Run Shell Command, Run Python Code, Run Python Script 동작을 통해 Cove를 열지 않고도 스크립트를 시작할 수 있습니다. 스크립트는 `shortcuts.getInput`으로 단축어 입력을 읽고, `shortcuts.setOutput`으로 동작의 결과를 설정합니다. 자세한 내용은 [단축어 가이드](guides/shortcuts.md)를 참고하세요.

## 작동 여부 확인하기

- 터미널에서 `cove methods`를 실행하면 모든 메서드와 현재 사용 가능 여부를 나열합니다.
- 스크립트에서는 `app.capabilities.get`을 통해 SDK 버전 및 시스템 버전과 함께 동일한 정보를 얻을 수 있습니다.
- 각 메서드의 레퍼런스 항목에는 작동 위치, 필요한 권한, 제한 시간, 해당 메서드가 추가된 Cove 버전이 나와 있습니다.

Cove 자체를 개발하는 분들을 위해: SDK에는 Cove 소스 코드의 `sdk/tests`에 자체 테스트가 포함되어 있습니다. 시뮬레이터의 Python, Node, 터미널에서 실행 가능한 모든 메서드를 테스트하고, 사람이 직접 확인해야 하는 항목 목록을 출력합니다.
