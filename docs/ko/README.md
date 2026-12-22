# Cove SDK

단 몇 줄의 코드로 iPhone이나 iPad가 여러 일을 하게 만드세요. 매일 아침 알림을 보내거나, 버튼이 있는 위젯을 만들거나, 사진 속 텍스트를 읽어올 수 있습니다. Cove SDK는 Cove에 기본으로 내장되어 있어 따로 설치할 필요가 없으며, 오프라인에서도 작동하고 Python, Node, 터미널에서 모두 동일하게 사용할 수 있습니다.

## 만들 수 있는 것들

아래는 바로 복사해서 쓸 수 있는 전체 스크립트가 포함된 짧은 레시피입니다.

- **[버튼이 있는 위젯](guides/water-widget.md)**: Cove를 열지 않고도 홈 화면에서 마신 물 잔 수를 세어보세요.
- **[하루 일정을 하나의 알림으로](guides/morning-agenda.md)**: 매일 아침 캘린더에서 오늘의 일정을 가져옵니다.
- **[사진에서 텍스트 추출](guides/photo-ocr.md)**: 사진을 선택해 그 안의 텍스트를 복사합니다.
- **[복사한 내용 요약하기](guides/summarize-clipboard.md)**: 무료이면서 개인정보가 보호되는 Apple의 온디바이스 AI를 활용합니다.
- **[웹 페이지 저장하기](guides/save-web-page.md)**: 어떤 글이든 깔끔한 Markdown으로 보관하세요.
- **[Safari와 공유 시트](guides/safari-and-share.md)**: Safari에서 사용자 스크립트를 실행하고 페이지, 텍스트 또는 사진을 Cove로 보냅니다.
- **[단축어 또는 Siri로 실행하기](guides/shortcuts.md)**: 입력을 전달하고 결과를 돌려받습니다.
- **[현재 위치와 날씨 확인](guides/location-weather.md)**: 현재 주소, 일기예보, 근처 카페 정보를 확인합니다.
- **[바로 쓸 수 있는 예제](examples.md)**: 기기에 이미 들어 있습니다. 하나를 열어 실행을 눌러보세요.

## 첫 번째 스크립트

1분도 걸리지 않습니다. Cove를 열고 `hello.py`(Node의 경우 `hello.mjs`)라는 새 파일을 만든 뒤 아래 코드를 붙여넣으세요:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
```

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
```

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
```

편집기 오른쪽 상단의 ▶(실행)을 누르세요. 처음 실행하면 iOS에서 Cove가 알림을 보내도 되는지 묻습니다. 허용을 탭하세요. 알림이 나타나고 기기가 인사를 건넵니다.

SDK 호출은 이게 전부입니다. `notify` 같은 이름과 제목 같은 몇 가지 값만 넘기면 됩니다. [시작하기](getting-started.md)에서는 질문을 던지고 답을 받는 한 단계 더 나아간 예제를 다룹니다.

## 할 수 있는 일

- 알림, 홈 화면 위젯, 실시간 현황, Spotlight 검색.
- 캘린더, 미리 알림, 연락처, 위치, 지도, 알람 및 타이머, 날씨, 건강 데이터.
- 사진과 카메라, 텍스트 및 QR 코드 인식, 말하기와 듣기, 소리 재생 및 녹음.
- 클립보드, 암호와 키를 저장하는 키체인, 파일 선택기, iCloud Drive.
- 화면에 표시하는 경고창, 목록, 날짜 선택기, 파일 미리보기, 웹 페이지.
- 단축어와 Siri, 스크립트를 실행하는 링크, Apple의 온디바이스 AI 및 번역.

모든 작업은 기기에서 실행됩니다. Cove는 중간에 서버를 두지 않으므로, 사용자의 스크립트가 직접 전송하지 않는 한 캘린더, 사진, 위치 정보는 절대 iPhone이나 iPad 밖으로 나가지 않습니다.

## 자주 보게 될 용어

- **Method(메서드)**: `pim.calendar.getEvents`(캘린더 일정 읽기)처럼 SDK가 수행할 수 있는 하나의 기능입니다. 마지막 점 앞부분은 그룹을 뜻합니다. 예를 들어 `pim`은 개인 데이터, `media`는 사진과 소리를 의미합니다.
- **Parameter(매개변수)**: 알림의 `title`처럼 메서드에 전달하는 값입니다.
- **Permission(권한)**: Cove가 캘린더, 사진, 위치 등 개인정보에 접근하기 전에 iOS가 한 번 사용자에게 허락을 구합니다. 나중에 설정 › 앱 › Cove에서 언제든 변경할 수 있습니다.
- **JSON**: `{"title": "Hi"}`처럼 데이터를 텍스트로 간단히 표현하는 방식입니다. 터미널에서는 매개변수와 결과에 JSON을 사용합니다.
- **Promise와 await**: Node에서는 호출 시 "답이 조금 뒤에 온다"는 뜻의 Promise를 돌려줍니다. 결과를 기다리려면 호출 앞에 `await`를 붙이세요.

## 다음 단계

- [시작하기](getting-started.md): Python, Node, 터미널에서 첫 스크립트를 단계별로 작성해 봅니다.
- [예제](examples.md): 기본 제공 스크립트 목록과 각 기능, 여는 방법을 안내합니다.
- [문제가 생겼을 때](troubleshooting.md): 모든 오류를 알기 쉽게 설명하고 해결 방법을 알려줍니다.
- [AI 어시스턴트와 함께 사용하기](ai-assistants.md): ChatGPT, Claude, Codex, Cursor가 Cove 스크립트를 작성하도록 합니다.
- [핵심 개념](concepts.md): 호출, 권한, 백그라운드 실행, 파일이 작동하는 방식을 설명합니다.
- [Scriptable에서 넘어오기](from-scriptable.md): Scriptable의 모든 API와 Cove에서 대신 사용할 수 있는 기능을 비교합니다.
- [Pythonista에서 넘어오기](from-pythonista.md): Cove에서 Pythonista 모듈이 어떻게 작동하고 무엇이 지원되지 않는지 안내합니다.
- [Apple의 Python 패키지 (apple_fm_sdk)](apple-foundation-models.md): Cove에 내장된 Apple 공식 온디바이스 모델 패키지로, Mac과 동일한 코드로 대화, 스트리밍, 도구를 사용할 수 있습니다.
- [레퍼런스](reference/index.md): 모든 메서드의 Python, Node, 터미널 사용법과 예제를 제공합니다.

Cove에서 이 문서를 열려면 도움말 메뉴에서 **Cove SDK: Open Documentation**을 실행하거나 명령 팔레트(Cove의 모든 명령을 검색할 수 있는 목록, 키보드에서 ⇧⌘P)에서 실행하세요. 이 웹사이트가 사용자의 언어로 열립니다. 오프라인 상태일 때를 대비해 영문 사본도 Cove에 내장되어 있습니다.
