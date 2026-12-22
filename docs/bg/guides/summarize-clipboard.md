# Обобщаване на текста в клипборда с модела на устройството

`ai.local.generate` отговаря на заявка с модела на Apple на самото устройство. Скриптът може да прочете копирания текст, да го обобщи и да запише обобщението обратно в клипборда, без интернет.

## Какво ще направите

Копирайте статия или дълго съобщение и стартирайте скрипта. В диалогов прозорец ще видите обобщение в три изречения. Докоснете Copy, за да замените съдържанието на клипборда с обобщението.

## Какво ви трябва

- iOS или iPadOS 26 или по-нова версия, устройство с поддръжка на Apple Intelligence и включена функция Apple Intelligence в Настройки.
- Cove, отворено на екрана, за да може скриптът да прочете клипборда и да покаже диалоговия прозорец.
- Всичко остава на устройството. Не са нужни интернет или ключ за API.

Моделът е малък. Справя се добре с обобщаване, преформулиране и извличане на подробности от текста. Познанията му за факти извън подадения текст са ограничени.

## Проверка дали моделът е наличен

```python
import cove

print(cove.ai.local.get_status())
```

`available` е true, когато моделът може да се използва. В противен случай `reason` посочва причината, `os` (версията на системата е под 26) или `device`. `detail` дава повече подробности, например `appleIntelligenceNotEnabled` или `modelNotReady` (моделът още се изтегля). `message` съдържа изречение, което можете да покажете.

<a id="in-python"></a>

## Скриптът на Python

Запазете го като `Scripts/summarize.py`.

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

- `cove.paste()` и `cove.copy()` са кратки имена на `cove.data.clipboard.read()` и `cove.data.clipboard.write()`.
- `ui.alert` връща индекса на докоснатия бутон, така че 0 отговаря на Copy. Ако затворите прозореца, без да изберете бутон, връща `None`.
- Текстът се съкращава до 12 000 знака. Моделът може да прочете ограничено количество текст наведнъж и прекалено дългите текстове водят до грешка.

<a id="in-node"></a>

## Скриптът на Node

Запазете го като `Scripts/summarize.mjs`.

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

## Стартиране

Копирайте текст, преминете към Cove и докоснете Run или въведете в терминала:

```sh
python3 Scripts/summarize.py
```

Системата може да попита дали Cove има право да поставя съдържание от друго приложение. Докоснете „Разрешаване на поставянето“.

## Структурирани отговори

`ai.local.generate_object` (в Node `ai.local.generateObject`) връща данни във формат, зададен от JSON Schema. Така например можете да извлечете задачите от съобщение:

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

Отговорът винаги следва зададената структура. Полето `description` на всяко свойство насочва модела.

## Възможни проблеми

- `capability-unavailable` означава, че моделът е недостъпен. `ai.local.getStatus()` посочва причината.
- `needs-foreground` означава, че клипбордът и диалоговите прозорци изискват Cove да е на екрана. При стартиране от бутон на джаджа или бърза команда във фонов режим подайте текста като вход на бързата команда и изпратете обобщението като известие.
- `invalid-input` означава, че заявката и отговорът са прекалено дълги за модела или текстът е на неподдържан език. `status["languages"]` изброява поддържаните езици.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Следващи стъпки

- В папката `cove-sdk` с примери на Cove ще намерите `web_summary.mjs` (обобщава уеб страница или обяснява защо моделът не е наличен) и `clipboard.mjs` (привежда копирания текст в по-подреден вид).
- Преведете обобщението офлайн с [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Прочетете го на глас с `cove.speak(text=summary)`.
- За обобщаване на уеб страници вижте [Запазване на уеб страница като Markdown](save-web-page.md).
