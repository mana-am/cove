# Бастау

Алғашқы Cove SDK скриптіңіз бірнеше минутта дайын болады: ол хабарландыру жіберіп, дауыстап сәлем айтады. Сізге Cove-тан басқа ештеңе керек емес: `cove` модулі (скриптіңіз байланысатын Cove бөлігі) кіріктірілген, сондықтан ештеңе орнатудың қажеті жоқ.

## Python

Cove-та ашық тұрған кез келген бумада `hello.py` файлын жасаңыз:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Өңдегіштің жоғарғы оң жағындағы ▶ (Іске қосу) түймесін басыңыз немесе Cove терминалында `python3 hello.py` деп теріңіз. Бірінші рет iOS Cove-қа хабарландыру жіберуге рұқсат беру-бермеуді сұрайды: «Рұқсат ету» түймесін түртіңіз. Содан кейін хабарландыру пайда болады, ал құрылғыңыз «Hello from Cove» деп айтады.

Python-да әр шақыру аяқталғанша күтіп, нәтижені қайтарады. Атауларда астыңғы сызық қолданылады, ал әр параметр (шақыруға берілетін мән) атауымен беріледі: `title="..."`.

### Cove Python және Linux Python

Cove құрамында екі Python ортасы бар, және `cove` модулі екеуінде де жұмыс істейді:

- **Cove Python (`python3`, `pip`, ▶ Іске қосу түймесі, блокноттар және Пәрмендер)**: қолданба ішінде тікелей жұмыс істейтін Python 3.14. Ол миллисекундта іске қосылады, NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` және `apple_fm_sdk` кіріктірілген күйде офлайн жұмыс істейді және `pip install` арқылы таза Python бумаларын орнатуға мүмкіндік береді.
- **Linux Python (`python3-linux`, `pip-linux` немесе `COVE_PYTHON_DISABLE=1`)**: Cove терминал ортасындағы толық Linux Python. Бумаға нативті C/Rust компиляциясы немесе Linux жүйелік кітапханалары қажет болғанда, не Cove бумаларынан тыс файлдармен жұмыс істегенде қолданыңыз.

## JavaScript және TypeScript

`hello.mjs` файлын жасаңыз:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (Іске қосу) түймесін басыңыз немесе терминалда `node hello.mjs` деп теріңіз. Node-та әр шақыру Promise қайтарады: бұл JavaScript-те «жауап сәл кейінірек келеді» дегенді білдіреді. Нәтижені күту үшін шақырудың алдына `await` жазыңыз. Параметрлер бір нысан ретінде беріледі: `{ title: '...' }`. `.mjs` кеңейтімі `await` сөзін файлдың жоғарғы деңгейінде қолдануға мүмкіндік береді. `.js` файлында `async` функциясының ішінде `const { notify } = require('cove')` қолданыңыз. TypeScript-ті қалайсыз ба? Файлды `hello.ts` деп атаңыз: Cove оны сол күйінде іске қосады, ал өңдегіш әр әдістің типтерін біледі.

## Терминал

Cove терминалындағы кез келген бағдарлама `cove call` арқылы SDK-ны пайдалана алады, сондықтан ол Bash, PHP, Ruby және Linux бағдарламаларында да жұмыс істейді:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` әдістің толық атауын және оның параметрлерін JSON түрінде (мәтін ретінде жазылған деректер, мысалы, `{"text":"Hi"}`) қабылдап, нәтижені JSON түрінде басып шығарады. Нәтиже болмаған кезде (`null`, мысалы, Бас тарту түймесін басқаннан кейін) ештеңе басып шығармайды. `cove methods` барлық әдістерді және олардың дәл қазір қолжетімді екенін көрсетеді.

## Сұрақ қою

Диалогтік терезелер де дәл солай жұмыс істейді. Бұл скрипт сіздің атыңызды сұрап, амандасады:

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

Бас тарту түймесін түрткенде, шақыру Python-да `None`, ал Node-та `null` қайтарады. Бұл қате емес.

## Бірдеңе дұрыс болмағанда

Орындалмаған шақыру себебін көрсететін коды бар қате шығарады:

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

Ең жиі кездесетін кодтар: `permission-denied` (рұқсаттан бас тарттыңыз; оны «Реттеулер» › «Қолданбалар» › «Cove» бөлімінде өзгертіңіз) және `needs-foreground` (әдіс экранда бірдеңе көрсетеді, сондықтан Cove ашық болуы керек). Барлық кодтар, қарапайым түсіндірмесі және не істеу керектігі: [Бірдеңе дұрыс болмағанда](troubleshooting.md).

## Іске қосуға дайын мысалдар

Cove SDK-ның әр бөлігіне арналған қысқа мысал скрипттермен бірге келеді. Cove-та **Файл › Мысалдарды ашу** тармағын таңдаңыз (немесе Cove белгішесін басып тұрып, **Мысалдар мен курстар** тармағын таңдаңыз), `cove-sdk` бумасын ашып, файлды таңдаңыз да ▶ түймесін басыңыз. [Мысалдар](examples.md) бетінде олардың барлығы, әрқайсысы не істейтіні және қандай рұқсат сұрауы мүмкін екені тізімделген.

- `hello_device.py`: жоғарыдағы скрипттер бір файлда: құрылғы ақпараты, сезілетін діріл, дауыстап айтылатын сөйлем.
- `dialogs.py`: мәтін өрістері, тізімдер, күндер, ескертулер және баннерлер.
- `notifications.py`: түрткен кезде скриптті қайта іске қосатын түймелері бар хабарландыру.
- `device_status.sh`: дәл соны bash арқылы `cove call` және `jq` көмегімен орындау.

Әр мысал құрылғыда жоқ мүмкіндікті (мысалы, симуляторда камера жоқ) қысқа хабарламамен өңдейді, сондықтан олардың бәрін іске қоса аласыз.

## Келесі қадамдар

- Басты экран виджетін жасау: [Су виджеті](guides/water-widget.md).
- Күн сайын таңертең бүгінгі оқиғаларды алу: [Таңғы күн тәртібі](guides/morning-agenda.md).
- Скриптті Пәрмендер немесе Siri арқылы іске қосу: [Пәрмендер](guides/shortcuts.md).
- Apple-дың өз Python бумасы арқылы құрылғыдағы Apple моделімен сөйлесу (Mac-тағыдай код): [Apple-дың Python бумасы (apple_fm_sdk)](apple-foundation-models.md).
- ЖИ көмекшісіне скрипт жаздыру: пәрмендер палитрасынан **Cove SDK: Add Instructions for AI to This Project** пәрменін іске қосыңыз немесе [ЖИ көмекшілерімен пайдалану](ai-assistants.md) бөлімін қараңыз.
- Осы құжаттаманы Cove-тан ашу: пәрмендер палитрасынан немесе Анықтама мәзірінен **Cove SDK: Open Documentation** пәрменін іске қосыңыз. Ол веб-сайтта сіздің тіліңізде ашылады, ал офлайн кезде Cove ішіне кіріктірілген ағылшынша нұсқасы ашылады.
- Барлық әдістерді көру: [Анықтамалық](reference/index.md).
