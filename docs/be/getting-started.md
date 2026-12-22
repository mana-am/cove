# Пачатак працы

Ваш першы скрыпт Cove SDK зойме некалькі хвілін: ён адправіць апавяшчэнне і прамовіць прывітанне ўслых. Вам патрэбен толькі Cove і больш нічога: модуль `cove` (частка Cove, з якой узаемадзейнічаюць вашы скрыпты) ужо ўбудаваны, таму ўсталёўваць нічога не трэба.

## Python

Стварыце файл з назвай `hello.py` у любой папцы, адкрытай у Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Націсніце ▶ (Запусціць) у правым верхнім куце рэдактара або ўвядзіце `python3 hello.py` у тэрмінале Cove. Пры першым запуску iOS запытае, ці можа Cove адпраўляць апавяшчэнні: націсніце «Дазволіць». Пасля гэтага з'явіцца апавяшчэнне, і ваша прылада прамовіць "Hello from Cove".

У Python кожны выклік чакае свайго завяршэння і вяртае вынік. У назвах выкарыстоўваецца падкрэсліванне, а кожны параметр (значэнне, якое вы перадаяце выкліку) з'яўляецца іменаваным: `title="..."`.

### Cove Python і Linux Python

Cove ўключае два асяроддзі Python, і модуль `cove` працуе ў абодвух:

- **Cove Python (`python3`, `pip`, кнопка ▶ Запусціць, нататнікі і Каманды)**: Python 3.14, які працуе натыўна ўнутры праграмы. Ён запускаецца за мілісекунды, працуе афлайн з ужо ўбудаванымі NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` і `apple_fm_sdk`, а таксама дазваляе ўсталёўваць пакеты на чыстым Python праз `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` або `COVE_PYTHON_DISABLE=1`)**: паўнавартасны Linux Python унутры тэрмінальнага асяроддзя Cove. Выкарыстоўвайце яго, калі пакет патрабуе натыўнай кампіляцыі на C/Rust або сістэмных бібліятэк Linux, ці калі вы працуеце з файламі па-за папкамі Cove.

## JavaScript і TypeScript

Стварыце файл з назвай `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Націсніце ▶ (Запусціць) або ўвядзіце `node hello.mjs` у тэрмінале. У Node кожны выклік вяртае Promise — спосаб JavaScript сказаць, што «адказ прыйдзе крыху пазней». Напішыце `await` перад выклікам, каб дачакацца яго. Параметры перадаюцца адным аб'ектам, `{ title: '...' }`. Пашырэнне `.mjs` дазваляе выкарыстоўваць `await` на верхнім узроўні файла. У файле `.js` выкарыстоўвайце `const { notify } = require('cove')` унутры функцыі `async`. Аддаяце перавагу TypeScript? Назавіце файл `hello.ts`: Cove запускае яго як ёсць, а рэдактар ведае тыпы кожнага метаду.

## Тэрмінал

Любая праграма ў тэрмінале Cove можа выкарыстоўваць SDK праз `cove call`, таму гэта працуе і ў Bash, PHP, Ruby і праграмах Linux:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` прымае поўную назву метаду і яго параметры ў фармаце JSON (даныя, запісаныя ў выглядзе тэксту, напрыклад `{"text":"Hi"}`), і выводзіць вынік у выглядзе JSON. Калі выніку няма (`null`, напрыклад пасля націскання «Адмяніць»), нічога не выводзіцца. `cove methods` паказвае спіс усіх метадаў і тое, ці можна імі карыстацца прама зараз.

## Задайце пытанне

Дыялогі працуюць гэтак жа. Гэты скрыпт пытае ваша імя і вітае вас:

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

Калі вы націскаеце «Адмяніць», выклік вяртае `None` у Python і `null` у Node. Гэта не памылка.

## Калі нешта ідзе не так

Выклік, які не спрацаваў, выклікае памылку з кодам, які тлумачыць прычыну:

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

Самыя распаўсюджаныя коды: `permission-denied` (вы адмовілі ў дазволе; змяніце гэта ў Налады › Праграмы › Cove) і `needs-foreground` (метад паказвае нешта на экране, таму Cove павінен быць адкрыты). Усе коды простымі словамі і парады, што рабіць: [Калі нешта ідзе не так](troubleshooting.md).

## Гатовыя да запуску прыклады

У Cove ёсць кароткія прыклады скрыптоў для кожнай часткі SDK. Выберыце **Файл › Адкрыць прыклады** ў Cove (або націсніце і ўтрымлівайце значок Cove і выберыце **Прыклады і курсы**), адкрыйце папку `cove-sdk`, адкрыйце файл і націсніце ▶. У раздзеле [Прыклады](examples.md) пералічаны яны ўсе з апісаннем таго, што робіць кожны з іх і якія дазволы можа запытаць.

- `hello_device.py`: усе прыведзеныя вышэй скрыпты ў адным файле: інфармацыя пра прыладу, адчувальны дотык і сказ услых.
- `dialogs.py`: тэкставыя палі, спісы, даты, папярэджанні і банеры.
- `notifications.py`: апавяшчэнне з кнопкамі, якое запускае скрыпт зноў пры націсканні.
- `device_status.sh`: тое ж самае з bash з дапамогай `cove call` і `jq`.

Кожны прыклад апрацоўвае адсутнасць функцыі на прыладзе (у сімулятары няма камеры) кароткім паведамленнем, таму вы можаце запусціць іх усе.

## Наступныя крокі

- Стварыце віджэт для галоўнага экрана: [Віджэт вады](guides/water-widget.md).
- Атрымлівайце падзеі на сёння кожную раніцу: [Ранішні расклад](guides/morning-agenda.md).
- Запускайце скрыпт з Камандаў або Siri: [Каманды](guides/shortcuts.md).
- Узаемадзейнічайце з лакальнай мадэллю Apple праз уласны пакет Python ад Apple — той жа код, што і на Mac: [Пакет Python ад Apple (apple_fm_sdk)](apple-foundation-models.md).
- Дазвольце ШІ-асістэнту пісаць скрыпты за вас: запусціце **Cove SDK: Add Instructions for AI to This Project** з палітры каманд або глядзіце [Выкарыстанне з ШІ-асістэнтамі](ai-assistants.md).
- Адкрыйце гэтую дакументацыю з Cove: запусціце **Cove SDK: Open Documentation** з палітры каманд або меню «Даведка». Яна адкрыецца на вэб-сайце на вашай мове або ў выглядзе англійскай копіі, убудаванай у Cove, калі вы афлайн.
- Глядзіце ўсе метады: [Даведнік](reference/index.md).
