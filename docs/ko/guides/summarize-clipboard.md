# 온디바이스 모델로 클립보드 내용 요약하기

`ai.local.generate`는 Apple의 온디바이스 모델로 프롬프트에 답합니다. 스크립트로 복사한 내용을 읽고 요약해 클립보드에 다시 넣는 모든 과정을 기기에서 오프라인으로 처리할 수 있습니다.

## 만들 결과

기사나 긴 메시지를 복사한 뒤 스크립트를 실행하면 알림창에 세 문장으로 요약한 내용이 표시됩니다. 복사를 탭하면 클립보드 내용이 요약으로 바뀝니다.

## 준비물

- iOS 또는 iPadOS 26 이상이 설치된 Apple Intelligence 지원 기기. 설정에서 Apple Intelligence를 켜세요.
- 화면에 열려 있는 Cove. 클립보드를 읽거나 알림창을 표시하려면 Cove가 열려 있어야 합니다.
- 인터넷 연결과 API 키 없이 사용할 수 있습니다. 데이터는 기기 밖으로 나가지 않습니다.

크기가 작은 모델이므로 주어진 텍스트를 요약하거나 다듬고 세부 정보를 뽑는 데 적합합니다. 별도의 배경지식이 필요한 사실 질문에는 한계가 있습니다.

## 모델을 사용할 수 있는지 확인하기

```python
import cove

print(cove.ai.local.get_status())
```

모델을 사용할 수 있으면 `available`이 true입니다. 사용할 수 없으면 `reason`에 `os`(시스템 버전이 26 미만) 또는 `device`가 표시됩니다. `detail`은 `appleIntelligenceNotEnabled` 또는 `modelNotReady`(아직 다운로드 중)처럼 더 자세한 이유를 알려 줍니다. `message`는 화면에 표시할 수 있는 안내 문구입니다.

<a id="in-python"></a>

## Python 스크립트

`Scripts/summarize.py`로 저장하세요.

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()`와 `cove.copy()`는 각각 `cove.data.clipboard.read()`와 `cove.data.clipboard.write()`를 짧게 호출하는 방법입니다.
- `ui.alert`는 탭한 버튼의 인덱스를 반환합니다. 0은 복사 버튼입니다. 버튼을 고르지 않고 창을 닫으면 `None`을 반환합니다.
- 모델은 한 번에 읽을 수 있는 분량이 제한되어 있어 너무 긴 텍스트는 처리하지 못합니다. 이 스크립트는 처음 12,000자만 전달합니다.

<a id="in-node"></a>

## Node 스크립트

`Scripts/summarize.mjs`로 저장하세요.

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## 실행하기

텍스트를 복사하고 Cove로 전환한 뒤 실행을 탭하거나 터미널에서 다음 명령을 입력하세요.

```sh
python3 Scripts/summarize.py
```

다른 앱에서 복사한 내용을 Cove에 붙여넣어도 되는지 시스템이 물으면 붙여넣기 허용을 탭하세요.

## 구조화된 응답 받기

`ai.local.generate_object`(Node에서는 `ai.local.generateObject`)는 JSON Schema에 맞는 구조화된 데이터를 반환합니다. 예를 들어 메시지에서 해야 할 일을 다음처럼 뽑을 수 있습니다.

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

응답은 항상 지정한 구조를 따릅니다. 각 속성의 `description`으로 모델에 어떤 값을 채울지 알려 주세요.

## 문제 해결

- `capability-unavailable`: 이 환경에서 모델을 사용할 수 없습니다. `ai.local.getStatus()`로 이유를 확인하세요.
- `needs-foreground`: 클립보드를 읽거나 알림창을 띄우려면 Cove가 화면에 열려 있어야 하므로 위젯 버튼이나 백그라운드 단축어에서 이 스크립트를 실행할 수 없습니다. 단축어 입력으로 텍스트를 전달하고 요약은 알림으로 보내세요.
- `invalid-input`: 프롬프트와 응답이 모델의 길이 제한을 넘었거나 텍스트가 지원되지 않는 언어로 작성됐습니다. `status["languages"]`에서 지원 언어를 확인하세요.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## 다음 단계

- Cove 예제의 `cove-sdk` 폴더에 바로 실행할 수 있는 예제가 있습니다. `web_summary.mjs`는 웹 페이지를 요약하거나 모델을 사용할 수 없는 이유를 알려 주고, `clipboard.mjs`는 복사한 텍스트를 정리합니다.
- [ai.translate.translate](../reference/ai.md#ai.translate.translate)로 요약을 오프라인에서 번역할 수 있습니다.
- `cove.speak(text=summary)`로 요약을 소리 내어 읽을 수 있습니다.
- 웹 페이지를 요약하려면 [웹 페이지를 Markdown으로 저장하기](save-web-page.md)를 참고하세요.
