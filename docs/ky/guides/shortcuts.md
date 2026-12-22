# Скрипттерди Shortcuts жана шилтемелер аркылуу иштетүү

Shortcuts'тагы Cove аракеттери Python, Node же кабык скрипттерин Cove'ду ачпай иштетет. `shortcuts.getInput` жана `shortcuts.setOutput` текстти кабыл алып, натыйжаны кайтарат. `shortcuts.run` скрипттен Shortcuts буйругун иштетет, ал эми `cove://run` шилтемелери скриптти каалаган жерден баштайт.

## Shortcuts'тагы Cove аракеттери

| Аракет | Эмне кылат |
| --- | --- |
| **Python кодун иштетүү** | Сиз жазган кодду Cove Python ичинде Cove'ду ачпай иштетет. Аргументтер `sys.argv[1:]` аркылуу берилет. Код чыгарган текстти кайтарат. |
| **Python скриптин иштетүү** | Cove папкасындагы `.py` файлды, мисалы `Scripts/report.py` файлын, Cove'ду ачпай иштетет. Аргументтер `sys.argv[1:]` аркылуу берилет. |
| **Кабык буйругун иштетүү** | Буйрукту Cove'дун Linux чөйрөсүндө, Cove папкасынан, колдонмону ачпай иштетет. Берилген текст стандарттык киргизүүгө түшөт. Node (`node Scripts/tool.mjs`), Bash жана башка тилдер үчүн колдонуңуз. |
| **Буйрукту Cove ичинде иштетүү** | Cove'ду ачып, буйрукту жаңы терминалда иштетет. Натыйжасы ошол жерден көрүнөт. |

Бул аракеттердин баары жеке автоматташтырууларда жана Siri менен иштейт. Алгачкы үчөөндө «Ката чыкса токтотуу» жөндөөсүн күйгүзсөңүз, скрипт ката менен аяктаганда Shortcuts буйругу токтойт.

## Киргизүү жана чыгаруу

