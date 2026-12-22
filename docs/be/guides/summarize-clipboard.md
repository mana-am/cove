# Сціслы выклад з буфера абмену з дапамогай лакальнай мадэлі

Метад `ai.local.generate` адказвае на запыт з дапамогай лакальнай мадэлі Apple. Скрыпт можа прачытаць скапіяваны тэкст, сцісла яго пераказаць і змясціць вынік назад у буфер абмену. Усё адбываецца на прыладзе без інтэрнэту.

## Што атрымаецца

Скапіруйце артыкул або доўгае паведамленне і запусціце скрыпт. У дыялогавым акне з’явіцца сціслы выклад у трох сказах. Націсніце «Капіраваць», каб змясціць яго ў буфер абмену замест зыходнага тэксту.

## Што спатрэбіцца

- iOS або iPadOS 26 ці навейшая і прылада з падтрымкай Apple Intelligence. Уключыце Apple Intelligence у Наладах.
- Cove на экране. Гэта патрэбна для чытання буфера абмену і паказу дыялогавага акна.
- Скрыпт працуе без інтэрнэту і ключа API. Усе даныя застаюцца на прыладзе.

Гэта невялікая мадэль. Яна добра скарачае і перапісвае тэкст, вылучае з яго дэталі, але можа памыляцца ў фактах, якіх няма ў тэксце.

## Праверце даступнасць мадэлі

```python
import cove

print(cove.ai.local.get_status())
```

Поле `available` мае значэнне true, калі мадэль даступная. Інакш `reason` паказвае прычыну — `os` (версія сістэмы ніжэйшая за 26) або `device`. Поле `detail` удакладняе прычыну, напрыклад `appleIntelligenceNotEnabled` або `modelNotReady` (мадэль яшчэ спампоўваецца). Поле `message` змяшчае гатовае паведамленне для карыстальніка.

<a id="in-python"></a>

## Скрыпт на Python

Захавайце яго як `Scripts/summarize.py`.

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

- `cove.paste()` і `cove.copy()` — кароткія назвы для `cove.data.clipboard.read()` і `cove.data.clipboard.write()`.
- `ui.alert` вяртае індэкс націснутай кнопкі. Індэкс 0 адпавядае кнопцы «Капіраваць». Калі закрыць акно без выбару, метад верне `None`.
- Скрыпт абразае тэкст да 12 000 сімвалаў. Мадэль чытае абмежаваны аб’ём тэксту за раз, таму занадта доўгі тэкст выкліча памылку.

<a id="in-node"></a>

## Скрыпт на Node

Захавайце яго як `Scripts/summarize.mjs`.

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

## Запуск

Скапіруйце тэкст, перайдзіце ў Cove і націсніце «Запусціць» або ўвядзіце ў тэрмінале наступную каманду.

```sh
python3 Scripts/summarize.py
```

Сістэма можа спытаць, ці дазволіць Cove устаўку з іншай праграмы. Націсніце «Дазволіць устаўку».

## Структураваныя адказы

`ai.local.generate_object` (у Node — `ai.local.generateObject`) вяртае даныя ў форме, зададзенай JSON Schema. Напрыклад, можна атрымаць спіс задач з паведамлення.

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

Адказ заўсёды адпавядае схеме. Поле `description` кожнай уласцівасці служыць падказкай для мадэлі.

## Магчымыя праблемы

- `capability-unavailable` — мадэль тут недаступная. Прычыну пакажа `ai.local.getStatus()`.
- `needs-foreground` — доступ да буфера і паказ дыялогавага акна патрабуюць, каб Cove быў на экране. Таму скрыпт не запусціцца з кнопкі віджэта або фонавай каманды. Перадайце тэкст як уваходныя даныя каманды і адпраўце выклад у апавяшчэнні.
- `invalid-input` — запыт і адказ занадта доўгія для мадэлі або мова тэксту не падтрымліваецца. Спіс даступных моў ёсць у `status["languages"]`.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Што далей

- Гатовыя скрыпты ёсць у папцы `cove-sdk` у прыкладах Cove. `web_summary.mjs` сцісла пераказвае вэб-старонку або тлумачыць, чаму мадэль недаступная. `clipboard.mjs` прыводзіць скапіяваны тэкст у парадак.
- Перакладзіце выклад без інтэрнэту з дапамогай [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Агучце яго камандай `cove.speak(text=summary)`.
- Падрыхтуйце вэб-старонку для сціслага выкладу. Гл. [Захаванне вэб-старонкі ў Markdown](save-web-page.md).
