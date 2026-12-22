# แพ็กเกจ Python ของ Apple (apple_fm_sdk)

`apple_fm_sdk` คือแพ็กเกจ Python อย่างเป็นทางการของ Apple สำหรับโมเดลบนอุปกรณ์ ซึ่งเป็นโมเดลเบื้องหลัง Apple Intelligence บน Mac คุณจะติดตั้งด้วย `pip install apple-fm-sdk` ส่วนบน iPhone และ iPad มีเพียง Cove เท่านั้นที่ใช้งานได้ แพ็กเกจนี้ติดตั้งมาในตัว ดังนั้น `import apple_fm_sdk` จึงใช้งานได้ทันทีโดยไม่ต้องติดตั้งอะไรเพิ่ม และสคริปต์ที่คุณเขียนบน Mac ก็สามารถรันใน Cove ได้โดยไม่ต้องแก้ไข

แพ็กเกจนี้ใช้โมเดลเดียวกับ [`cove.ai.local`](reference/ai.md#ai.local.generate) สำหรับคำถามสั้นๆ `cove.ai.local.generate` จะสั้นกว่า และใช้งานได้ทั้งใน Python, Node และเทอร์มินัล ส่วน `apple_fm_sdk` เหมาะสำหรับการสนทนา คำตอบที่แสดงผลขณะกำลังเขียน เครื่องมือที่โมเดลเรียกใช้ได้ คำตอบแบบกำหนดโครงสร้าง และโค้ดที่คุณใช้ร่วมกับ Mac

## สิ่งที่คุณต้องมี

- iOS 26 หรือใหม่กว่า บน iPhone หรือ iPad ที่รองรับ Apple Intelligence
- เปิดใช้งาน Apple Intelligence ใน การตั้งค่า › Apple Intelligence และ Siri และดาวน์โหลดโมเดลเรียบร้อยแล้ว การดาวน์โหลดจะเริ่มขึ้นเมื่อคุณเปิดใช้งาน
- อุปกรณ์จริง ตัวจำลองไม่มีโมเดลนี้
- `token_count` ต้องใช้ iOS 26.4 หรือใหม่กว่า

ไม่มีการขอสิทธิ์เพิ่มเติม ทุกอย่างทำงานบนอุปกรณ์ แบบออฟไลน์ และฟรี

Cove มี Python สองตัว และทั้งคู่มีแพ็กเกจนี้ โค้ดของคุณจึงเหมือนกันในทั้งสองตัว:

- `python3` ในเทอร์มินัล และปุ่ม Run ของตัวแก้ไข จะใช้ Cove Python (CPython 3.14 ภายในแอป) ซึ่งมีแพ็กเกจของ Apple เองโดยไม่มีการเปลี่ยนแปลง
- `python3-linux` คือ Python ของ Debian ใน Linux ของ Cove ซึ่งมีสำเนาแพ็กเกจของ Cove ที่มีชื่อ อาร์กิวเมนต์ ผลลัพธ์ และข้อผิดพลาดเหมือนกัน มีบางสิ่งที่แตกต่างออกไป ดูได้ที่ [ความแตกต่างจาก Mac](#differences-from-the-mac)

## คำถามและคำตอบ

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

`respond`, `stream_response` และ `call` ของเครื่องมือเป็น `async` เช่นเดียวกับในแพ็กเกจของ Apple ให้รันด้วย `asyncio.run`

หากต้องการเปลี่ยนวิธีการเขียนของโมเดล ให้ส่งตัวเลือกเข้าไป:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` ใช้เลือกกรณีการใช้งาน (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) หรือข้อจำกัดที่ผ่อนปรนลง (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) จากนั้นส่งโมเดลให้กับเซสชันด้วย `fm.LanguageModelSession(model=model)`

## แสดงคำตอบขณะกำลังเขียน

`stream_response` จะส่งคำตอบกลับมาในขณะที่โมเดลกำลังเขียน โดยแต่ละค่าคือคำตอบทั้งหมดจนถึงขณะนั้น ไม่ใช่แค่ส่วนที่เพิ่มเข้ามาใหม่:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

การสตรีมจะให้เฉพาะข้อความเท่านั้น กด Ctrl+C เพื่อหยุด: โมเดลในแอปก็จะหยุดด้วยเช่นกัน

## คำตอบแบบกำหนดโครงสร้างด้วย @generable

อธิบายคำตอบเป็นคลาส แล้วโมเดลจะเติมข้อมูลให้ `fm.guide` ใช้บอกว่าแต่ละฟิลด์คืออะไรและจำกัดค่าของมัน:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` ยังรับ `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` และ `regex` ได้ด้วย หากไม่ใช้คลาส ให้ส่ง `schema=` (ซึ่งเป็น `fm.GenerationSchema`) หรือ `json_schema=` (ซึ่งเป็น dict) จากนั้นคุณจะได้ `fm.GeneratedContent` และอ่านฟิลด์ได้ด้วย `content.value(str, for_property="name")`

## เครื่องมือที่โมเดลเรียกใช้ได้

เครื่องมือคือฟังก์ชันในสคริปต์ของคุณที่โมเดลเรียกใช้ขณะตอบคำถาม สำหรับสิ่งที่โมเดลไม่รู้:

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

หาก `call` เกิดข้อยกเว้น โมเดลจะได้รับ "Tool error: " พร้อมข้อความนั้น และทำงานต่อไป

## การสนทนา

เซสชันจะจดจำสิ่งที่พูดคุยกันไว้ คำถามถัดไปจึงสามารถต่อยอดจากคำถามก่อนหน้าได้:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

เซสชันจะตอบคำขอทีละรายการ คำขอที่สองจะรอจนกว่าคำขอแรกจะเสร็จสิ้น ควรใช้หนึ่งเซสชันต่อหนึ่งการสนทนา

## บันทึกการสนทนาและกลับมาคุยต่อภายหลัง

`session.transcript` เก็บการสนทนาทั้งหมดไว้ บันทึกเป็น JSON แล้วเริ่มเซสชันใหม่จากไฟล์นั้นในภายหลังได้:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

บันทึกการสนทนาที่เซฟไว้บน Mac ก็ใช้งานได้เช่นเดียวกัน และในทางกลับกันก็ใช้ได้ด้วย

## ตัวอย่างฉบับเต็ม

Cove มีตัวอย่างนี้มาให้ในรูปแบบสคริปต์ที่รันได้เลย: เลือก **File › Open Examples** เปิดโฟลเดอร์ `cove-sdk` แล้วเลือก `apple_foundation_models.py` สคริปต์นี้จะถามคำถาม สตรีมคำตอบ สร้างคำตอบแบบกำหนดโครงสร้าง เรียกใช้เครื่องมือ และบันทึกการสนทนา ดูเพิ่มเติมที่ [ตัวอย่าง](examples.md)

## ความแตกต่างจาก Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| การติดตั้ง | มีมาในตัว | มีมาในตัว `pip install apple-fm-sdk` จะบอกว่าติดตั้งแล้ว | `pip install apple-fm-sdk` ซึ่งจะบิลด์ไลบรารี Swift ของ Apple |
| รูปภาพ (`fm.ImageAttachment`) | ใช้งานได้บน iOS 27 | เกิด `fm.ImagePromptError` (ซึ่งเป็น `NotImplementedError` ด้วย) ที่บอกว่าให้ใช้ `python3` | ใช้งานได้บน macOS 27 |
| `model.variant` | บน iOS 27 | เป็น `None` เสมอ | ตามเอกสารของ Apple |
| `token_count` | iOS 26.4 หรือใหม่กว่า | iOS 26.4 หรือใหม่กว่า | ตามเอกสารของ Apple |
| ส่วนอื่นๆ ทั้งหมด | ใช้งานได้ | ใช้งานได้ | ใช้งานได้ |

"ส่วนอื่นๆ ทั้งหมด" หมายถึง: `SystemLanguageModel` พร้อม `is_available`, `context_size` และ `token_count`; `LanguageModelSession` พร้อม `respond` (ข้อความ, `generating=`, `schema=`, `json_schema=`, `options=`) และ `stream_response`; บันทึกการสนทนา; เครื่องมือ; `@fm.generable` และ `fm.guide`; รวมถึงคลาสข้อผิดพลาดทุกตัว สิ่งที่ Cove ทำไม่ได้จะแจ้งข้อผิดพลาดบอกไว้ตรงๆ โดยไม่แสร้งทำเป็นว่าใช้งานได้

ใน `python3-linux` แอปจะปิดเซสชันที่ไม่มีใครใช้งานนาน 10 นาที และเปิดเซสชันพร้อมกันได้สูงสุด 16 เซสชัน การนำเข้าสำเนาของ Cove นอกแอป Cove จะทำให้เกิด `ImportError` และบอกว่าให้รัน `pip install apple-fm-sdk` บน Mac

## ข้อผิดพลาด

ข้อผิดพลาดเป็นของ Apple เหมือนกันใน Python ทั้งสองตัว ทั้งหมดเป็น `fm.FoundationModelsError` ส่วนข้อผิดพลาดที่เกิดขึ้นขณะโมเดลกำลังตอบจะเป็น `fm.GenerationError` ด้วย:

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

ตัวอื่นๆ ได้แก่: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` และ `fm.InvalidGenerationSchemaError`

หนึ่งเซสชันรองรับได้ `model.context_size` โทเค็น `await model.token_count(prompt)` จะบอกว่าพรอมต์ใช้กี่โทเค็น และยังนับ `instructions=`, สคีมา, รายการเครื่องมือ หรือบันทึกการสนทนาได้ด้วย

## จาก Node และเทอร์มินัล

`apple_fm_sdk` ใช้ได้เฉพาะใน Python เท่านั้น ส่วน Node และ `cove call` จะได้ความสามารถเดียวกันจากเมธอดของเซสชันที่สำเนาของ Cove สร้างทับอยู่: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) และ [close](reference/ai.md#ai.local.session.close) พร้อม [ai.local.countTokens](reference/ai.md#ai.local.countTokens) สำหรับนับโทเค็น นอกจากนี้ [ai.local.getStatus](reference/ai.md#ai.local.getStatus) ยังให้ค่า `contextSize` ด้วย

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

สำหรับคำถามเดียว [ai.local.generate](reference/ai.md#ai.local.generate) จะเรียบง่ายกว่า

## เมื่อมีสิ่งผิดพลาดเกิดขึ้น

- **`is_available()` คืนค่า `(False, reason)`** `APPLE_INTELLIGENCE_NOT_ENABLED`: เปิดใช้งาน Apple Intelligence ใน การตั้งค่า › Apple Intelligence และ Siri `MODEL_NOT_READY`: โมเดลยังดาวน์โหลดอยู่ ให้เชื่อมต่ออุปกรณ์กับ Wi-Fi และเสียบปลั๊กไว้ แล้วลองใหม่ภายหลัง `DEVICE_NOT_ELIGIBLE`: อุปกรณ์นี้ไม่สามารถรันโมเดลได้ หรือใช้ iOS ที่เก่ากว่า 26
- **ในตัวจำลอง** ตัวจำลองไม่มีโมเดลนี้ ให้ใช้ iPhone หรือ iPad จริง
- **`token_count` ล้มเหลว** ต้องใช้ iOS 26.4 หรือใหม่กว่า ให้อัปเดต iOS
- **`ImagePromptError` ใน `python3-linux`** ให้รันสคริปต์ด้วย `python3` ซึ่งรองรับรูปภาพบน iOS 27
- **`ImportError` บน Mac** สำเนาของ Cove ใช้งานได้เฉพาะใน Cove เท่านั้น บน Mac ให้รัน `pip install apple-fm-sdk` เพื่อติดตั้งแพ็กเกจของ Apple

ดูคำอธิบายข้อผิดพลาดเพิ่มเติมแบบเข้าใจง่ายได้ที่ [เมื่อมีสิ่งผิดพลาดเกิดขึ้น](troubleshooting.md)
