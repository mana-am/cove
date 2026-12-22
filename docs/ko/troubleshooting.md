# 문제가 발생했을 때

아래에서 본 메시지를 찾아보세요. 각 항목에서 오류가 무엇을 뜻하는지 알기 쉽게 설명하고, 어떻게 해결해야 하는지 안내합니다.

## 오류 한눈에 보기

호출이 작동하지 않으면 스크립트가 짧은 코드와 함께 오류를 내며 멈춥니다. Python과 Node에서는 `CoveError`가 표시되고, 터미널에서는 `cove: <code>: <message>`가 출력됩니다.

| 코드 | 의미 | 해결 방법 |
| --- | --- | --- |
| `permission-denied` | 사용자(또는 스크립트를 실행한 사람)가 권한 요청을 거부했습니다. | 설정 › 앱 › Cove에서 권한을 켜세요. [더 알아보기](#permission-denied) |
| `needs-foreground` | 메서드가 화면에 무언가를 표시해야 하는데 Cove가 열려 있지 않습니다. | Cove를 열고 그 안에서 실행하세요. [더 알아보기](#needs-foreground) |
| `capability-unavailable` | 이 기기 또는 iOS 버전에서 지원하지 않는 기능입니다. | `cove methods`로 확인하세요. [더 알아보기](#capability-unavailable) |
| `timeout` | 시간이 너무 오래 걸려 Cove가 중단했습니다. | 다시 시도하거나 제한 시간을 더 길게 설정하세요. [더 알아보기](#timeout) |
| `invalid-input` | 전달한 값이 누락되었거나 오타가 있거나 잘못된 형식입니다. | 레퍼런스의 해당 메서드 페이지와 비교해 보세요. [더 알아보기](#invalid-input) |
| `busy` | 다른 작업이 지금 이 기능을 사용 중입니다. | 잠시 기다렸다가 다시 시도하세요. |
| `cancelled` | 프로그램이 호출을 중단했습니다: Ctrl+C를 눌렀거나 먼저 종료되었습니다. | Node에서는 모든 호출에 `await`를 붙이세요. |
| `unknown-method` | 이 Cove 버전에 해당 메서드가 없습니다. | 철자를 확인하거나 Cove를 업데이트하세요. |
| `native-error` | iOS에서 문제가 발생했다고 보고했습니다. | 오류 메시지를 읽어보세요: iOS가 전달한 내용이 담겨 있습니다. |
| `needs-app` | 스크립트가 Cove 외부에서 실행 중입니다. | Cove 안에서 실행하세요. [더 알아보기](#needs-app) |

대화 상자나 선택 화면에서 취소를 누르는 것은 오류가 아닙니다. 이 경우 호출은 Python에서 `None`, Node에서 `null`을 반환하므로 이를 확인하세요.

<a id="permission-denied"></a>

## `permission-denied`: 권한을 거부했습니다

iOS는 Cove가 캘린더, 미리 알림, 연락처, 사진, 위치, 카메라, 마이크 등 개인 정보에 접근하기 전에 한 번 물어봅니다. '허용 안 함'을 탭하면 이후의 모든 호출은 `permission-denied`로 실패하며, iOS는 다시 묻지 않습니다.

이를 해결하려면 설정 앱을 열고 **앱 › Cove**로 이동해 해당 권한을 켜세요. 그런 다음 스크립트를 다시 실행하면 됩니다.

> 권한 요청은 Cove가 화면에 열려 있을 때만 표시됩니다. 위젯이나 단축어에서 실행하기 전에, 새 스크립트를 Cove에서 한 번 실행해 권한 질문에 먼저 답해 두세요.

<a id="terminal-approval"></a>

## 터미널에서 "터미널 프로그램이 …을(를) 사용하도록 허용하겠습니까?"라고 묻습니다

Cove의 터미널에서는 사용자가 설치한 프로그램을 포함해 어떤 Linux 프로그램이든 실행할 수 있습니다. 따라서 터미널 프로그램이 `cove call`로 캘린더와 같은 특정 종류의 개인 데이터를 처음 읽을 때 Cove가 한 번 물어봅니다. 선택한 응답은 해당 데이터 종류에 대해 저장됩니다.

- Cove 내의 Python 및 Node 스크립트(`python3`, `node`, 실행 버튼)는 묻지 않습니다. 다른 터미널 프로그램만 묻습니다.
- 저장된 응답 확인: `cove call app.terminalAccess.list`
- 선택 변경: `cove call app.terminalAccess.reset`을 실행하면 모든 응답을 잊어버려 다음에 다시 묻습니다. `cove call app.terminalAccess.reset '{"kind":"calendar"}'`처럼 실행하면 해당 항목만 초기화합니다.

거부를 선택했다면 호출은 `permission-denied`로 실패합니다.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove가 화면에 없습니다

일부 메서드는 알림창, 목록, 선택 화면, 카메라, 공유 시트 등 화면에 무언가를 표시합니다. 현재 위치 확인이나 클립보드 읽기처럼 다른 이유로 Cove가 화면에 있어야 하는 메서드도 있습니다. 이러한 메서드는 Cove가 열려 있을 때만 작동합니다.

위젯 버튼, 위젯 새로고침 스크립트 또는 Cove를 열지 않는 단축어 동작에서 시작된 스크립트는 창 없이 실행됩니다. 이 환경에서는 해당 메서드들이 `needs-foreground`로 실패합니다.

- 대신 Cove 안에서 ▶ 버튼이나 터미널로 스크립트를 실행하세요.
- 단축어에서는 **Cove에서 명령 실행**을 사용하세요: Cove를 먼저 열어줍니다.
- 또는 먼저 확인한 뒤 알림처럼 조용한 방식으로 대체할 수도 있습니다. `app.capabilities.get`은 지금 어떤 기능이 작동하는지 알려줍니다. [포그라운드와 백그라운드](concepts.md#foreground-and-background)를 참고하세요.

<a id="capability-unavailable"></a>

## `capability-unavailable`: 이 기기에서는 사용할 수 없습니다

메서드는 존재하지만 이 기기나 현재 iOS 버전에서 실행할 수 없습니다. 주된 이유는 다음과 같습니다.

- 기기에 하드웨어가 없음: iPad에서는 NFC 태그를 읽거나 햅틱 패턴을 재생할 수 없으며, 시뮬레이터에는 카메라가 없습니다.
- iOS 버전이 낮음: 온디바이스 AI(`ai.local`), 번역(`ai.translate`), 알람(`pim.alarm`)은 iOS 26 이상이 필요합니다.
- 설정이 꺼져 있음: 온디바이스 AI를 사용하려면 설정에서 Apple Intelligence가 켜져 있어야 합니다.
- 인터넷 연결 없음: 날씨와 지도 기능은 인터넷이 필요합니다.

터미널에 `cove methods`를 입력하면 모든 메서드와 현재 이 기기에서의 작동 여부를 확인할 수 있습니다. 스크립트에서는 `app.capabilities.get`이 이유와 함께 동일한 목록을 반환합니다. [예제](examples.md)에서는 지원하지 않는 기능을 짧은 메시지와 함께 건너뛰므로, 그 방식을 그대로 참고해 적용할 수 있습니다.

<a id="timeout"></a>

## `timeout`: 시간이 너무 오래 걸렸습니다

스크립트가 무한정 기다리지 않도록 모든 메서드에는 시간 제한이 있습니다. 알림창과 선택 화면은 최대 10분까지 기다리며, 대부분의 다른 호출은 30초입니다. 각 메서드의 제한 시간은 레퍼런스 페이지에 안내되어 있습니다.

- 다시 시도해 보세요: 느린 네트워크나 바쁜 기기 상태가 원인인 경우가 많습니다.
- 웹 페이지(`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run`, iCloud 다운로드는 `timeout` 매개변수를 지원하므로 더 많은 초를 지정해 보세요.

<a id="invalid-input"></a>

## `invalid-input`: 값이 잘못되었습니다

매개변수가 누락되었거나, 오타가 있거나, 잘못된 형식(숫자가 들어가야 할 곳에 텍스트가 들어간 경우 등)입니다. 다음을 먼저 확인하세요.

- 이름 형식: Python은 밑줄(`start_date`)을 사용하고, Node는 하나의 객체 안에서 camelCase(`{ startDate }`)를 사용하며, 터미널은 Node와 같은 이름을 JSON으로 사용합니다.
- 날짜는 `2026-12-15` 또는 `2026-12-15T09:30`과 같은 텍스트 형식입니다.
- 터미널에서는 JSON을 작은따옴표로 감싸세요: `cove call ui.toast '{"text":"Hi"}'`.

오류 메시지에 문제가 된 매개변수 이름이 표시됩니다. 각 메서드의 [레퍼런스](reference/index.md) 페이지에 매개변수 목록이 나와 있습니다.

## 알림이 표시되지 않습니다

- Cove의 알림이 꺼져 있을 수 있습니다. 설정 › 앱 › Cove › 알림을 확인하거나 `cove call extension.notification.getStatus`를 실행해 보세요.
- 방해 금지 모드나 수면 같은 집중 모드가 알림을 가리고 있을 수 있습니다.
- `delay` 또는 `date`가 지정된 알림은 나중에 도착합니다. `extension.notification.getPending`으로 대기 중인 알림 목록을 확인할 수 있습니다.
- 같은 `id`로 다시 보내면 새 알림이 추가되는 대신 이전 알림이 대체됩니다.

<a id="files"></a>

## 내 파일은 어디에 있나요?

선택한 사진, 스캔, 녹음, 웹 페이지 스크린샷 등 SDK가 생성한 파일은 터미널 홈 폴더의 `Cove SDK`라는 폴더(`~/Cove SDK/Photos`, `~/Cove SDK/Scans` 등)에 저장됩니다. 메서드는 각 파일의 전체 경로를 반환하며, 이 경로는 Python, Node, 터미널에서 모두 사용할 수 있습니다.

파일 앱에서는 이 폴더가 보이지 않습니다. 파일을 보관하려면 Cove의 폴더나 프로젝트로 옮기거나, `data.fileExport.save`를 사용해 사용자가 직접 저장하도록 하세요. 더 이상 필요 없는 파일은 삭제하세요.

메서드에 파일 경로를 전달할 때는 전체 경로를 사용하는 것이 가장 안전합니다. 상대 경로에 대해서는 [파일과 경로](concepts.md#files-and-paths)에서 설명합니다.

<a id="needs-app"></a>

## `needs-app`, 또는 "No module named cove"

`cove` 모듈은 iPhone과 iPad의 Cove 앱 안에서만 작동합니다.

- 컴퓨터에서는 작동하지 않습니다: 통신할 기기가 없기 때문입니다. 스크립트는 컴퓨터에서 작성한 뒤 Cove에서 실행하세요.
- `pip install cove`나 `npm install cove`를 실행하지 마세요. 같은 이름을 가진 다른 사람들의 패키지입니다. Cove 자체 모듈은 이미 내장되어 있습니다.
- Cove의 터미널에서 Linux용 `node-linux`에는 이 모듈이 없습니다(`python3-linux`에는 있음). Cove의 `python3` 또는 `node`를 사용하거나, 다른 Linux 프로그램에서는 `cove call`을 사용하세요.

## 여전히 해결되지 않나요?

- `cove methods`와 `cove call app.capabilities.get`을 실행해 해당 메서드에 대해 어떤 메시지가 나오는지 확인해 보세요.
- 해당하는 [예제](examples.md)를 실행해 보세요. 정상 작동한다면 내 스크립트와 비교해 보세요.
- 문의하기: [지원](https://coveide.app/support/).
