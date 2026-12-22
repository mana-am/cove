# 시작하기

첫 번째 Cove SDK 스크립트는 몇 분이면 만들 수 있습니다. 알림을 보내고 큰 소리로 인사말을 읽어 줍니다. Cove만 있으면 되며 다른 것은 필요하지 않습니다. 스크립트가 통신하는 Cove의 구성 요소인 `cove` 모듈이 내장되어 있으므로 따로 설치할 것이 없습니다.

## Python

Cove에서 열어 둔 아무 폴더에나 `hello.py`라는 파일을 만드세요:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

편집기 오른쪽 상단의 ▶ (실행)을 누르거나 Cove 터미널에 `python3 hello.py`를 입력하세요. 처음 실행할 때는 iOS에서 Cove가 알림을 보내도 되는지 묻습니다. '허용'을 탭하세요. 그러면 알림이 표시되고 기기가 "Hello from Cove"라고 말합니다.

Python에서는 모든 호출이 완료될 때까지 기다린 후 결과를 돌려줍니다. 이름에는 밑줄을 사용하며, 호출에 전달하는 값인 모든 매개변수에는 `title="..."`처럼 이름을 붙입니다.

### Cove Python과 Linux Python

Cove에는 두 가지 Python 환경이 포함되어 있으며, `cove` 모듈은 두 환경 모두에서 작동합니다:

- **Cove Python (`python3`, `pip`, ▶ 실행 버튼, 노트북 및 단축어)**: 앱 내부에서 기본으로 실행되는 Python 3.14입니다. 몇 밀리초 만에 시작되며 NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame`, `apple_fm_sdk`가 이미 내장되어 있어 오프라인에서도 작동하고, `pip install`로 순수 Python 패키지를 설치할 수 있습니다.
- **Linux Python (`python3-linux`, `pip-linux` 또는 `COVE_PYTHON_DISABLE=1`)**: Cove의 터미널 환경 내부에 있는 완전한 Linux Python입니다. 패키지에 네이티브 C/Rust 컴파일이나 Linux 시스템 라이브러리가 필요할 때, 또는 Cove 폴더 외부의 파일을 다룰 때 사용하세요.

## JavaScript와 TypeScript

`hello.mjs`라는 파일을 만드세요:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (실행)을 누르거나 터미널에 `node hello.mjs`를 입력하세요. Node에서는 모든 호출이 Promise를 반환합니다. 이는 "답변이 잠시 뒤에 온다"는 JavaScript식 표현입니다. 호출 앞에 `await`를 붙여서 결과를 기다리세요. 매개변수는 `{ title: '...' }`처럼 하나의 객체로 전달합니다. `.mjs` 확장자를 사용하면 파일 최상단에서 `await`를 쓸 수 있습니다. `.js` 파일에서는 `async` 함수 안에서 `const { notify } = require('cove')`를 사용하세요. TypeScript를 선호하시나요? 파일 이름을 `hello.ts`로 지으면 Cove가 그대로 실행하며, 편집기가 모든 메서드의 타입을 인식합니다.

## 터미널

Cove 터미널의 모든 프로그램은 `cove call`을 통해 SDK를 사용할 수 있으므로 Bash, PHP, Ruby 및 Linux 프로그램에서도 작동합니다:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call`은 메서드의 전체 이름과 매개변수를 JSON(`{"text":"Hi"}`처럼 텍스트로 작성된 데이터)으로 받아 결과를 JSON으로 출력합니다. 취소를 누른 경우처럼 결과가 없으면(`null`) 아무것도 출력하지 않습니다. `cove methods`는 모든 메서드와 현재 사용 가능 여부를 나열합니다.

## 질문하기

대화 상자도 같은 방식으로 작동합니다. 이 스크립트는 이름을 묻고 인사를 건넵니다:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

취소를 탭하면 호출은 Python에서 `None`을, Node에서 `null`을 반환합니다. 이는 오류가 아닙니다.

## 문제가 발생했을 때

호출이 작동하지 않으면 원인을 알려주는 코드와 함께 오류가 발생합니다:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

가장 흔한 코드는 `permission-denied`(권한을 거부한 경우로, 설정 › 앱 › Cove에서 변경할 수 있습니다)와 `needs-foreground`(메서드가 화면에 무언가를 표시하므로 Cove가 열려 있어야 합니다)입니다. 모든 코드에 대한 쉬운 설명과 대처 방법은 [문제가 발생했을 때](troubleshooting.md)에서 확인하세요.

## 바로 실행할 수 있는 예제

Cove에는 SDK의 모든 영역을 다루는 짧은 예제 스크립트가 포함되어 있습니다. Cove에서 **File › Open Examples**를 선택하거나(또는 Cove 아이콘을 길게 눌러 **Examples & Courses** 선택) `cove-sdk` 폴더를 열고 파일을 연 다음 ▶를 누르세요. [예제](examples.md)에 모든 예제와 각각의 기능, 요청할 수 있는 권한이 정리되어 있습니다.

- `hello_device.py`: 위 스크립트들을 한 파일에 모은 예제로, 기기 정보, 촉각 피드백 탭, 음성 출력을 다룹니다.
- `dialogs.py`: 텍스트 필드, 목록, 날짜, 알림 및 배너.
- `notifications.py`: 탭하면 스크립트를 다시 실행하는 버튼이 포함된 알림.
- `device_status.sh`: `cove call`과 `jq`를 사용해 bash에서 동일하게 구현한 예제.

각 예제는 기기에 없는 기능(예: 시뮬레이터에는 카메라가 없음)을 짧은 메시지로 처리하므로 모두 실행해 볼 수 있습니다.

## 다음 단계

- 홈 화면 위젯 만들기: [물 위젯](guides/water-widget.md).
- 매일 아침 오늘의 일정 받아보기: [아침 일정](guides/morning-agenda.md).
- 단축어 또는 Siri에서 스크립트 실행하기: [단축어](guides/shortcuts.md).
- Mac에서와 동일한 코드로 Apple의 자체 Python 패키지를 사용해 Apple의 온디바이스 모델과 대화하기: [Apple의 Python 패키지 (apple_fm_sdk)](apple-foundation-models.md).
- AI 어시스턴트가 대신 스크립트를 작성하도록 하기: 명령 팔레트에서 **Cove SDK: Add Instructions for AI to This Project**를 실행하거나 [AI 어시스턴트와 함께 사용하기](ai-assistants.md)를 참고하세요.
- Cove에서 이 문서 열기: 명령 팔레트 또는 도움말 메뉴에서 **Cove SDK: Open Documentation**을 실행하세요. 온라인일 때는 웹사이트에서 내 언어로 열리며, 오프라인일 때는 Cove에 내장된 영문 사본이 열립니다.
- 모든 메서드 보기: [레퍼런스](reference/index.md).
