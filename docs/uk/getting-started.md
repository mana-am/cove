# Початок роботи

Ваш перший скрипт Cove SDK забере лише кілька хвилин: він надішле сповіщення та привітається вголос. Вам потрібен лише Cove і нічого більше: модуль `cove` (частина Cove, з якою взаємодіють ваші скрипти) вже вбудований, тож нічого не потрібно встановлювати.

## Python

Створіть файл `hello.py` у будь-якій папці, відкритій у Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Натисніть ▶ (Запустити) у верхньому правому куті редактора або введіть `python3 hello.py` у терміналі Cove. Першого разу iOS запитає, чи може Cove надсилати сповіщення: натисніть «Дозволити». Після цього з’явиться сповіщення, а ваш пристрій вимовить «Hello from Cove».

У Python кожен виклик чекає на завершення і повертає результат. Назви використовують підкреслення, а кожен параметр (значення, яке ви передаєте у виклик) є іменованим: `title="..."`.

### Cove Python та Linux Python

Cove містить два середовища Python, і модуль `cove` працює в обох:

- **Cove Python (`python3`, `pip`, кнопка ▶ «Запустити», блокноти та Команди)**: Python 3.14, що працює нативно всередині застосунку. Він запускається за мілісекунди, працює офлайн із уже вбудованими NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` та `apple_fm_sdk`, і дозволяє встановлювати чисті Python-пакети через `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` або `COVE_PYTHON_DISABLE=1`)**: повноцінний Linux Python усередині термінального середовища Cove. Використовуйте його, коли пакет потребує нативної компіляції C/Rust або системних бібліотек Linux, або під час роботи з файлами за межами папок Cove.

## JavaScript та TypeScript

Створіть файл `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Натисніть ▶ (Запустити) або введіть `node hello.mjs` у терміналі. У Node кожен виклик повертає Promise: так у JavaScript позначається «відповідь надійде трохи пізніше». Напишіть `await` перед викликом, щоб дочекатися її. Параметри передаються одним об’єктом, `{ title: '...' }`. Розширення `.mjs` дозволяє використовувати `await` на верхньому рівні файлу. У файлі `.js` використовуйте `const { notify } = require('cove')` усередині функції `async`. Надаєте перевагу TypeScript? Назвіть файл `hello.ts`: Cove запустить його як є, а редактор знатиме типи кожного методу.

## Термінал

Будь-яка програма в терміналі Cove може використовувати SDK через `cove call`, тож це працює також із Bash, PHP, Ruby та програм Linux:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` приймає повну назву методу та його параметри у форматі JSON (дані, записані як текст, наприклад `{"text":"Hi"}`) і виводить результат у форматі JSON. Коли результату немає (`null`, наприклад після натискання «Скасувати»), команда нічого не виводить. `cove methods` показує список усіх методів і чи можна їх використати просто зараз.

## Поставте запитання

Діалогові вікна працюють так само. Цей скрипт запитує ваше ім’я та вітає вас:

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

Коли ви натискаєте «Скасувати», виклик повертає `None` у Python і `null` у Node. Це не є помилкою.

## Коли щось іде не так

Виклик, який не спрацював, викликає помилку з кодом, що пояснює причину:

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

Найпоширеніші коди: `permission-denied` (ви відмовили в наданні дозволу; змініть це в Параметрах › Програми › Cove) та `needs-foreground` (метод показує щось на екрані, тому Cove має бути відкритим). Усі коди простими словами та з інструкціями, що робити: [Коли щось іде не так](troubleshooting.md).

## Готові до запуску приклади

Cove постачається з короткими прикладами скриптів для кожної частини SDK. Виберіть **Файл › Відкрити приклади** у Cove (або натисніть і утримуйте іконку Cove та виберіть **Приклади та курси**), відкрийте папку `cove-sdk`, відкрийте файл і натисніть ▶. У розділі [Приклади](examples.md) перелічено їх усі — із описом того, що робить кожен із них і який дозвіл може знадобитися.

- `hello_device.py`: усі наведені вище скрипти в одному файлі: інформація про пристрій, тактильний відгук і фраза вголос.
- `dialogs.py`: текстові поля, списки, дати, сповіщення та банери.
- `notifications.py`: сповіщення з кнопками, яке знову запускає скрипт після натискання.
- `device_status.sh`: те саме з bash, за допомогою `cove call` та `jq`.

Кожен приклад обробляє відсутність функції на пристрої (наприклад, у симуляторі немає камери) коротким повідомленням, тож ви можете запустити їх усі.

## Наступні кроки

- Створіть віджет для початкового екрана: [Віджет води](guides/water-widget.md).
- Отримуйте події на сьогодні щоранку: [Ранковий розклад](guides/morning-agenda.md).
- Запускайте скрипт через Команди або Siri: [Команди](guides/shortcuts.md).
- Спілкуйтеся з локальною моделлю Apple за допомогою власного Python-пакета Apple — той самий код, що й на Mac: [Python-пакет Apple (apple_fm_sdk)](apple-foundation-models.md).
- Дозвольте ШІ-асистенту писати скрипти для вас: запустіть **Cove SDK: Add Instructions for AI to This Project** із палітри команд або перегляньте [Використання з ШІ-асистентами](ai-assistants.md).
- Відкрийте цю документацію з Cove: запустіть **Cove SDK: Open Documentation** із палітри команд або меню «Довідка». Вона відкриється на вебсайті вашою мовою або у вигляді англійської копії, вбудованої в Cove, коли ви офлайн.
- Перегляньте кожен метод: [Довідник](reference/index.md).
