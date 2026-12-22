# Алмасу буферіндегі мәтінді құрылғыдағы модельмен қысқарту

`ai.local.generate` сұрауға Apple-дің құрылғыдағы моделі арқылы жауап береді. Скрипт көшірілген мәтінді оқып, қысқаша мазмұнын жасап, алмасу буферіне қайта жаза алады. Мұның бәрі құрылғыда, интернетсіз орындалады.

## Не жасайсыз

Мақаланы немесе ұзақ хабарды көшіріп, скриптті іске қосыңыз. Терезеде үш сөйлемдік мазмұн шығады. «Көшіру» түймесін түртсеңіз, ол буфердегі мәтіннің орнына жазылады.

## Не қажет

- Apple Intelligence қолдайтын құрылғы, iOS немесе iPadOS 26 не одан кейінгі нұсқасы және «Реттеулер» бөлімінде қосылған Apple Intelligence.
- Экранда ашық тұрған Cove. Бұл буферді оқуға да, ескерту терезесін көрсетуге де қажет.
- Интернет пен API кілті қажет емес. Деректер құрылғыдан шықпайды.

Модель шағын. Ол мәтінді қысқаша мазмұндауға, қайта жазуға және ішінен нақты деректерді алуға жақсы келеді. Өз біліміне сүйеніп дерек айтуда мүмкіндігі шектеулі.

## Модельдің қолжетімділігін тексеру

```python
import cove

print(cove.ai.local.get_status())
```

Модельді қолдануға болса, `available` мәні true болады. Қолжетімсіз болса, `reason` себебін көрсетеді: `os` (жүйе нұсқасы 26-дан ескі) немесе `device`. `detail` қосымша мәлімет береді, мысалы, `appleIntelligenceNotEnabled` немесе `modelNotReady` (модель әлі жүктелуде). `message` — пайдаланушыға көрсетуге болатын сөйлем.

<a id="in-python"></a>

## Python скрипті

`Scripts/summarize.py` деп сақтаңыз.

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

- `cove.paste()` және `cove.copy()` — `cove.data.clipboard.read()` және `cove.data.clipboard.write()` әдістерінің қысқа атаулары.
- `ui.alert` басылған түйменің индексін қайтарады. 0 — «Көшіру». Терезені таңдау жасамай жапсаңыз, `None` қайтарылады.
- Мәтін 12 000 таңбаға дейін қысқартылады. Модель бір ретте шектеулі көлемді оқиды, тым ұзақ мәтін қате туғызады.

<a id="in-node"></a>

## Node скрипті

`Scripts/summarize.mjs` деп сақтаңыз.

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

## Іске қосу

Мәтінді көшіріп, Cove-қа ауысыңыз да, «Іске қосу» түймесін түртіңіз немесе терминалға мына пәрменді енгізіңіз:

```sh
python3 Scripts/summarize.py
```

Жүйе Cove-қа басқа қолданбадан мәтін қоюға рұқсат сұрауы мүмкін. «Қоюға рұқсат ету» түймесін түртіңіз.

## Құрылымдалған жауаптар

`ai.local.generate_object` (Node-та `ai.local.generateObject`) деректерді JSON Schema белгілеген құрылымда қайтарады. Мысалы, хабардағы орындалатын істерді алуға болады:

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

Жауап әрдайым осы құрылымға сай келеді. Әр қасиеттің `description` мәні модельге бағыт береді.

## Қате шықса

- `capability-unavailable` — модель бұл жерде қолжетімсіз. Себебін `ai.local.getStatus()` көрсетеді.
- `needs-foreground` — буферді оқу және ескерту терезесін көрсету үшін Cove экранда ашық тұруы керек. Бұл скрипт виджет түймесінен немесе фондық пәрменнен іске қосылмайды. Мәтінді пәрменнің кірісі ретінде беріп, қысқаша мазмұнды хабарландырумен жіберуге болады.
- `invalid-input` — сұрау мен жауап модель үшін тым ұзақ немесе мәтін қолдау көрсетілмейтін тілде жазылған. Қолжетімді тілдер `status["languages"]` тізімінде берілген.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Келесі қадамдар

- Cove мысалдарының `cove-sdk` қалтасындағы дайын скрипттерді қолданып көріңіз. `web_summary.mjs` веб-бетті қысқартады немесе модельдің неге қолжетімсіз екенін түсіндіреді. `clipboard.mjs` көшірілген мәтінді реттейді.
- Қысқаша мазмұнды интернетсіз аударыңыз. [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Оны дауыстап оқытыңыз: `cove.speak(text=summary)`.
- Веб-беттерді қысқаша мазмұндаңыз. [Веб-бетті Markdown түрінде сақтау](save-web-page.md).
