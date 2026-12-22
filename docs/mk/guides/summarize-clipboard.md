# Направете резиме на копираниот текст со моделот на уредот

`ai.local.generate` одговара на барање со моделот на Apple на уредот. Скриптата може да го прочита копираниот текст, да направи резиме и да го копира назад во привремената меморија, сето тоа на уредот и без интернет.

## Што ќе направите

Копирајте статија или долга порака и стартувајте ја скриптата. Ќе се појави прозорец со резиме во три реченици. Допрете Copy за резимето да го замени копираниот текст.

## Што ви треба

- iOS или iPadOS 26 или понова верзија, уред со поддршка за Apple Intelligence и вклучено Apple Intelligence во Settings.
- Cove отворен на екранот за да може да го прочита копираниот текст и да го прикаже прозорецот.
- Скриптата работи без интернет и без API-клуч. Сите податоци остануваат на уредот.

Моделот е мал и е погоден за резимирање, преформулирање и извлекување детали од даден текст. За факти надвор од текстот има ограничени можности.

## Проверете дали моделот е достапен

```python
import cove

print(cove.ai.local.get_status())
```

`available` е true кога моделот е достапен. Во спротивно, `reason` ја дава причината, `os` (системот е постар од 26) или `device`. `detail` дава повеќе детали, на пример `appleIntelligenceNotEnabled` или `modelNotReady` (моделот сè уште се презема). `message` е реченица што можете да ја прикажете.

<a id="in-python"></a>

## Скриптата во Python

Зачувајте ја како `Scripts/summarize.py`.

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

- `cove.paste()` и `cove.copy()` се кратки имиња за `cove.data.clipboard.read()` и `cove.data.clipboard.write()`.
- `ui.alert` го враќа индексот на притиснатото копче. Индексот 0 одговара на Copy. Ако го затворите прозорецот без избор, враќа `None`.
- Скриптата го скратува текстот на 12.000 знаци. Моделот обработува ограничена количина текст одеднаш, па предолгите текстови предизвикуваат грешка.

<a id="in-node"></a>

## Скриптата во Node

Зачувајте ја како `Scripts/summarize.mjs`.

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

## Стартувајте ја скриптата

Копирајте текст, префрлете се во Cove и допрете Run или внесете ја следнава команда во терминалот.

```sh
python3 Scripts/summarize.py
```

Системот може да праша дали Cove смее да залепи текст од друга апликација. Допрете Allow Paste.

## Структурирани одговори

`ai.local.generate_object` (во Node, `ai.local.generateObject`) враќа податоци според JSON Schema. На пример, може да ги извлече задачите наведени во порака.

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

Одговорот секогаш ја следи таа структура. Полето `description` на секое својство му дава насоки на моделот.

## Можни проблеми

- `capability-unavailable` значи дека моделот не е достапен. `ai.local.getStatus()` ја дава причината.
- `needs-foreground` значи дека читањето на копираниот текст и прикажувањето на прозорецот бараат Cove да биде на екранот. За извршување во заднина, проследете го текстот како влез на кратенката и испратете го резимето како известување.
- `invalid-input` значи дека барањето и одговорот се предолги за моделот или текстот е на неподдржан јазик (`status["languages"]` ги наведува поддржаните јазици).

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Следни чекори

- Во папката `cove-sdk` со примери на Cove има готови скрипти. `web_summary.mjs` резимира веб-страница или објаснува зошто моделот е недостапен, а `clipboard.mjs` го средува копираниот текст.
- Преведете го резимето без интернет со [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Прочитајте го наглас со `cove.speak(text=summary)`.
- За резимирање веб-страници, видете [Зачувајте веб-страница како Markdown](save-web-page.md).
