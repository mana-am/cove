# Краткий пересказ текста из буфера обмена с помощью локальной модели

`ai.local.generate` отвечает на запрос с помощью локальной модели Apple. Скрипт может прочитать скопированный текст, кратко пересказать его и записать результат в буфер обмена. Всё происходит на устройстве и без подключения к интернету.

## Что получится

Скопируйте статью или длинное сообщение и запустите скрипт. В диалоговом окне появится краткий пересказ в трёх предложениях. Нажмите «Copy», чтобы заменить им содержимое буфера обмена.

## Что понадобится

- iOS или iPadOS 26 или новее, устройство с поддержкой Apple Intelligence и включённая в настройках функция Apple Intelligence.
- Cove должен быть открыт на экране для чтения буфера обмена и показа диалогового окна.
- Интернет и ключ API не нужны. Данные остаются на устройстве.

Модель небольшая. Она хорошо справляется с пересказом, переформулированием и извлечением деталей из текста. Вопросы, требующие знаний за пределами текста, даются ей хуже.

## Как проверить доступность модели

```python
import cove

print(cove.ai.local.get_status())
```

Если модель доступна, `available` имеет значение true. Иначе `reason` указывает причину: `os` (версия системы ниже 26) или `device`. В `detail` есть подробности, например `appleIntelligenceNotEnabled` или `modelNotReady` (модель ещё загружается). Поле `message` содержит готовый текст для показа пользователю.

<a id="in-python"></a>

## Скрипт на Python

Сохраните его как `Scripts/summarize.py`.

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

- `cove.paste()` и `cove.copy()` — сокращённые имена для `cove.data.clipboard.read()` и `cove.data.clipboard.write()`.
- `ui.alert` возвращает индекс нажатой кнопки. Индекс 0 соответствует «Copy». Если закрыть окно без выбора, метод вернёт `None`.
- Текст обрезается до 12 000 символов. Модель может обработать за раз ограниченный объём текста, поэтому слишком длинный текст вызовет ошибку.

<a id="in-node"></a>

## Скрипт на Node

Сохраните его как `Scripts/summarize.mjs`.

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

## Как запустить

Скопируйте текст, переключитесь в Cove и нажмите «Запустить» или введите в терминале:

```sh
python3 Scripts/summarize.py
```

Система может спросить, разрешено ли Cove вставлять данные из другого приложения. Нажмите «Разрешить вставку».

## Структурированные ответы

`ai.local.generate_object` (в Node — `ai.local.generateObject`) возвращает данные по схеме JSON Schema. Так можно, например, извлечь список задач из сообщения:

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

Ответ всегда соответствует заданной структуре. Поле `description` каждого свойства подсказывает модели, чем его заполнить.

## Возможные проблемы

- `capability-unavailable` — модель недоступна. Причину покажет `ai.local.getStatus()`.
- `needs-foreground` — для буфера обмена и диалогов нужен открытый Cove. Скрипт в таком виде не запустится по кнопке виджета или из фоновой быстрой команды. Передайте текст во входных данных команды и отправьте пересказ уведомлением.
- `invalid-input` — запрос и ответ слишком длинные для модели или язык текста не поддерживается. Список поддерживаемых языков есть в `status["languages"]`.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Что дальше

- Готовые скрипты из папки `cove-sdk` в примерах Cove: `web_summary.mjs` кратко пересказывает веб-страницу или объясняет, почему модель недоступна, а `clipboard.mjs` приводит скопированный текст в порядок.
- Переведите пересказ без подключения к интернету с помощью [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Озвучьте результат через `cove.speak(text=summary)`.
- Чтобы кратко пересказывать веб-страницы, см. [Как сохранить веб-страницу в Markdown](save-web-page.md).
