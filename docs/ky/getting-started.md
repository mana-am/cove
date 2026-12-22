# Ишти баштоо

Биринчи Cove SDK скриптиңизди жазууга бир нече мүнөт эле кетет: ал билдирме жөнөтүп, үн чыгарып саламдашат. Сизге Cove гана керек, башка эч нерсенин кажети жок: `cove` модулу (скрипттериңиз байланышкан Cove бөлүгү) ичине орнотулган, андыктан эч нерсе жүктөп орнотуунун кереги жок.

## Python

Cove ичинде ачык турган каалаган папкада `hello.py` деген файл түзүңүз:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Редактордун жогорку оң жагындагы ▶ (Иштетүү) баскычын басыңыз же Cove терминалына `python3 hello.py` деп жазыңыз. Биринчи жолу iOS сизден Cove билдирме жөнөтө алсынбы деп сурайт: Уруксат берүү баскычын басыңыз. Андан кийин билдирме пайда болуп, түзмөгүңүз "Hello from Cove" деп айтат.

Python'до ар бир чакыруу аягына чыкканга чейин күтүп, натыйжаны кайтарат. Аталыштарда астынкы сызык колдонулат, ал эми ар бир параметр (чакырууга берилүүчү маани) аты менен жазылат: `title="..."`.

### Cove Python жана Linux Python

Cove эки Python чөйрөсүн камтыйт жана `cove` модулу экөөндө тең иштейт:

- **Cove Python (`python3`, `pip`, ▶ Иштетүү баскычы, блокноттор жана Командалар)**: тиркеменин ичинде түздөн-түз иштеген Python 3.14. Ал миллисекундда ишке кирет, ичинде даяр NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` жана `apple_fm_sdk` менен оффлайн иштейт, ошондой эле `pip install` аркылуу таза Python пакеттерин орнотууга мүмкүндүк берет.
- **Linux Python (`python3-linux`, `pip-linux`, же `COVE_PYTHON_DISABLE=1`)**: Cove терминал чөйрөсүндөгү толук Linux Python. Пакетке нативдик C/Rust компиляциясы же Linux тутумдук китепканалары керек болгондо, же Cove папкаларынан тышкаркы файлдар менен иштегенде колдонуңуз.

## JavaScript жана TypeScript

`hello.mjs` деген файл түзүңүз:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (Иштетүү) баскычын басыңыз же терминалга `node hello.mjs` деп жазыңыз. Node'до ар бир чакыруу Promise кайтарат: бул JavaScript'те "жооп бир аздан кийин келет" дегенди билдирет. Аны күтүү үчүн чакыруунун алдына `await` жазыңыз. Параметрлер бир объект түрүндө берилет: `{ title: '...' }`. `.mjs` кеңейтүүсү файлдын жогорку деңгээлинде `await` колдонууга мүмкүндүк берет. `.js` файлында `async` функциясынын ичинде `const { notify } = require('cove')` колдонуңуз. TypeScript'ти жактырасызбы? Файлды `hello.ts` деп атаңыз: Cove аны ошол бойдон иштетет, ал эми редактор ар бир методдун түрлөрүн билет.

## Терминал

Cove терминалындагы каалаган программа `cove call` аркылуу SDK'ны колдоно алат, андыктан ал Bash, PHP, Ruby жана Linux программаларынан да иштейт:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` методдун толук аталышын жана анын параметрлерин JSON (мисалы, `{"text":"Hi"}` сыяктуу текст түрүндө жазылган маалымат) катары кабыл алып, натыйжаны JSON түрүндө чыгарат. Эгер натыйжа жок болсо (`null`, мисалы, Жокко чыгаруу басылганда), эч нерсе чыгарбайт. `cove methods` бардык методдордун тизмесин жана аларды азыр колдонууга болорун көрсөтөт.

## Суроо берүү

Диалогдор да ушундай эле иштейт. Бул скрипт атыңызды сурап, сиз менен учурашат:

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

Жокко чыгарууну басканыңызда, чакыруу Python'до `None`, ал эми Node'до `null` кайтарат. Бул ката эмес.

## Бир нерсе туура эмес кеткенде

Иштебей калган чакыруу эмне үчүн экенин көрсөткөн коду бар катаны чыгарат:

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

Эң көп кездешкен коддор: `permission-denied` (уруксаттан баш тарттыңыз; аны Жөндөөлөр › Тиркемелер › Cove бөлүмүнөн өзгөртүңүз) жана `needs-foreground` (метод экранда бир нерсе көрсөтөт, андыктан Cove ачык болушу керек). Ар бир код жөнөкөй сөз менен жана эмне кылуу керектиги тууралуу: [Бир нерсе туура эмес кеткенде](troubleshooting.md).

## Иштетүүгө даяр мисалдар

Cove SDK'нын ар бир бөлүгү үчүн кыска мисал скрипттер менен келет. Cove ичинде **File › Open Examples** тандаңыз (же Cove сөлөкөтүн басып туруп, **Examples & Courses** тандаңыз), `cove-sdk` папкасын ачып, файлды тандап ▶ басыңыз. [Мисалдар](examples.md) алардын баарын, ар бири эмне кыларын жана кандай уруксат сурашы мүмкүн экенин тизмелейт.

- `hello_device.py`: жогорудагы скрипттер бир файлда: түзмөк тууралуу маалымат, сезиле турган тийүү, үн чыгарып сүйлөө.
- `dialogs.py`: текст талаалары, тизмелер, даталар, эскертүүлөр жана баннерлер.
- `notifications.py`: басканда скриптти кайра иштетүүчү баскычтары бар билдирме.
- `device_status.sh`: ошол эле нерсе bash аркылуу, `cove call` жана `jq` менен.

Ар бир мисал түзмөктө жок функцияны (мисалы, симулятордо камера жок) кыска билдирүү менен иштетет, андыктан алардын баарын иштетип көрсөңүз болот.

## Кийинки кадамдар

- Башкы экран виджетин жасоо: [Суу виджети](guides/water-widget.md).
- Күн сайын эртең менен бүгүнкү окуяларды алуу: [Эртең мененки күн тартиби](guides/morning-agenda.md).
- Скриптти Командалар же Siri аркылуу иштетүү: [Командалар](guides/shortcuts.md).
- Apple'дын өзүнүн Python пакети аркылуу түзмөктөгү модели менен сүйлөшүү, Mac'тагыдай эле код: [Apple'дын Python пакети (apple_fm_sdk)](apple-foundation-models.md).
- ЖИ жардамчысына сиз үчүн скрипт жаздыруу: Буйруктар палитрасынан **Cove SDK: Add Instructions for AI to This Project** иштетиңиз же [ЖИ жардамчылары менен колдонуу](ai-assistants.md) бөлүмүн караңыз.
- Бул документтерди Cove ичинен ачуу: Буйруктар палитрасынан же Жардам менюсунан **Cove SDK: Open Documentation** иштетиңиз. Ал аларды веб-сайтта сиздин тилиңизде, же оффлайн болсоңуз Cove ичиндеги англисче нускасын ачат.
- Бардык методдорду көрүү: [Маалымдама](reference/index.md).
