# Стартувајте скрипти од Shortcuts и преку врски

Дејствата на Cove во Shortcuts извршуваат скрипти во Python, Node или командната обвивка без да го отворат Cove. `shortcuts.getInput` и `shortcuts.setOutput` примаат и враќаат текст, `shortcuts.run` повикува кратенка од скрипта, а врските `cove://run` стартуваат скрипта од каде било.

## Дејствата на Cove во Shortcuts

| Дејство | Што прави |
| --- | --- |
| **Run Python Code** | Го извршува кодот што го внесувате во Cove Python без да го отвори Cove. Аргументите се достапни како `sys.argv[1:]`. Го враќа она што го испечатил кодот. |
| **Run Python Script** | Извршува датотека `.py` од папката на Cove, како `Scripts/report.py`, без да го отвори Cove. Аргументите се достапни како `sys.argv[1:]`. |
| **Run Shell Command** | Извршува команда во Linux во папката на Cove, без да го отвори Cove. Влезот се проследува како стандарден влез. Користете го за Node (`node Scripts/tool.mjs`), Bash и други јазици. |
| **Run Command in Cove** | Го отвора Cove и ја извршува командата во нов терминал, каде што го гледате излезот. |

Сите дејства работат во лични автоматизации и со Siri. За првите три може да вклучите Stop if It Fails за кратенката да запре ако скриптата заврши со грешка.

## Влез и излез

`shortcuts.getInput()` го враќа текстот што кратенката го проследила за тековното извршување преку полето Input на **Run Shell Command**. Враќа `None` (во Node, `null`) ако извршувањето не почнало од Shortcuts. За дејствата во Python, проследете го текстот преку Arguments и прочитајте го `sys.argv`.

Со `shortcuts.setOutput` задавате што ќе врати дејството како резултат. Текстот се враќа како што е, а списоците и објектите како JSON-текст. Враќа false ако извршувањето не почнало од Shortcuts.

Следнава скрипта во Python користи **Run Shell Command** со командата `python3 Scripts/words.py` и текст во полето Input.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Кратенката добива `{"words": 12, "characters": 64}`. За да ги прочитате вредностите, користете Get Dictionary from Input.

Истото во Node, со командата `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

А вака изгледа во Bash, преку командата во терминалот.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Што работи без прозорец

Претходните дејства, копчињата на виџетите и врските со x-callback-url ја извршуваат скриптата додека Cove е затворен. Во тој случај важи следново.

- Достапни се методите за известувања, календар, потсетници, контакти, датотеки, Keychain, iCloud, `web.evaluate`, моделот на уредот и виџети.
- Методите што прикажуваат нешто или бараат Cove да биде на екранот завршуваат со `needs-foreground`. Тука спаѓаат `ui.*`, избирачите, камерата, менито за споделување, читањето на копираната содржина, тековната локација, хаптичките сигнали и `shortcuts.run`.
- Барањата за дозволи се појавуваат само додека Cove е отворен. Стартувајте ја скриптата еднаш во Cove, одговорете на барањата, па автоматизирајте ја.
- Апликациите во заднина добиваат помалку меморија. Системот може да запре скрипти што користат многу меморија, на пример со големи низи во NumPy или табели во Pandas. За нив користете **Run Command in Cove**.

Проверете однапред. `cove.app.capabilities.get()["methods"]["ui.alert"]` враќа `{"available": false, "reason": "needs-foreground"}` кога нема прозорец.

## Стартувајте кратенка од скрипта

`shortcuts.run` ја отвора апликацијата Shortcuts, ја стартува кратенката со точно наведеното име, се враќа во Cove и го враќа резултатот како текст. Cove мора да биде отворен на екранот.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Враќа `None` (`null`) ако кратенката не вратила резултат или сте ја запреле. Ако Shortcuts не се врати во Cove по `timeout` секунди (стандардно 300), повикот завршува со `timeout`. `shortcuts.open(name="Log Water")` само ја прикажува кратенката.

## Стартувајте скрипта преку врска

Која било апликација, веб-страница или кратенка (Open URLs) може да стартува скрипта во папката на Cove.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` е апсолутна патека или патека релативна на папката на Cove. Работи со Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby и скрипти за командната обвивка.
- Секое `arg` станува еден аргумент (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` додава текст што скриптата го чита во `cove.context["input"]`.
- Cove се отвора и ја стартува скриптата во нов терминал. Првиот пат нуди Run, Always Allow или Cancel. Бидејќи секоја веб-страница може да отвори ваква врска, дозволете го ова само за скрипти на кои им верувате.

За да стартувате скрипта без терминал и да го добиете нејзиниот излез, користете го форматот x-callback-url.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Ако скриптата заврши со статус 0, Cove отвора `x-success` со `result=<what it printed>`. Во спротивно, отвора `x-error` со `errorMessage` и `errorCode`.

## Како е стартувана скриптата

`cove.context` (Python) и `context` (Node) покажуваат како е стартувана скриптата. Содржат `{}` кога сами сте ја стартувале, како и за дејства од Shortcuts (таму користете `shortcuts.getInput()`).

| `source` | Стартувано од | Други податоци во контекстот |
| --- | --- | --- |
| `link` | врска `cove://run` | `url`, `input` |
| `x-callback-url` | врска `cove://x-callback-url/run` | `url`, `input` |
| `notification` | допир на известување испратено со `run` | `notification` со `{id, action}` (`open` или идентификаторот на копчето) |
| `widget` | копче или скрипта за освежување на виџет | `widget` (идентификатор), `action` (`button` или `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

Контекстот е достапен како JSON во променливата на околината `COVE_CONTEXT`, па можат да го читаат и скрипти за командната обвивка и други јазици.

## Можни проблеми

- Ако дејството не враќа ништо, скриптата не испечатила ништо и не повикала `setOutput`. Проверете во Recent Runs во Cove, достапно и како виџет.
- `needs-foreground` значи дека скриптата повикала метод што бара Cove да биде на екранот. Видете го списокот погоре.
- `permission-denied` значи дека дозволата е одбиена. Вклучете ја во Settings › Apps › Cove.
- Ако врската не реагира, патеката `script` не постои во папката на Cove или сте допреле Cancel.

## Следни чекори

- Во папката `cove-sdk` со примери на Cove има готови скрипти. `shortcuts_io.sh` покажува влез и излез со Run Shell Command, а `run_from_link.py` покажува стартување преку врска `cove://run` и ставка во Spotlight, како и што содржи `cove.context`.
- [Вашиот ден во едно утринско известување](morning-agenda.md) се извршува секое утро преку автоматизација.
- [Зачувајте веб-страница како Markdown](save-web-page.md) се извршува со кратенка од менито за споделување во Safari.
- Во [Основни поими](../concepts.md) има повеќе за дозволите, работата во заднина и грешките.
