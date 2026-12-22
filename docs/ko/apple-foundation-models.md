# Apple의 Python 패키지(apple_fm_sdk)

`apple_fm_sdk`는 Apple Intelligence를 구동하는 Apple 온디바이스 모델의 공식 Python 패키지입니다. Mac에서는 `pip install apple-fm-sdk`로 설치하지만, iPhone과 iPad에서 이 패키지를 실행할 수 있는 곳은 Cove뿐입니다. 기본으로 내장되어 있어 별도로 설치하지 않아도 `import apple_fm_sdk`가 바로 동작하며, Mac에서 작성한 스크립트를 수정 없이 Cove에서 실행할 수 있습니다.

이 패키지는 [`cove.ai.local`](reference/ai.md#ai.local.generate)과 동일한 모델을 사용합니다. 간단한 질문 하나만 처리할 때는 Python, Node 및 터미널에서 모두 동작하는 `cove.ai.local.generate`가 더 간편합니다. 대화, 작성 중인 답변의 실시간 출력, 모델이 호출할 수 있는 도구, 타입이 지정된 답변, Mac과 공유하는 코드에는 `apple_fm_sdk`를 사용하세요.

## 준비 사항

- Apple Intelligence를 지원하는 iPhone 또는 iPad의 iOS 26 이상.
- 설정 › Apple Intelligence 및 Siri에서 Apple Intelligence를 켜고 모델을 다운로드해야 합니다. 기능을 켜면 다운로드가 시작됩니다.
- 실제 기기. 시뮬레이터에는 모델이 없습니다.
- `token_count`는 iOS 26.4 이상이 필요합니다.

별도의 권한 요청은 없습니다. 모든 작업은 기기 내에서 오프라인으로 무료로 실행됩니다.

Cove에는 두 가지 Python이 있으며, 둘 다 이 패키지를 포함하고 있습니다. 두 환경 모두에서 동일한 코드를 사용할 수 있습니다.

- 터미널의 `python3`와 에디터의 실행 버튼은 Cove Python(앱 내장 CPython 3.14)을 사용합니다. 여기에는 Apple의 공식 패키지가 그대로 들어 있습니다.
- `python3-linux`는 Cove의 Linux 환경에 있는 Debian의 Python입니다. 여기에는 이름, 인자, 결과 및 오류가 동일한 Cove 버전의 패키지가 들어 있습니다. 몇 가지 차이점은 [Mac과의 차이점](#differences-from-the-mac)을 참고하세요.

## 질문과 답변

```python
import asyncio
import apple_fm_sdk as fm


async def main():
    model = fm.SystemLanguageModel()
    available, reason = model.is_available()
    if not available:
        print("The on-device model is not available here:", reason)
        return

    session = fm.LanguageModelSession(instructions="Answer in one or two short sentences.")
    print(await session.respond("What is a haiku?"))


asyncio.run(main())
```

Apple의 패키지와 마찬가지로 `respond`, `stream_response` 및 도구의 `call`은 `async` 함수입니다. `asyncio.run`으로 실행하세요.

모델의 작성 방식을 바꾸려면 옵션을 전달하세요.

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)`를 사용하면 사용 사례(`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`)를 선택하거나 가드레일을 완화(`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`)할 수 있습니다. `fm.LanguageModelSession(model=model)`로 세션에 모델을 전달하세요.

## 작성 중인 답변 실시간으로 보기

`stream_response`는 모델이 답변을 작성하는 동안 결과를 반환합니다. 각 값은 새로 추가된 부분만이 아니라 지금까지 작성된 전체 답변입니다.

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

스트리밍은 텍스트만 반환합니다. 중단하려면 Ctrl+C를 누르세요. 앱에서도 모델 생성이 중단됩니다.

## @generable로 타입이 지정된 답변 받기

답변을 클래스로 정의하면 모델이 해당 필드를 채워줍니다. `fm.guide`로 각 필드의 설명과 값의 범위를 지정할 수 있습니다.

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide`는 `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum`, `regex`도 지원합니다. 클래스 없이 사용하려면 `schema=`(`fm.GenerationSchema`) 또는 `json_schema=`(dict)를 전달하세요. 이 경우 `fm.GeneratedContent`가 반환되며, `content.value(str, for_property="name")`으로 필드를 읽을 수 있습니다.

## 모델이 호출할 수 있는 도구

도구는 모델이 알 수 없는 정보를 얻기 위해 답변 중에 호출하는 스크립트 내 함수입니다.

```python
@fm.generable("Which city")
class CityArguments:
    city: str = fm.guide("The city's name")


class LocalTime(fm.Tool):
    name = "local_time"
    description = "The current time in a city"

    @property
    def arguments_schema(self) -> fm.GenerationSchema:
        return CityArguments.generation_schema()

    async def call(self, args: fm.GeneratedContent) -> str:
        city = args.value(str, for_property="city")
        times = {"tokyo": "21:30", "paris": "13:30"}
        return f"It is {times.get(city.lower(), '12:00')} in {city}."


session = fm.LanguageModelSession(tools=[LocalTime()])
print(await session.respond("What time is it in Tokyo right now?"))
```

`call`에서 예외가 발생하면 모델은 "Tool error: "와 오류 메시지를 전달받고 계속 진행합니다.

## 대화 이어가기

세션은 이전 대화 내용을 기억하므로, 앞선 질문에 이어서 다음 질문을 할 수 있습니다.

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

세션은 한 번에 하나의 요청만 처리합니다. 두 번째 요청은 첫 번째 요청이 끝날 때까지 대기합니다. 대화마다 별도의 세션을 사용하세요.

## 대화 저장 및 나중에 이어서 하기

`session.transcript`에는 전체 대화 내용이 담겨 있습니다. 이를 JSON으로 저장한 뒤 나중에 새 세션으로 불러올 수 있습니다.

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac에서 저장한 대화 기록도 그대로 사용할 수 있으며, 반대의 경우도 마찬가지입니다.

## 전체 예제

Cove에는 바로 실행해 볼 수 있는 예제가 포함되어 있습니다. **File › Open Examples**를 선택하고 `cove-sdk` 폴더에서 `apple_foundation_models.py`를 여세요. 질문하기, 답변 스트리밍, 타입이 지정된 답변 생성, 도구 호출, 대화 저장을 모두 다룹니다. 자세한 내용은 [예제](examples.md)를 참고하세요.

## Mac과의 차이점

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| 설치 | 내장됨 | 내장됨. `pip install apple-fm-sdk` 실행 시 이미 설치되어 있다고 표시됨 | `pip install apple-fm-sdk` 실행 시 Apple의 Swift 라이브러리를 빌드함 |
| 이미지 (`fm.ImageAttachment`) | iOS 27에서 작동 | `python3`을 사용하라는 `fm.ImagePromptError`(`NotImplementedError`이기도 함) 발생 | macOS 27에서 작동 |
| `model.variant` | iOS 27에서 지원 | 항상 `None` | Apple 문서와 동일 |
| `token_count` | iOS 26.4 이상 | iOS 26.4 이상 | Apple 문서와 동일 |
| 그 외 모든 기능 | 작동 | 작동 | 작동 |

"그 외 모든 기능"에는 `is_available`, `context_size`, `token_count`를 포함한 `SystemLanguageModel`, `respond`(텍스트, `generating=`, `schema=`, `json_schema=`, `options=`) 및 `stream_response`를 포함한 `LanguageModelSession`, 대화 기록(transcript), 도구, `@fm.generable` 및 `fm.guide`, 그리고 모든 오류 클래스가 포함됩니다. Cove에서 지원하지 않는 기능을 호출하면 그렇다고 알리는 오류를 발생시키며, 작동하는 척하지 않습니다.

`python3-linux`에서는 10분 동안 사용하지 않은 세션을 앱이 자동으로 닫으며, 동시에 최대 16개의 세션만 열 수 있습니다. Cove 외부에서 Cove 버전의 패키지를 임포트하면 `ImportError`가 발생하며 Mac에서는 `pip install apple-fm-sdk`를 사용하라고 안내합니다.

## 오류

두 Python 환경 모두 Apple의 오류를 그대로 사용합니다. 모든 오류는 `fm.FoundationModelsError`이며, 모델이 답변하는 도중 발생하는 오류는 `fm.GenerationError`이기도 합니다.

```python
try:
    print(await session.respond("Summarize this chapter: ..."))
except fm.ExceededContextWindowSizeError:
    print("The conversation is too long. Start a new session.")
except fm.GuardrailViolationError:
    print("The model will not answer this.")
except fm.FoundationModelsError as error:
    print("The model failed:", error)
```

그 외의 오류로는 `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError`, `fm.InvalidGenerationSchemaError`가 있습니다.

세션은 최대 `model.context_size`개의 토큰을 보관합니다. `await model.token_count(prompt)`를 사용하면 프롬프트가 차지하는 토큰 수를 확인할 수 있으며, `instructions=`, 스키마, 도구 목록 또는 대화 기록의 토큰 수도 계산할 수 있습니다.

## Node 및 터미널에서 사용하기

`apple_fm_sdk`는 Python 전용입니다. Node와 `cove call`에서는 Cove 버전이 기반으로 하는 세션 메서드를 통해 동일한 기능을 사용할 수 있습니다: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript), [close](reference/ai.md#ai.local.session.close) 및 토큰 계산을 위한 [ai.local.countTokens](reference/ai.md#ai.local.countTokens)가 있습니다. [ai.local.getStatus](reference/ai.md#ai.local.getStatus)는 `contextSize`도 제공합니다.

```js
import { ai } from 'cove';

const { id } = await ai.local.session.create({ instructions: 'Answer in one sentence.' });
const { requestId } = await ai.local.session.respond({ id, prompt: 'What is a haiku?' });
let event;
do {
  event = await ai.local.session.next({ id, requestId });
} while (event?.type !== 'done');
console.log(event.content);
await ai.local.session.close({ id });
```

단일 질문에는 [ai.local.generate](reference/ai.md#ai.local.generate)가 더 간단합니다.

## 문제가 발생했을 때

- **`is_available()`이 `(False, reason)`을 반환합니다.** `APPLE_INTELLIGENCE_NOT_ENABLED`: 설정 › Apple Intelligence 및 Siri에서 Apple Intelligence를 켜세요. `MODEL_NOT_READY`: 모델을 아직 다운로드 중입니다. 기기를 Wi-Fi와 전원에 연결해 두고 잠시 후 다시 시도하세요. `DEVICE_NOT_ELIGIBLE`: 이 기기에서는 모델을 실행할 수 없거나 iOS 버전이 26 미만입니다.
- **시뮬레이터에서 실행할 때.** 시뮬레이터에는 모델이 없습니다. 실제 iPhone 또는 iPad를 사용하세요.
- **`token_count`가 실패합니다.** iOS 26.4 이상이 필요합니다. iOS를 업데이트하세요.
- **`python3-linux`에서 `ImagePromptError`가 발생합니다.** iOS 27에서 이미지를 지원하는 `python3`로 스크립트를 실행하세요.
- **Mac에서 `ImportError`가 발생합니다.** Cove 버전의 패키지는 Cove 내부에서만 작동합니다. Mac에서는 `pip install apple-fm-sdk`를 실행해 Apple의 패키지를 설치하세요.

더 많은 오류에 대한 쉬운 설명은 [문제가 발생했을 때](troubleshooting.md)를 참고하세요.
