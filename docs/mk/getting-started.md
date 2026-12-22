# Започнување

Вашата прва Cove SDK скрипта се прави за неколку минути: таа испраќа известување и гласно ве поздравува. Ви треба само Cove и ништо друго: модулот `cove` (делот од Cove со кој комуницираат вашите скрипти) е вграден, па нема ништо за инсталирање.

## Python

Направете датотека со име `hello.py` во која било папка отворена во Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Притиснете ▶ (Run) во горниот десен агол на уредувачот или напишете `python3 hello.py` во терминалот на Cove. Првиот пат, iOS ќе праша дали Cove смее да испраќа известувања: допрете Дозволи. Потоа се појавува известувањето и вашиот уред изговара „Hello from Cove“.

Во Python секој повик чека додека не заврши и го враќа резултатот. Имињата користат долни црти, а секој параметар (вредност што му ја давате на повикот) е именуван: `title="..."`.

### Cove Python и Linux Python

Cove вклучува две Python средини, а модулот `cove` работи во двете:

- **Cove Python (`python3`, `pip`, копчето ▶ Run, бележници и Shortcuts)**: Python 3.14 што работи директно во апликацијата. Се стартува за милисекунди, работи офлајн со веќе вградени NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` и `apple_fm_sdk`, и ви овозможува да инсталирате чисто Python пакети со `pip install`.
- **Linux Python (`python3-linux`, `pip-linux`, или `COVE_PYTHON_DISABLE=1`)**: целосниот Linux Python во терминалната средина на Cove. Користете го кога на некој пакет му треба изворна C/Rust компилација или системски библиотеки на Linux, или кога работите со датотеки надвор од папките на Cove.

## JavaScript и TypeScript

Направете датотека со име `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Притиснете ▶ (Run) или напишете `node hello.mjs` во терминалот. Во Node секој повик враќа Promise: начинот на JavaScript да каже „одговорот пристигнува малку подоцна“. Напишете `await` пред повикот за да го почекате. Параметрите се еден објект, `{ title: '...' }`. Наставката `.mjs` ви овозможува да користите `await` на самиот почеток од датотеката. Во датотека `.js`, користете `const { notify } = require('cove')` внатре во `async` функција. Претпочитате TypeScript? Именувајте ја датотеката `hello.ts`: Cove ја извршува таква каква што е, а уредувачот ги знае типовите на секој метод.

## Терминалот

Секоја програма во терминалот на Cove може да го користи SDK-то со `cove call`, па затоа работи и од Bash, PHP, Ruby и Linux програми:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` го зема целосното име на методот и неговите параметри како JSON (податоци запишани како текст, на пример `{"text":"Hi"}`), и го печати резултатот како JSON. Кога нема резултат (`null`, на пример по Откажи), не печати ништо. `cove methods` ги наведува сите методи и дали можат да се користат во моментот.

## Поставете прашање

Дијалозите работат на истиот начин. Оваа скрипта ве прашува за вашето име и ве поздравува:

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

Кога ќе допрете Откажи, повикот враќа `None` во Python и `null` во Node. Тоа не е грешка.

## Кога нешто ќе тргне наопаку

Повик што не успева фрла грешка со код што објаснува зошто:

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

Најчестите кодови: `permission-denied` (сте одбиле дозвола; променете го тоа во Поставки › Апликации › Cove) и `needs-foreground` (методот прикажува нешто на екранот, па Cove мора да биде отворен). Секој код, со едноставни зборови и што да направите: [Кога нешто ќе тргне наопаку](troubleshooting.md).

## Примери подготвени за извршување

Cove доаѓа со кратки пример-скрипти за секој дел од SDK-то. Изберете **File › Open Examples** во Cove (или допрете и задржете ја иконата на Cove и изберете **Examples & Courses**), отворете ја папката `cove-sdk`, отворете датотека и притиснете ▶. [Примери](examples.md) ги наведува сите, со тоа што прави секој од нив и каква дозвола може да побара.

- `hello_device.py`: горните скрипти во една датотека: информации за уредот, допир што можете да го почувствувате, гласно изговорена реченица.
- `dialogs.py`: текстуални полиња, листи, датуми, предупредувања и банери.
- `notifications.py`: известување со копчиња што повторно ја извршува скриптата кога ќе го допрете.
- `device_status.sh`: истото од bash, со `cove call` и `jq`.

Секој пример се справува со функција што уредот ја нема (симулаторот нема камера) со кратка порака, па можете да ги извршите сите.

## Следни чекори

- Направете виџет за почетниот екран: [Виџет за вода](guides/water-widget.md).
- Добивајте ги денешните настани секое утро: [Утринска агенда](guides/morning-agenda.md).
- Извршете скрипта од Shortcuts или Siri: [Shortcuts](guides/shortcuts.md).
- Разговарајте со моделот на Apple на самиот уред со сопствениот Python пакет на Apple, истиот код како на Mac: [Python пакетот на Apple (apple_fm_sdk)](apple-foundation-models.md).
- Дозволете AI асистент да пишува скрипти за вас: извршете **Cove SDK: Add Instructions for AI to This Project** од палетата со команди или погледнете [Користење со AI асистенти](ai-assistants.md).
- Отворете ја оваа документација од Cove: извршете **Cove SDK: Open Documentation** од палетата со команди или од менито Help. Таа се отвора на веб-страницата на вашиот јазик или англиската копија вградена во Cove кога сте офлајн.
- Погледнете го секој метод: [Референца](reference/index.md).
