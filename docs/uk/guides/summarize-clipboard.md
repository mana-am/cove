# Як підсумувати текст із буфера обміну моделлю на пристрої

`ai.local.generate` відповідає на запит за допомогою моделі Apple на пристрої. Скрипт може прочитати скопійований текст, підсумувати його й записати підсумок у буфер обміну. Усе це відбувається на пристрої, без інтернету.

## Що ви створите

Скопіюйте статтю або довге повідомлення й запустіть скрипт. У діалоговому вікні з’явиться підсумок із трьох речень. Торкніться «Copy», щоб замінити вміст буфера обміну підсумком.

## Що знадобиться

- iOS або iPadOS 26 чи новіша версія та пристрій із підтримкою Apple Intelligence. Увімкніть Apple Intelligence у Параметрах.
- Cove має бути на екрані, щоб скрипт міг прочитати буфер обміну й показати діалогове вікно.
- Інтернет і ключ API не потрібні. Дані залишаються на пристрої.

Ця невелика модель добре підсумовує й перефразовує текст, а також виокремлює з нього деталі. Її знання фактів обмежені.

## Як перевірити доступність моделі

```python
import cove

print(cove.ai.local.get_status())
```

Якщо модель доступна, `available` має значення true. Інакше в `reason` буде причина — `os` (версія системи старіша за 26) або `device`. Поле `detail` уточнює причину, наприклад `appleIntelligenceNotEnabled` або `modelNotReady` (модель іще викачується). Поле `message` містить речення, яке можна показати користувачеві.

<a id="in-python"></a>

## Скрипт на Python

Збережіть його як `Scripts/summarize.py`.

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

- `cove.paste()` і `cove.copy()` — короткі назви для `cove.data.clipboard.read()` і `cove.data.clipboard.write()`.
- `ui.alert` повертає індекс натиснутої кнопки. Індекс 0 відповідає кнопці «Copy». Якщо вікно закрили без вибору, метод повертає `None`.
- Скрипт бере перші 12 000 символів. Модель може прочитати лише обмежений обсяг тексту за раз, тому надто довгі запити завершуються помилкою.

<a id="in-node"></a>

## Скрипт для Node

Збережіть його як `Scripts/summarize.mjs`.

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

## Як запустити скрипт

Скопіюйте текст, перейдіть у Cove й торкніться «Запустити» або введіть у терміналі таку команду:

```sh
python3 Scripts/summarize.py
```

Система може запитати, чи дозволити Cove вставлення з іншої програми. Торкніться «Дозволити вставлення».

## Структуровані відповіді

`ai.local.generate_object` (у Node — `ai.local.generateObject`) повертає дані за заданою JSON Schema. Так можна, наприклад, отримати список завдань із повідомлення:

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

Відповідь завжди відповідає схемі. Поле `description` кожної властивості підказує моделі, що саме потрібно.

## Можливі проблеми

- `capability-unavailable` — модель недоступна за поточних умов. Причину показує `ai.local.getStatus()`.
- `needs-foreground` — для доступу до буфера обміну й показу діалогових вікон Cove має бути на екрані. Цей скрипт не можна запустити кнопкою віджета чи фоновою швидкою командою. Передайте текст як вхідні дані швидкої команди й надішліть підсумок сповіщенням.
- `invalid-input` — запит і відповідь надто довгі для моделі або мова тексту не підтримується. Підтримувані мови перелічено в `status["languages"]`.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Що далі

- У папці `cove-sdk` серед прикладів Cove є готові скрипти `web_summary.mjs` (підсумовує вебсторінку або пояснює, чому модель недоступна) і `clipboard.mjs` (упорядковує скопійований текст).
- Перекладіть підсумок офлайн за допомогою [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Озвучте підсумок за допомогою `cove.speak(text=summary)`.
- Підсумовуйте вебсторінки за посібником [Як зберегти вебсторінку у форматі Markdown](save-web-page.md).
