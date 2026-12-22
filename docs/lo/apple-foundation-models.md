# ແພັກເກດ Python ຂອງ Apple (apple_fm_sdk)

`apple_fm_sdk` ແມ່ນແພັກເກດ Python ທາງການຂອງ Apple ສຳລັບໂມເດວເທິງອຸປະກອນ, ເຊິ່ງເປັນໂມເດວທີ່ຢູ່ເບື້ອງຫຼັງ Apple Intelligence. ເທິງ Mac ທ່ານສາມາດຕິດຕັ້ງໄດ້ດ້ວຍ `pip install apple-fm-sdk`. Cove ເປັນບ່ອນດຽວທີ່ມັນໃຊ້ງານໄດ້ເທິງ iPhone ແລະ iPad. ມັນຖືກຕິດຕັ້ງມາພ້ອມແລ້ວ, ດັ່ງນັ້ນ `import apple_fm_sdk` ຈຶ່ງໃຊ້ໄດ້ໂດຍບໍ່ຕ້ອງຕິດຕັ້ງຫຍັງເພີ່ມ, ແລະ ສະຄຣິບທີ່ທ່ານຂຽນເທິງ Mac ກໍສາມາດແລ່ນໃນ Cove ໄດ້ໂດຍບໍ່ຕ້ອງແກ້ໄຂ.

