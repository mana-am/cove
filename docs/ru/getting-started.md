# Начало работы

Ваш первый скрипт на Cove SDK займёт всего пару минут: он отправит уведомление и произнесёт приветствие вслух. Вам понадобится только Cove и ничего больше: модуль `cove` (часть Cove, с которой взаимодействуют ваши скрипты) уже встроен, так что устанавливать ничего не нужно.

## Python

Создайте файл `hello.py` в любой папке, открытой в Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Нажмите ▶ (Запуск) в правом верхнем углу редактора или введите `python3 hello.py` в терминале Cove. При первом запуске iOS спросит, можно ли Cove отправлять уведомления: нажмите «Разрешить». После этого появится уведомление, а устройство произнесёт «Hello from Cove».

В Python каждый вызов ждёт завершения операции и возвращает результат. В именах используется подчёркивание, а каждый параметр (значение, которое вы передаёте вызову) указывается по имени: `title="..."`.

### Cove Python и Linux Python

В Cove есть два окружения Python, и модуль `cove` работает в обоих:

- **Cove Python (`python3`, `pip`, кнопка ▶ Запуск, блокноты и Быстрые команды)**: Python 3.14, работающий нативно внутри приложения. Он запускается за миллисекунды, работает офлайн со встроенными NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` и `apple_fm_sdk`, а также позволяет устанавливать пакеты на чистом Python через `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` или `COVE_PYTHON_DISABLE=1`)**: полноценный Linux Python внутри терминального окружения Cove. Используйте его, когда пакету нужна нативная компиляция на C/Rust или системные библиотеки Linux, либо при работе с файлами за пределами папок Cove.

## JavaScript и TypeScript

Создайте файл `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Нажмите ▶ (Запуск) или введите `node hello.mjs` в терминале. В Node.js каждый вызов возвращает Promise: так в JavaScript обозначается, что ответ придёт чуть позже. Напишите `await` перед вызовом, чтобы дождаться результата. Параметры передаются одним объектом: `{ title: '...' }`. Расширение `.mjs` позволяет использовать `await` на верхнем уровне файла. В файле `.js` используйте `const { notify } = require('cove')` внутри функции `async`. Предпочитаете TypeScript? Назовите файл `hello.ts`: Cove запустит его без дополнительной настройки, а редактор знает типы каждого метода.

## Терминал

Любая программа в терминале Cove может использовать SDK с помощью `cove call`, поэтому он работает и из Bash, PHP, Ruby и программ Linux:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` принимает полное имя метода и его параметры в формате JSON (данные, записанные в виде текста, например `{"text":"Hi"}`) и выводит результат в формате JSON. Если результата нет (`null`, например после нажатия «Отменить»), команда ничего не выводит. `cove methods` выводит список всех методов и показывает, доступны ли они прямо сейчас.

## Задайте вопрос

Диалоговые окна работают так же. Этот скрипт спрашивает ваше имя и приветствует вас:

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

Если нажать «Отменить», вызов вернёт `None` в Python и `null` в Node.js. Это не ошибка.

## Если что-то пошло не так

Вызов, который не удалось выполнить, вызывает ошибку с кодом, объясняющим причину:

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

Самые частые коды: `permission-denied` (вы отклонили запрос разрешения; изменить это можно в Настройки › Приложения › Cove) и `needs-foreground` (метод отображает что-то на экране, поэтому приложение Cove должно быть открыто). Все коды с простыми объяснениями и решениями: [Если что-то пошло не так](troubleshooting.md).

## Готовые примеры

В Cove есть короткие примеры скриптов для каждой части SDK. Выберите **File › Open Examples** в Cove (или нажмите и удерживайте иконку Cove и выберите **Examples & Courses**), откройте папку `cove-sdk`, выберите файл и нажмите ▶. В разделе [Примеры](examples.md) перечислены все скрипты, что делает каждый из них и какие разрешения он может запросить.

- `hello_device.py`: все приведённые выше скрипты в одном файле — данные об устройстве, тактильный отклик, фраза вслух.
- `dialogs.py`: текстовые поля, списки, даты, предупреждения и баннеры.
- `notifications.py`: уведомление с кнопками, которое при нажатии снова запускает скрипт.
- `device_status.sh`: то же самое из Bash с помощью `cove call` и `jq`.

Каждый пример обрабатывает отсутствие функции на устройстве (например, у симулятора нет камеры) коротким сообщением, поэтому вы можете запустить их все.

## Что дальше

- Создайте виджет для экрана «Домой»: [Виджет воды](guides/water-widget.md).
- Получайте список событий на сегодня каждое утро: [Утренняя сводка](guides/morning-agenda.md).
- Запускайте скрипт из Быстрых команд или Siri: [Быстрые команды](guides/shortcuts.md).
- Обращайтесь к встроенной модели Apple с помощью собственного пакета Python от Apple — тем же кодом, что и на Mac: [Пакет Python от Apple (apple_fm_sdk)](apple-foundation-models.md).
- Поручите написание скриптов ИИ-помощнику: выполните **Cove SDK: Add Instructions for AI to This Project** из палитры команд или посмотрите раздел [Работа с ИИ-помощниками](ai-assistants.md).
- Открывайте эту документацию прямо из Cove: выполните **Cove SDK: Open Documentation** из палитры команд или меню Help. Документация откроется на сайте на вашем языке, а без интернета — встроенная английская версия.
- Список всех методов: [Справочник](reference/index.md).
