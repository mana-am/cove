# Көчүрүлгөн текстти түзмөктөгү модель менен кыскартуу

`ai.local.generate` Apple түзмөгүндөгү модель менен суроого жооп берет. Скрипт көчүрүлгөн текстти окуп, кыскартып, жыйынтыгын алмашуу буферине жаза алат. Баары түзмөктө, интернетсиз аткарылат.

## Эмне жасайсыз

Макаланы же узун билдирүүнү көчүрүп, скриптти иштетиңиз. Терезеде үч сүйлөмдүк кыскача мазмун чыгат. «Көчүрүү» баскычын бассаңыз, буферге ошол мазмун жазылат.

## Эмне керек

- iOS же iPadOS 26 же кийинки версиясы, Apple Intelligence колдогон түзмөк жана Settings бөлүмүндө күйгүзүлгөн Apple Intelligence.
- Cove экранда ачык болушу керек. Буферди окуу жана билдирүү көрсөтүү үчүн бул зарыл.
- Интернет менен API ачкычы талап кылынбайт. Дайындар түзмөктөн чыкпайт.

Чакан модель текстти кыскартууга, кайра жазууга жана керектүү маалыматты бөлүп алууга ылайыктуу. Өзүнөн фактыларды сураганда мүмкүнчүлүгү чектелүү.

## Модель жеткиликтүүбү?

```python
import cove

print(cove.ai.local.get_status())
```

Модель жеткиликтүү болсо, `available` мааниси true болот. Болбосо, `reason` себебин көрсөтөт — `os` (тутумдун версиясы 26дан төмөн) же `device`. `detail` тактап берет, мисалы `appleIntelligenceNotEnabled` же `modelNotReady` (жүктөлүп жатат). `message` колдонуучуга көрсөтүүгө ылайыктуу сүйлөмдү берет.

<a id="in-python"></a>

## Python скрипти

`Scripts/summarize.py` деп сактаңыз.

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

- `cove.paste()` жана `cove.copy()` — `cove.data.clipboard.read()` жана `cove.data.clipboard.write()` ыкмаларынын кыска аттары.
- `ui.alert` басылган баскычтын индексин кайтарат. 0 — «Көчүрүү». Терезе тандоо жасалбай жабылса, `None` кайтарат.
- Текст 12 000 белгиге чейин кыскартылат. Модель бир жолкуда чектелүү көлөмдү окуйт. Өтө узун текст катага алып келет.

<a id="in-node"></a>

## Node скрипти

`Scripts/summarize.mjs` деп сактаңыз.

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

## Скриптти иштетүү

Текстти көчүрүп, Cove'го өтүңүз. «Иштетүү» баскычын басыңыз же терминалга төмөнкү буйрукту жазыңыз.

```sh
python3 Scripts/summarize.py
```

Тутум Cove'го башка колдонмодон көчүрүлгөн текстти чаптоого уруксат сурашы мүмкүн. «Чаптоого уруксат берүү» баскычын басыңыз.

## Түзүмдөлгөн жооптор

`ai.local.generate_object` (Node'до `ai.local.generateObject`) жоопту JSON Schema түзүмүндөгү дайындар катары кайтарат. Мисалы, билдирүүдөгү аткарыла турган иштерди чыгара аласыз.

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

Жооп дайыма ошол түзүмгө туура келет. Ар бир касиеттин `description` талаасы моделге багыт берет.

## Кандай көйгөйлөр чыгышы мүмкүн

- `capability-unavailable` — модель бул жерде жеткиликсиз. Себебин `ai.local.getStatus()` көрсөтөт.
- `needs-foreground` — буферди окуу жана билдирүү көрсөтүү үчүн Cove экранда ачык болушу керек. Виджеттин баскычынан же фондо иштеген Shortcuts буйругунан текстти киргизүү катары берип, жыйынтыкты эскертме менен жөнөтүңүз.
- `invalid-input` — суроо менен жооп моделге өтө узун же текст модель колдобогон тилде жазылган. Колдоого алынган тилдер `status["languages"]` тизмесинде бар.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Кийинки кадамдар

- Cove'дун мисалдарындагы `cove-sdk` папкасында даяр скрипттер бар. `web_summary.mjs` веб-баракты кыскартат же модель эмне үчүн жеткиликсиз экенин түшүндүрөт. `clipboard.mjs` көчүрүлгөн текстти иреттейт.
- Кыскача мазмунду интернетсиз которуу үчүн [ai.translate.translate](../reference/ai.md#ai.translate.translate) ыкмасын колдонуңуз.
- Үн чыгарып окутуу үчүн `cove.speak(text=summary)` ыкмасын колдонуңуз.
- Веб-барактарды кыскартуу боюнча [Веб-баракты Markdown форматында сактоо](save-web-page.md) колдонмосун караңыз.