ມັນໃຊ້ໂມເດວດຽວກັນກັບ [`cove.ai.local`](reference/ai.md#ai.local.generate). ສຳລັບຄຳຖາມສັ້ນໆ, `cove.ai.local.generate` ແມ່ນສັ້ນກວ່າ, ແລະ ໃຊ້ໄດ້ໃນ Python, Node ແລະ ເທີມິນອນ. ໃຫ້ໃຊ້ `apple_fm_sdk` ສຳລັບການສົນທະນາ, ຄຳຕອບທີ່ປະກົດຂຶ້ນໃນຂະນະທີ່ກຳລັງຂຽນ, ເຄື່ອງມືທີ່ໂມເດວສາມາດເອີ້ນໃຊ້ໄດ້, ຄຳຕອບທີ່ມີປະເພດຂໍ້ມູນກຳນົດໄວ້, ແລະ ໂຄດທີ່ທ່ານແບ່ງປັນກັບ Mac.

## ສິ່ງທີ່ທ່ານຕ້ອງການ

- iOS 26 ຫຼື ໃໝ່ກວ່າ, ເທິງ iPhone ຫຼື iPad ທີ່ຮອງຮັບ Apple Intelligence.
- ເປີດໃຊ້ Apple Intelligence ໃນ Settings › Apple Intelligence & Siri, ແລະ ດາວໂຫຼດໂມເດວແລ້ວ. ການດາວໂຫຼດຈະເລີ່ມຂຶ້ນເມື່ອທ່ານເປີດໃຊ້ມັນ.
- ອຸປະກອນຕົວຈິງ. ຕົວຈຳລອງ (simulator) ບໍ່ມີໂມເດວນີ້.
- `token_count` ຕ້ອງການ iOS 26.4 ຫຼື ໃໝ່ກວ່າ.

ບໍ່ມີການຂໍອະນຸຍາດໃດໆ. ທຸກຢ່າງແລ່ນຢູ່ເທິງອຸປະກອນ, ແບບອອບລາຍ ແລະ ຟຣີ.

Cove ມີ Python ສອງໂຕ, ແລະ ທັງສອງໂຕມີແພັກເກດນີ້. ໂຄດຂອງທ່ານຈະຄືກັນໃນທັງສອງ:

- `python3` ໃນເທີມິນອນ, ແລະ ປຸ່ມ Run ຂອງຕົວແກ້ໄຂ, ໃຊ້ Cove Python (CPython 3.14 ພາຍໃນແອັບ). ມັນມີແພັກເກດຂອງ Apple ເອງໂດຍບໍ່ມີການປ່ຽນແປງ.
- `python3-linux` ແມ່ນ Python ຂອງ Debian ໃນ Linux ຂອງ Cove. ມັນມີສຳເນົາແພັກເກດຂອງ Cove, ທີ່ມີຊື່, ອາກິວເມັນ, ຜົນລັບ ແລະ ຂໍ້ຜິດພາດຄືກັນ. ມີບາງຢ່າງທີ່ແຕກຕ່າງ: ເບິ່ງທີ່ [ຄວາມແຕກຕ່າງຈາກ Mac](#differences-from-the-mac).

## ຄຳຖາມ ແລະ ຄຳຕອບ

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

`respond`, `stream_response` ແລະ `call` ຂອງເຄື່ອງມືແມ່ນ `async`, ຄືກັນກັບໃນແພັກເກດຂອງ Apple. ແລ່ນພວກມັນດ້ວຍ `asyncio.run`.

ເພື່ອປ່ຽນວິທີການຂຽນຂອງໂມເດວ, ໃຫ້ສົ່ງຕົວເລືອກເຂົ້າໄປ:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` ເລືອກກໍລະນີການໃຊ້ງານ (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) ຫຼື ຂອບເຂດການຄວບຄຸມທີ່ຜ່ອນຄາຍກວ່າ (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). ສົ່ງໂມເດວໃຫ້ເຊສຊັນດ້ວຍ `fm.LanguageModelSession(model=model)`.

## ສະແດງຄຳຕອບໃນຂະນະທີ່ກຳລັງຂຽນ

`stream_response` ໃຫ້ຄຳຕອບໃນຂະນະທີ່ໂມເດວກຳລັງຂຽນ. ແຕ່ລະຄ່າແມ່ນຄຳຕອບທັງໝົດຈົນເຖິງປັດຈຸບັນ, ບໍ່ແມ່ນສະເພາະສ່ວນໃໝ່:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

ການສະຕຣີມຈະໃຫ້ສະເພາະຂໍ້ຄວາມເທົ່ານັ້ນ. ກົດ Ctrl+C ເພື່ອຢຸດ: ໂມເດວຈະຢຸດໃນແອັບເຊັ່ນກັນ.

## ຄຳຕອບທີ່ມີປະເພດຂໍ້ມູນກຳນົດໄວ້ດ້ວຍ @generable

ອະທິບາຍຄຳຕອບເປັນຄລາສ, ແລ້ວໂມເດວຈະຕື່ມຂໍ້ມູນໃສ່. `fm.guide` ບອກວ່າແຕ່ລະຟິວແມ່ນຫຍັງ ແລະ ຈຳກັດຄ່າຂອງມັນ:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` ຍັງຮັບ `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` ແລະ `regex`. ຖ້າບໍ່ມີຄລາສ, ໃຫ້ສົ່ງ `schema=` (`fm.GenerationSchema`) ຫຼື `json_schema=` (dict). ຈາກນັ້ນທ່ານຈະໄດ້ຮັບ `fm.GeneratedContent`; ອ່ານຟິວດ້ວຍ `content.value(str, for_property="name")`.

## ເຄື່ອງມືທີ່ໂມເດວສາມາດເອີ້ນໃຊ້ໄດ້

ເຄື່ອງມືແມ່ນຟັງຊັນໃນສະຄຣິບຂອງທ່ານທີ່ໂມເດວເອີ້ນໃຊ້ໃນຂະນະທີ່ມັນຕອບ, ສຳລັບສິ່ງທີ່ມັນບໍ່ສາມາດຮູ້ໄດ້:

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

ຖ້າ `call` ຖິ້ມຂໍ້ຍົກເວັ້ນ, ໂມເດວຈະໄດ້ຮັບ "Tool error: " ແລະ ຂໍ້ຄວາມນັ້ນ, ແລ້ວດຳເນີນການຕໍ່.

## ການສົນທະນາ

ເຊສຊັນຈະຈື່ສິ່ງທີ່ໄດ້ເວົ້າໄປແລ້ວ, ດັ່ງນັ້ນຄຳຖາມຕໍ່ໄປຈຶ່ງສາມາດຕໍ່ຍອດຈາກຄຳຖາມກ່ອນໜ້າໄດ້:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

ເຊສຊັນຈະຕອບຄຳຂໍເທື່ອລະອັນ. ຄຳຂໍທີສອງຈະລໍຖ້າຈົນກວ່າອັນທຳອິດຈະສຳເລັດ. ໃຫ້ໃຊ້ໜຶ່ງເຊສຊັນຕໍ່ໜຶ່ງການສົນທະນາ.

## ບັນທຶກການສົນທະນາ ແລະ ສືບຕໍ່ໃນພາຍຫຼັງ

`session.transcript` ເກັບຮັກສາການສົນທະນາທັງໝົດ. ບັນທຶກມັນເປັນ JSON, ແລະ ເລີ່ມເຊສຊັນໃໝ່ຈາກມັນໃນພາຍຫຼັງ:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

ບັນທຶກການສົນທະນາທີ່ບັນທຶກໄວ້ເທິງ Mac ກໍໃຊ້ໄດ້ເຊັ່ນກັນ, ແລະ ໃນທາງກັບກັນ.

## ຕົວຢ່າງທັງໝົດ

Cove ມາພ້ອມກັບສະຄຣິບນີ້ທີ່ທ່ານສາມາດແລ່ນໄດ້: ເລືອກ **File › Open Examples**, ເປີດໂຟນເດີ `cove-sdk` ແລ້ວເປີດ `apple_foundation_models.py`. ມັນຈະຖາມຄຳຖາມ, ສະຕຣີມຄຳຕອບ, ສ້າງຄຳຕອບທີ່ມີປະເພດຂໍ້ມູນກຳນົດໄວ້, ເອີ້ນໃຊ້ເຄື່ອງມື ແລະ ບັນທຶກການສົນທະນາ. ເບິ່ງທີ່ [ຕົວຢ່າງ](examples.md).

## ຄວາມແຕກຕ່າງຈາກ Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| ການຕິດຕັ້ງ | ຕິດຕັ້ງມາພ້ອມ | ຕິດຕັ້ງມາພ້ອມ. `pip install apple-fm-sdk` ຈະບອກວ່າຕິດຕັ້ງແລ້ວ | `pip install apple-fm-sdk`, ເຊິ່ງຈະສ້າງໄລບຣາຣີ Swift ຂອງ Apple |
| ຮູບພາບ (`fm.ImageAttachment`) | ໃຊ້ໄດ້ເທິງ iOS 27 | ຖິ້ມ `fm.ImagePromptError` (ເຊິ່ງເປັນ `NotImplementedError` ນຳ) ທີ່ບອກໃຫ້ໃຊ້ `python3` | ໃຊ້ໄດ້ເທິງ macOS 27 |
| `model.variant` | ເທິງ iOS 27 | ເປັນ `None` ສະເໝີ | ຕາມເອກະສານຂອງ Apple |
| `token_count` | iOS 26.4 ຫຼື ໃໝ່ກວ່າ | iOS 26.4 ຫຼື ໃໝ່ກວ່າ | ຕາມເອກະສານຂອງ Apple |
| ທຸກຢ່າງອື່ນໆ | ໃຊ້ໄດ້ | ໃຊ້ໄດ້ | ໃຊ້ໄດ້ |

"ທຸກຢ່າງອື່ນໆ" ໝາຍເຖິງ: `SystemLanguageModel` ພ້ອມ `is_available`, `context_size` ແລະ `token_count`; `LanguageModelSession` ພ້ອມ `respond` (ຂໍ້ຄວາມ, `generating=`, `schema=`, `json_schema=`, `options=`) ແລະ `stream_response`; ບັນທຶກການສົນທະນາ; ເຄື່ອງມື; `@fm.generable` ແລະ `fm.guide`; ແລະ ທຸກຄລາສຂໍ້ຜິດພາດ. ສິ່ງໃດທີ່ Cove ບໍ່ສາມາດເຮັດໄດ້ຈະຖິ້ມຂໍ້ຜິດພາດທີ່ບອກໄວ້ແບບນັ້ນ. ມັນບໍ່ເຄີຍທຳທ່າວ່າໃຊ້ໄດ້.

ໃນ `python3-linux`, ແອັບຈະປິດເຊສຊັນທີ່ບໍ່ມີໃຜໃຊ້ເປັນເວລາ 10 ນາທີ, ແລະ ເປີດໄດ້ສູງສຸດ 16 ເຊສຊັນໃນເວລາດຽວກັນ. ການນຳເຂົ້າສຳເນົາຂອງ Cove ນອກ Cove ຈະຖິ້ມ `ImportError` ແລະ ບອກໃຫ້ `pip install apple-fm-sdk` ເທິງ Mac.

## ຂໍ້ຜິດພາດ

ຂໍ້ຜິດພາດແມ່ນຂອງ Apple, ໃນທັງສອງ Python. ທັງໝົດແມ່ນ `fm.FoundationModelsError`; ຂໍ້ຜິດພາດໃນຂະນະທີ່ໂມເດວຕອບຍັງເປັນ `fm.GenerationError` ນຳ:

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

ຂໍ້ຜິດພາດອື່ນໆ: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` ແລະ `fm.InvalidGenerationSchemaError`.

ເຊສຊັນເກັບໄດ້ `model.context_size` ໂທເຄັນ. `await model.token_count(prompt)` ບອກວ່າພຣອມໃຊ້ຈັກໂທເຄັນ. ມັນຍັງນັບ `instructions=`, schema, ລາຍການເຄື່ອງມື ຫຼື ບັນທຶກການສົນທະນາ.

## ຈາກ Node ແລະ ເທີມິນອນ

`apple_fm_sdk` ແມ່ນສຳລັບ Python ເທົ່ານັ້ນ. Node ແລະ `cove call` ໄດ້ຮັບຄຸນສົມບັດດຽວກັນຈາກເມທອດຂອງເຊສຊັນທີ່ສຳເນົາຂອງ Cove ສ້າງຂຶ້ນເທິງນັ້ນ: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) ແລະ [close](reference/ai.md#ai.local.session.close), ພ້ອມດ້ວຍ [ai.local.countTokens](reference/ai.md#ai.local.countTokens) ສຳລັບໂທເຄັນ. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) ຍັງໃຫ້ `contextSize` ນຳ.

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

ສຳລັບຄຳຖາມດຽວ, [ai.local.generate](reference/ai.md#ai.local.generate) ແມ່ນງ່າຍກວ່າ.

## ເມື່ອມີບາງຢ່າງຜິດພາດ

- **`is_available()` ສົ່ງຄືນ `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: ເປີດໃຊ້ Apple Intelligence ໃນ Settings › Apple Intelligence & Siri. `MODEL_NOT_READY`: ໂມເດວຍັງກຳລັງດາວໂຫຼດຢູ່; ໃຫ້ອຸປະກອນເຊື່ອມຕໍ່ Wi-Fi ແລະ ສຽບໄຟໄວ້, ແລ້ວລອງໃໝ່ໃນພາຍຫຼັງ. `DEVICE_NOT_ELIGIBLE`: ອຸປະກອນນີ້ບໍ່ສາມາດແລ່ນໂມເດວໄດ້, ຫຼື iOS ເກົ່າກວ່າ 26.
- **ໃນຕົວຈຳລອງ (simulator).** ຕົວຈຳລອງບໍ່ມີໂມເດວນີ້. ໃຫ້ໃຊ້ iPhone ຫຼື iPad ຕົວຈິງ.
- **`token_count` ລົ້ມເຫຼວ.** ມັນຕ້ອງການ iOS 26.4 ຫຼື ໃໝ່ກວ່າ. ໃຫ້ອັບເດດ iOS.
- **`ImagePromptError` ໃນ `python3-linux`.** ແລ່ນສະຄຣິບດ້ວຍ `python3`, ເຊິ່ງຮັບຮູບພາບໄດ້ເທິງ iOS 27.
- **`ImportError` ເທິງ Mac.** ສຳເນົາຂອງ Cove ໃຊ້ໄດ້ສະເພາະໃນ Cove ເທົ່ານັ້ນ. ເທິງ Mac, ໃຫ້ແລ່ນ `pip install apple-fm-sdk` ເພື່ອຮັບແພັກເກດຂອງ Apple.

ຂໍ້ຜິດພາດເພີ່ມເຕີມໃນພາສາທີ່ເຂົ້າໃຈງ່າຍ: [ເມື່ອມີບາງຢ່າງຜິດພາດ](troubleshooting.md).
