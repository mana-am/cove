# Почетак рада

Ваша прва Cove SDK скрипта траје свега неколико минута: шаље обавештење и изговара поздрав наглас. Потребан вам је само Cove и ништа више: модул `cove` (део Cove-а са којим ваше скрипте комуницирају) је уграђен, тако да нема ничега за инсталацију.

## Python

Направите датотеку под називом `hello.py` у било којој фасцикли коју сте отворили у Cove-у:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Притисните ▶ (Покрени) у горњем десном углу уређивача или унесите `python3 hello.py` у Cove-овом терминалу. Први пут ће вас iOS питати да ли Cove сме да шаље обавештења: додирните Дозволи. Након тога ће се појавити обавештење, а ваш уређај ће изговорити „Hello from Cove“.

У Python-у сваки позив чека док се не заврши и враћа резултат. Имена користе доње црте, а сваки параметар (вредност коју дајете позиву) је именован: `title="..."`.

### Cove Python и Linux Python

Cove укључује два Python окружења, и модул `cove` ради у оба:

- **Cove Python (`python3`, `pip`, дугме ▶ Покрени, бележнице и Пречице)**: Python 3.14 који се извршава нативно унутар апликације. Покреће се за неколико милисекунди, ради ван мреже са уграђеним пакетима NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` и `apple_fm_sdk`, и омогућава вам да инсталирате чисте Python пакете помоћу `pip install`.
- **Linux Python (`python3-linux`, `pip-linux`, или `COVE_PYTHON_DISABLE=1`)**: потпуни Linux Python унутар Cove-овог терминалног окружења. Користите га када пакет захтева нативну C/Rust компајлацију или Linux системске библиотеке, или када радите са датотекама ван Cove-ових фасцикли.

## JavaScript и TypeScript

Направите датотеку под називом `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Притисните ▶ (Покрени) или унесите `node hello.mjs` у терминалу. У Node-у сваки позив враћа Promise: то је JavaScript-ов начин да каже „одговор стиже мало касније“. Напишите `await` испред позива да бисте сачекали одговор. Параметри су један објекат, `{ title: '...' }`. Наставак `.mjs` вам омогућава да користите `await` на врху датотеке. У `.js` датотеци користите `const { notify } = require('cove')` унутар `async` функције. Више волите TypeScript? Назовите датотеку `hello.ts`: Cove је покреће такву каква јесте, а уређивач зна типове сваке методе.

## Терминал

Било који програм у Cove-овом терминалу може да користи SDK помоћу `cove call`, тако да ради и из Bash-а, PHP-а, Ruby-ја и Linux програма:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` узима пуно име методе и њене параметре као JSON (податке записане као текст, као што је `{"text":"Hi"}`), и исписује резултат као JSON. Када нема резултата (`null`, на пример након Откажи), не исписује ништа. `cove methods` наводи сваку методу и да ли се може користити у том тренутку.

## Поставите питање

Дијалози раде на исти начин. Ова скрипта тражи ваше име и поздравља вас:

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

Када додирнете Откажи, позив враћа `None` у Python-у и `null` у Node-у. То није грешка.

## Када нешто пође по злу

Позив који не успе подиже грешку са кодом који објашњава зашто:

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

Најчешћи кодови: `permission-denied` (одбили сте дозволу; промените је у Подешавања › Апликације › Cove) и `needs-foreground` (метода приказује нешто на екрану, па Cove мора бити отворен). Сваки код, једноставним речима и са упутством шта да урадите: [Када нешто пође по злу](troubleshooting.md).

## Примери спремни за покретање

Cove долази са кратким примерима скрипти за сваки део SDK-а. Изаберите **Датотека › Отвори примере** у Cove-у (или додирните и задржите иконицу Cove-а и изаберите **Примери и курсеви**), отворите фасциклу `cove-sdk`, отворите датотеку и притисните ▶. [Примери](examples.md) их све наводе, са објашњењем шта сваки ради и коју дозволу може да затражи.

- `hello_device.py`: горње скрипте у једној датотеци: информације о уређају, додир који можете да осетите, реченица наглас.
- `dialogs.py`: текстуална поља, листе, датуми, упозорења и банери.
- `notifications.py`: обавештење са дугмадима које поново покреће скрипту када га додирнете.
- `device_status.sh`: исто то из bash-а, са `cove call` и `jq`.

Сваки пример обрађује функцију коју уређај нема (симулатор нема камеру) кратком поруком, тако да можете да их покренете све.

## Следећи кораци

- Направите виџет за почетни екран: [Виџет за воду](guides/water-widget.md).
- Преузмите данашње догађаје сваког јутра: [Јутарњи распоред](guides/morning-agenda.md).
- Покрените скрипту из Пречица или преко Siri: [Пречице](guides/shortcuts.md).
- Разговарајте са Apple-овим моделом на уређају помоћу Apple-овог сопственог Python пакета, истим кодом као на Mac-у: [Apple-ов Python пакет (apple_fm_sdk)](apple-foundation-models.md).
- Нека AI асистент пише скрипте за вас: покрените **Cove SDK: Add Instructions for AI to This Project** из палете команди или погледајте [Коришћење са AI асистентима](ai-assistants.md).
- Отворите ову документацију из Cove-а: покрените **Cove SDK: Open Documentation** из палете команди или менија Помоћ. Отвара је на веб-сајту на вашем језику или уграђену енглеску копију у Cove-у када сте ван мреже.
- Погледајте сваку методу: [Референца](reference/index.md).
