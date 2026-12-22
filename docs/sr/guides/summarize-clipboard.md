# Сажимање копираног текста помоћу модела на уређају

`ai.local.generate` одговара на упит помоћу Apple модела на уређају. Скрипта тако може да прочита копирани текст, сажме га и врати резиме у међумеморију, све на уређају и без интернета.

## Шта ћете направити

Копирајте чланак или дужу поруку и покрените скрипту. У дијалогу ће се појавити резиме у три реченице. Када додирнете „Копирај“, резиме замењује садржај међумеморије.

## Шта вам је потребно

- iOS или iPadOS 26 или новији, уређај који подржава Apple Intelligence и укључен Apple Intelligence у Подешавањима.
- Cove отворен на екрану, што је потребно и за читање међумеморије и за приказ дијалога.
- Интернет и API кључ нису потребни. Сви подаци остају на уређају.

Модел је мали. Добро сажима и преформулише текст и издваја појединости. Слабији је када одговор зависи од чињеница ван датог текста.

## Проверите доступност модела

```python
import cove

print(cove.ai.local.get_status())
```

`available` има вредност true када је модел доступан. У супротном, `reason` наводи разлог: `os` (верзија система је старија од 26) или `device`. Поље `detail` даје више информација, рецимо `appleIntelligenceNotEnabled` или `modelNotReady` (преузимање је још у току). Поље `message` садржи реченицу коју можете да прикажете.

<a id="in-python"></a>

## Скрипта у Python окружењу

Сачувајте је као `Scripts/summarize.py`.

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

- `cove.paste()` и `cove.copy()` су скраћени називи за `cove.data.clipboard.read()` и `cove.data.clipboard.write()`.
- `ui.alert` враћа индекс додирнутог дугмета, па 0 одговара дугмету „Копирај“ (Copy). Ако затворите дијалог без избора, враћа `None`.
- Текст се скраћује на 12.000 знакова. Модел може да прочита само ограничену количину текста одједном, па предугачак текст изазива грешку.

<a id="in-node"></a>

## Скрипта у Node окружењу

Сачувајте је као `Scripts/summarize.mjs`.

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

## Покрените скрипту

Копирајте текст, пређите у Cove и додирните „Покрени“ или у терминал унесите:

```sh
python3 Scripts/summarize.py
```

Систем ће можда питати да ли Cove сме да налепи садржај из друге апликације. Додирните „Дозволи лепљење“.

## Структурирани одговори

`ai.local.generate_object` (у Node окружењу `ai.local.generateObject`) уместо текста враћа податке у облику задатом JSON Schema шемом, на пример списак задатака из поруке:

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

Одговор увек има задати облик. Поље `description` сваког својства даје смернице моделу.

## Могући проблеми

- `capability-unavailable` значи да модел овде није доступан. `ai.local.getStatus()` наводи разлог.
- `needs-foreground` значи да читање међумеморије и приказ дијалога захтевају да Cove буде на екрану. Зато скрипта не може да се покрене дугметом виџета или пречицом у позадини. Уместо тога, проследите текст као улаз пречице и пошаљите резиме као обавештење.
- `invalid-input` значи да су упит и одговор предугачки за модел или да модел не подржава језик текста. `status["languages"]` наводи подржане језике.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Следећи кораци

- Примери спремни за покретање налазе се у фасцикли `cove-sdk` међу примерима апликације Cove. `web_summary.mjs` сажима веб-страницу или објашњава зашто модел није доступан, а `clipboard.mjs` сређује копирани текст.
- Преведите резиме без интернета помоћу методе [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Прочитајте резиме наглас помоћу `cove.speak(text=summary)`.
- За сажимање веб-страница погледајте [Сачувајте веб-страницу као Markdown](save-web-page.md).
