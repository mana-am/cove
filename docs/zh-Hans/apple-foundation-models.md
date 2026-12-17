# Apple 的 Python 包（apple_fm_sdk）

`apple_fm_sdk` 是 Apple 官方为其端侧模型（即 Apple 智能背后的模型）推出的 Python 包。在 Mac 上你需要通过 `pip install apple-fm-sdk` 安装它。而在 iPhone 和 iPad 上，Cove 是唯一能运行它的地方。它已内置在应用中，因此无需任何安装即可直接 `import apple_fm_sdk`，你在 Mac 上写的脚本也能原封不动地在 Cove 中运行。

它使用的是与 [`cove.ai.local`](reference/ai.md#ai.local.generate) 相同的模型。如果只是快速提问一次，`cove.ai.local.generate` 更简短，且同时支持 Python、Node 和终端。而当你需要多轮对话、边生成边显示答案、让模型调用工具、获取类型化输出，或是与 Mac 共用代码时，请使用 `apple_fm_sdk`。

## 使用前提

- 运行 iOS 26 或更高版本，且设备为支持 Apple 智能的 iPhone 或 iPad。
- 在“设置”›“Apple 智能与 Siri”中开启 Apple 智能，并已完成模型下载（开启后会自动开始下载）。
- 使用真机。模拟器中没有该模型。
- `token_count` 需要 iOS 26.4 或更高版本。

无需请求任何权限。所有计算都在本地设备上离线运行，完全免费。

Cove 内置了两个 Python 环境，两者都包含这个包，你的代码在两个环境中完全通用：

- 终端中的 `python3` 以及编辑器的“运行”按钮使用的是 Cove Python（应用内置的 CPython 3.14），其中包含原封不动的 Apple 官方包。
- `python3-linux` 是 Cove 的 Linux 环境中的 Debian Python。它包含 Cove 提供的同名副本，名称、参数、返回值和错误类型均完全一致。少数差异请参见[与 Mac 版的差异](#differences-from-the-mac)。

## 一问一答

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

与 Apple 官方包一样，`respond`、`stream_response` 以及工具的 `call` 方法都是 `async` 异步的，请使用 `asyncio.run` 运行。

若要调整模型的生成方式，可以传入选项：

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` 可以指定使用场景（例如 `fm.SystemLanguageModelUseCase.CONTENT_TAGGING`）或更宽松的安全护栏（`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`）。通过 `fm.LanguageModelSession(model=model)` 将模型传给会话。

## 边生成边显示答案

`stream_response` 会在模型生成过程中实时返回内容。每次返回的值都是截至目前的完整回答，而不仅仅是新增的部分：

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

流式输出仅支持纯文本。按 Ctrl+C 可随时停止：应用内的模型也会同步停止生成。

## 使用 @generable 获取类型化输出

将期望的回答描述为一个类，模型便会按结构填充字段。`fm.guide` 用于说明每个字段的含义并限制其取值范围：

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` 还支持 `anyOf`、`constant`、`count`、`element`、`max_items`、`maximum`、`min_items`、`minimum` 和 `regex`。如果不想定义类，也可以传入 `schema=`（一个 `fm.GenerationSchema`）或 `json_schema=`（一个字典）。此时你会得到一个 `fm.GeneratedContent`，可以通过 `content.value(str, for_property="name")` 读取字段。

## 让模型调用工具

工具是你脚本中的一个函数，当遇到模型本身无法获知的信息时，它会在回答过程中调用该函数：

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

如果 `call` 抛出异常，模型会收到 "Tool error: " 及错误信息，并继续完成后续回答。

## 多轮对话

会话会记住之前的对话内容，因此后续提问可以承接上一轮的语境：

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

同一个会话一次只能处理一个请求；第二个请求会等待第一个请求完成后再执行。请为每段独立对话创建一个会话。

## 保存对话并稍后继续

`session.transcript` 保存了完整的对话记录。你可以将其存为 JSON，并在之后从中恢复新的会话：

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

在 Mac 上保存的对话记录同样可以在这里使用，反之亦然。

## 完整示例

Cove 内置了可运行的完整示例脚本：选择 **File › Open Examples**，打开 `cove-sdk` 文件夹，然后打开 `apple_foundation_models.py`。它会演示提问、流式输出、生成类型化输出、调用工具以及保存对话。详情请参见[示例](examples.md)。

## 与 Mac 版的差异

| | `python3`（Cove Python） | `python3-linux` | Mac |
| --- | --- | --- | --- |
| 安装 | 已内置 | 已内置。运行 `pip install apple-fm-sdk` 会提示已安装 | `pip install apple-fm-sdk`，会编译 Apple 的 Swift 库 |
| 图片（`fm.ImageAttachment`） | 在 iOS 27 上可用 | 抛出 `fm.ImagePromptError`（同时也是 `NotImplementedError`），提示改用 `python3` | 在 macOS 27 上可用 |
| `model.variant` | 在 iOS 27 上可用 | 始终为 `None` | 与 Apple 文档一致 |
| `token_count` | iOS 26.4 或更高版本 | iOS 26.4 或更高版本 | 与 Apple 文档一致 |
| 其他所有功能 | 可用 | 可用 | 可用 |

“其他所有功能”包括：`SystemLanguageModel` 的 `is_available`、`context_size` 和 `token_count`；`LanguageModelSession` 的 `respond`（纯文本、`generating=`、`schema=`、`json_schema=`、`options=`）和 `stream_response`；对话记录（transcripts）；工具；`@fm.generable` 和 `fm.guide`；以及所有的错误类。Cove 无法支持的功能会明确抛出相应的错误，绝不会假装可用。

在 `python3-linux` 中，如果某个会话连续 10 分钟未被使用，应用会自动关闭它，且同时最多只能打开 16 个会话。如果在 Cove 外部导入 Cove 的副本，会抛出 `ImportError` 并提示在 Mac 上使用 `pip install apple-fm-sdk`。

## 错误处理

两个 Python 环境中的错误类型均与 Apple 官方一致。所有错误都继承自 `fm.FoundationModelsError`；模型生成过程中发生的错误同时也是 `fm.GenerationError`：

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

其他错误类包括：`fm.AssetsUnavailableError`、`fm.RateLimitedError`、`fm.ConcurrentRequestsError`、`fm.RefusalError`、`fm.UnsupportedLanguageOrLocaleError`、`fm.UnsupportedGuideError`、`fm.DecodingFailureError` 和 `fm.InvalidGenerationSchemaError`。

每个会话可容纳 `model.context_size` 个 token。`await model.token_count(prompt)` 可以计算提示词占用的 token 数，它也支持传入 `instructions=`、schema、工具列表或对话记录。

## 在 Node 和终端中使用

`apple_fm_sdk` 仅支持 Python。Node 和 `cove call` 可以通过 Cove 底层所基于的会话方法获得相同的功能：[ai.local.session.create](reference/ai.md#ai.local.session.create)、[respond](reference/ai.md#ai.local.session.respond)、[next](reference/ai.md#ai.local.session.next)、[toolResult](reference/ai.md#ai.local.session.toolResult)、[cancel](reference/ai.md#ai.local.session.cancel)、[getTranscript](reference/ai.md#ai.local.session.getTranscript) 和 [close](reference/ai.md#ai.local.session.close)，以及用于计算 token 的 [ai.local.countTokens](reference/ai.md#ai.local.countTokens)。[ai.local.getStatus](reference/ai.md#ai.local.getStatus) 还会返回 `contextSize`。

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

如果只是单次提问，[ai.local.generate](reference/ai.md#ai.local.generate) 会更简单。

## 常见问题排查

- **`is_available()` 返回 `(False, reason)`。** `APPLE_INTELLIGENCE_NOT_ENABLED`：请在“设置”›“Apple 智能与 Siri”中开启 Apple 智能。`MODEL_NOT_READY`：模型仍在下载中，请保持设备连接 Wi-Fi 并接通电源，稍后再试。`DEVICE_NOT_ELIGIBLE`：当前设备不支持运行该模型，或 iOS 版本低于 26。
- **在模拟器中运行。** 模拟器不包含该模型，请使用真机 iPhone 或 iPad。
- **`token_count` 调用失败。** 该功能需要 iOS 26.4 或更高版本，请升级 iOS。
- **在 `python3-linux` 中遇到 `ImagePromptError`。** 请改用 `python3` 运行脚本，它在 iOS 27 上支持图片。
- **在 Mac 上遇到 `ImportError`。** Cove 的副本仅在 Cove 内有效。在 Mac 上请运行 `pip install apple-fm-sdk` 安装 Apple 官方包。

更多通俗易懂的错误说明请参见：[常见问题排查](troubleshooting.md)。