`shortcuts.getInput()` ушул иштетүүгө Shortcuts берген текстти, башкача айтканда **Кабык буйругун иштетүү** аракетинин киргизүүсүн кайтарат. Скрипт Shortcuts аркылуу башталбаса, `None` (Node'до `null`) кайтарат. Python аракеттерине текстти аргумент катары берип, `sys.argv` аркылуу окуңуз.

`shortcuts.setOutput` аракет кайтара турган натыйжаны белгилейт. Скрипт чыгарган тексттин ордуна ушул натыйжа кайтарылат. Текст ошол бойдон, тизмелер менен объекттер JSON тексти катары кайтарылат. Скриптти Shortcuts баштабаса, false кайтарылат.

**Кабык буйругун иштетүү** аракетинде `python3 Scripts/words.py` буйругун колдонуп, киргизүүгө текст бериңиз.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Shortcuts буйругу `{"words": 12, "characters": 64}` алат. Маанилерди окуу үчүн «Киргизүүдөн сөздүк алуу» аракетин колдонуңуз.

Node'до ушуну эле `node Scripts/words.mjs` буйругу менен жасаңыз.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bash'та терминал буйругу аркылуу жасаңыз.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Терезесиз эмне иштейт?

Жогорудагы аракеттер, виджет баскычтары жана x-callback-url шилтемелери скриптти Cove жабык турганда иштетет. Мындай учурда төмөнкүлөрдү эске алыңыз.

- Экранды талап кылбаган ыкмалар иштейт. Аларга эскертмелер, календарь, эстеткичтер, байланыштар, файлдар, Keychain, iCloud, `web.evaluate`, түзмөктөгү модель жана виджеттер кирет.
- Экранга бир нерсе чыгарган же Cove экранда ачык болушун талап кылган ыкмалар `needs-foreground` катасын кайтарат. Аларга `ui.*`, тандоо терезелери, камера, бөлүшүү панели, буферди окуу, учурдагы жайгашкан жер, титирөө жана `shortcuts.run` кирет.
- Уруксат Cove ачык турганда гана суралат. Скриптти Cove ичинде бир жолу иштетип, суроолорго жооп бергенден кийин автоматташтырыңыз.
- Фондогу колдонмолорго азыраак эс тутум бөлүнөт. Чоң NumPy массивдерин же Pandas жадыбалдарын иштеткен скрипттерди тутум токтотуп коюшу мүмкүн. Алар үчүн **Буйрукту Cove ичинде иштетүү** аракетин колдонуңуз.

Алдын ала текшерүү үчүн `cove.app.capabilities.get()["methods"]["ui.alert"]` маанисин караңыз. Терезе жок болсо, ал `{"available": false, "reason": "needs-foreground"}` деп көрсөтөт.

## Скрипттен Shortcuts буйругун иштетүү

`shortcuts.run` Shortcuts колдонмосун ачып, буйрукту так аты боюнча иштетет, Cove'го кайтып келет жана натыйжаны текст катары берет. Cove экранда ачык болушу керек.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Буйрук натыйжа бербесе же аны токтотсоңуз, `None` (`null`) кайтарылат. Shortcuts Cove'го кайтып келбесе, `timeout` секунддан кийин (демейкиси 300) `timeout` катасы чыгат. `shortcuts.open(name="Log Water")` буйрукту гана көрсөтөт.

## Скриптти шилтеме менен баштоо

Каалаган колдонмо, веб-барак же Shortcuts буйругу («URL даректерин ачуу») Cove папкасындагы скриптти баштай алат.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` Cove папкасына салыштырмалуу жолду же толук жолду алат. Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby жана кабык скрипттери иштейт.
- Ар бир `arg` өзүнчө аргумент болуп калат (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` скрипт `cove.context["input"]` аркылуу окуй турган текстти кошот.
- Cove ачылып, скриптти жаңы терминалда иштетет. Биринчи жолу «Иштетүү», «Ар дайым уруксат берүү» же «Жокко чыгаруу» сунушталат. Мындай шилтемени каалаган веб-барак ача алат. Ишенген скрипттерге гана уруксат бериңиз.

Терминалды ачпай скриптти иштетип, натыйжасын алуу үчүн x-callback-url форматын колдонуңуз.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Скрипт 0 статусу менен аяктаса, Cove `x-success` дарегин `result=<what it printed>` менен ачат. Башка учурда `x-error` дарегин `errorMessage` жана `errorCode` менен ачат.

## Скрипт кайдан башталганын билүү

`cove.context` (Python) жана `context` (Node) скрипттин кантип башталганын көрсөтөт. Скриптти өзүңүз же Shortcuts аракети иштетсе, алар `{}` болот. Shortcuts үчүн `shortcuts.getInput()` колдонуңуз.

| `source` | Эмне баштады | Контексттеги кошумча маалымат |
| --- | --- | --- |
| `link` | `cove://run` шилтемеси | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run` шилтемеси | `url`, `input` |
| `notification` | `run` менен жөнөтүлгөн эскертмени басуу | `notification` — `{id, action}` (`open` же баскычтын идентификатору) |
| `widget` | Виджеттин баскычы же жаңыртуу скрипти | `widget` (идентификатору), `action` (`button` же `refresh`) |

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

Контекст `COVE_CONTEXT` чөйрө өзгөрмөсүндө JSON форматында сакталат. Аны кабык скрипттери жана башка тилдер да окуй алат.

## Кандай көйгөйлөр чыгышы мүмкүн

- Аракет эч нерсе кайтарбайт. Скрипт эч нерсе чыгарган жок жана `setOutput` чакырылган жок. Cove'догу «Акыркы иштетүүлөр» бөлүмүн же ошол эле виджетти караңыз.
- `needs-foreground` — скрипт Cove экранда ачык болушун талап кылган ыкманы колдонду. Жогорудагы тизмени караңыз.
- `permission-denied` — уруксат берилген жок. Аны Settings › Apps › Cove бөлүмүнөн күйгүзүңүз.
- Шилтеме эч нерсе кылбайт. `script` көрсөткөн жол Cove папкасында жок же сиз «Жокко чыгаруу» баскычын бастыңыз.

## Кийинки кадамдар

- Cove'дун мисалдарындагы `cove-sdk` папкасында даяр скрипттер бар. `shortcuts_io.sh` «Кабык буйругун иштетүү» аракетинде текст кабыл алып, натыйжа кайтарат. `run_from_link.py` `cove://run` шилтемеси жана Spotlight аркылуу иштетүүнү жана `cove.context` маанисин көрсөтөт.
- [Күн тартибиңиз бир таңкы эскертмеде](morning-agenda.md) күн сайын эртең менен автоматтык түрдө иштейт.
- [Веб-баракты Markdown форматында сактоо](save-web-page.md) Safari'нин бөлүшүү менюсунан Shortcuts буйругу аркылуу иштейт.
- [Негизги түшүнүктөр](../concepts.md) бөлүмүндө уруксаттар, фондо иштөө жана каталар кеңири түшүндүрүлөт.
