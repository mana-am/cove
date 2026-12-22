# Първи стъпки

Първият ви скрипт с Cove SDK отнема само няколко минути: изпраща известие и казва „здравей“ на глас. Нужен ви е единствено Cove и нищо друго: модулът `cove` (частта от Cove, с която общуват вашите скриптове) е вграден, така че няма нищо за инсталиране.

## Python

Създайте файл с име `hello.py` в която и да е папка, отворена в Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Натиснете ▶ (Run) горе вдясно на редактора или въведете `python3 hello.py` в терминала на Cove. Първия път iOS ще ви попита дали Cove може да изпраща известия: докоснете „Разреши“. След това известието ще се появи и устройството ви ще произнесе „Hello from Cove“.

В Python всяко извикване изчаква да завърши и връща резултата. Имената използват долни черти, а всеки параметър (стойност, която подавате на извикването) е именуван: `title="..."`.

### Cove Python и Linux Python

Cove включва две Python среди и модулът `cove` работи и в двете:

- **Cove Python (`python3`, `pip`, бутонът ▶ Run, бележниците и Бързи команди)**: Python 3.14, който работи директно в приложението. Стартира за милисекунди, работи офлайн с предварително вградени NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` и `apple_fm_sdk`, и ви позволява да инсталирате пакети на чист Python с `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` или `COVE_PYTHON_DISABLE=1`)**: пълноценният Linux Python в терминалната среда на Cove. Използвайте го, когато даден пакет изисква нативна C/Rust компилация или Linux системни библиотеки, или когато работите с файлове извън папките на Cove.

## JavaScript и TypeScript

Създайте файл с име `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Натиснете ▶ (Run) или въведете `node hello.mjs` в терминала. В Node всяко извикване връща Promise: начинът на JavaScript да каже „отговорът идва след малко“. Напишете `await` пред извикването, за да го изчакате. Параметрите са един обект, `{ title: '...' }`. Разширението `.mjs` ви позволява да използвате `await` на най-горното ниво на файла. В `.js` файл използвайте `const { notify } = require('cove')` вътре в `async` функция. Предпочитате TypeScript? Кръстете файла `hello.ts`: Cove го изпълнява директно, а редакторът познава типовете на всеки метод.

## Терминалът

Всяка програма в терминала на Cove може да използва SDK чрез `cove call`, така че работи и от Bash, PHP, Ruby и Linux програми:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` приема пълното име на метода и параметрите му като JSON (данни, записани като текст, например `{"text":"Hi"}`) и отпечатва резултата като JSON. Когато няма резултат (`null`, например след „Отказ“), не отпечатва нищо. `cove methods` изброява всички методи и показва дали могат да се използват в момента.

## Задайте въпрос

Диалозите работят по същия начин. Този скрипт пита за името ви и ви поздравява:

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

Когато докоснете „Отказ“, извикването връща `None` в Python и `null` в Node. Това не е грешка.

## Когато нещо се обърка

Извикване, което не успее, хвърля грешка с код, който обяснява причината:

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

Най-честите кодове: `permission-denied` (отказали сте разрешение; променете го в Настройки › Приложения › Cove) и `needs-foreground` (методът показва нещо на екрана, така че Cove трябва да е отворен). Всеки код, обяснен на прост език и с инструкции какво да направите: [Когато нещо се обърка](troubleshooting.md).

## Готови за изпълнение примери

Cove идва с кратки примерни скриптове за всяка част от SDK. Изберете **File › Open Examples** в Cove (или докоснете и задръжте иконата на Cove и изберете **Examples & Courses**), отворете папката `cove-sdk`, отворете файл и натиснете ▶. [Примери](examples.md) изброява всички тях, какво прави всеки и какви разрешения може да поиска.

- `hello_device.py`: горните скриптове в един файл: информация за устройството, докосване, което усещате, изречение на глас.
- `dialogs.py`: текстови полета, списъци, дати, предупреждения и банери.
- `notifications.py`: известие с бутони, което стартира скрипта отново при докосване.
- `device_status.sh`: същото от bash, с `cove call` и `jq`.

Всеки пример обработва функция, която устройството не поддържа (симулаторът няма камера), с кратко съобщение, така че можете да ги изпълните всички.

## Следващи стъпки

- Създайте уиджет за началния екран: [Уиджет за вода](guides/water-widget.md).
- Получавайте днешните събития всяка сутрин: [Сутрешна програма](guides/morning-agenda.md).
- Стартирайте скрипт от Бързи команди или Siri: [Бързи команди](guides/shortcuts.md).
- Общувайте с локалния модел на Apple със собствения Python пакет на Apple, със същия код като на Mac: [Python пакетът на Apple (apple_fm_sdk)](apple-foundation-models.md).
- Оставете AI асистент да пише скриптове вместо вас: изпълнете **Cove SDK: Add Instructions for AI to This Project** от палитрата с команди или вижте [Работа с AI асистенти](ai-assistants.md).
- Отворете тази документация от Cove: изпълнете **Cove SDK: Open Documentation** от палитрата с команди или менюто Help. Тя се отваря на уебсайта на вашия език или от английското копие, вградено в Cove, когато сте офлайн.
- Вижте всеки метод: [Справочник](reference/index.md).
