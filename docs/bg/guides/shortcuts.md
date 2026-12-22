# Стартиране на скриптове от Бързи команди и връзки

Действията на Cove в Бързи команди изпълняват скриптове на Python, Node или командната обвивка, без да отварят Cove. `shortcuts.getInput` и `shortcuts.setOutput` приемат и връщат текст, `shortcuts.run` изпълнява бърза команда от скрипт, а връзките `cove://run` стартират скрипт отвсякъде.

## Действия на Cove в Бързи команди

| Действие | Какво прави |
| --- | --- |
| **Run Python Code** | Изпълнява въведения код в Cove Python, без да отваря Cove. Аргументите са достъпни в `sys.argv[1:]`. Връща изведеното от кода. |
| **Run Python Script** | Изпълнява файл `.py` от папката на Cove, например `Scripts/report.py`, без да отваря Cove. Аргументите са достъпни в `sys.argv[1:]`. |
| **Run Shell Command** | Изпълнява команда в Linux средата на Cove, в папката на Cove, без да отваря приложението. Подадените данни отиват на стандартния вход. Използвайте го за Node (`node Scripts/tool.mjs`), Bash и други езици. |
| **Run Command in Cove** | Отваря Cove и изпълнява командата в нов терминал, където виждате изхода ѝ. |

Всички действия работят в лични автоматизации и със Siri. За първите три можете да включите спиране при грешка, така че бързата команда да спре, ако скриптът завърши с грешка.

## Вход и изход

`shortcuts.getInput()` връща текста, подаден за текущото изпълнение във входа на **Run Shell Command**. Ако изпълнението не е започнало от Бързи команди, връща `None` (в Node `null`). За действията на Python подайте текста като аргументи и прочетете `sys.argv`.

С `shortcuts.setOutput` задавате изрично какво да върне действието. По подразбиране то връща всичко, което скриптът е извел. Текстът се връща без промени, а списъците и обектите се връщат като JSON текст. Методът връща false, ако изпълнението е започнало извън Бързи команди.

Примерен скрипт на Python за **Run Shell Command** с команда `python3 Scripts/words.py` и текст на входа:

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Бързата команда получава `{"words": 12, "characters": 64}`. Използвайте действието за извличане на речник от входните данни, за да прочетете стойностите.

Същият пример на Node с командата `node Scripts/words.mjs`:

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

И на Bash чрез командата за терминала:

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Какво работи без прозорец

Действията по-горе, бутоните на джаджи и връзките с x-callback-url могат да изпълняват скрипта, докато Cove е затворено. В този режим важи следното.

- Работят методите за известия, календар, напомняния, контакти, файлове, Ключодържател, iCloud, `web.evaluate`, модела на устройството и джаджите.
- Методите, които показват нещо или изискват Cove да е на екрана, връщат `needs-foreground`. Това включва `ui.*`, прозорците за избор, камерата, менюто за споделяне, четенето на клипборда, текущото местоположение, тактилната обратна връзка и `shortcuts.run`.
- Разрешение се иска само когато Cove е отворено. Изпълнете скрипта веднъж в Cove, отговорете на въпросите и след това го автоматизирайте.
- Приложенията във фонов режим получават по-малко памет. Системата може да спре скриптове, които обработват големи масиви на NumPy или таблици на Pandas. За тях използвайте **Run Command in Cove**.

Можете да проверите предварително. Когато няма прозорец, `cove.app.capabilities.get()["methods"]["ui.alert"]` връща `{"available": false, "reason": "needs-foreground"}`.

## Стартиране на бърза команда от скрипт

`shortcuts.run` отваря приложението Бързи команди, изпълнява команда по точното ѝ име, връща се в Cove и предава резултата като текст. Cove трябва да е отворено на екрана.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Методът връща `None` (`null`), ако командата няма резултат или я спрете. Ако Бързи команди не върне управлението, след `timeout` секунди (300 по подразбиране) се получава грешка `timeout`. `shortcuts.open(name="Log Water")` само показва бързата команда.

## Стартиране на скрипт с връзка

Всяко приложение, уеб страница или бърза команда (чрез действието за отваряне на URL адреси) може да стартира скрипт от папката на Cove:

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` е абсолютен път или път спрямо папката на Cove. Поддържат се скриптове на Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby и командната обвивка.
- Всяко `arg` става отделен аргумент (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` добавя текст, който скриптът намира в `cove.context["input"]`.
- Cove се отваря и изпълнява скрипта в нов терминал. При първото изпълнение Cove предлага Run, Always Allow или Cancel. Всяка уеб страница може да отвори такава връзка, затова разрешавайте изпълнение по този начин само на скриптове, на които имате доверие.

За да стартирате скрипт без терминал и да получите изхода му, използвайте формата x-callback-url:

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Ако скриптът завърши със статус 0, Cove отваря `x-success` с `result=<what it printed>`. При грешка отваря `x-error` с `errorMessage` и `errorCode`.

## Откъде е стартиран скриптът

`cove.context` (Python) и `context` (Node) показват как е стартиран скриптът. Стойността е `{}` при ръчно стартиране и при действия от Бързи команди. За вторите използвайте `shortcuts.getInput()`.

| `source` | Стартирано от | Други данни в контекста |
| --- | --- | --- |
| `link` | връзка `cove://run` | `url`, `input` |
| `x-callback-url` | връзка `cove://x-callback-url/run` | `url`, `input` |
| `notification` | докосване на известие, изпратено с `run` | `notification`: `{id, action}` (`open` или идентификаторът на бутона) |
| `widget` | бутон или скрипт за обновяване на джаджа | `widget` (идентификаторът ѝ), `action` (`button` или `refresh`) |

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

Контекстът е достъпен като JSON в променливата на средата `COVE_CONTEXT`, така че може да се прочете и от скриптове на командната обвивка или на други езици.

## Възможни проблеми

- Ако действието не връща резултат, скриптът не е извел нищо и не е извикал `setOutput`. Проверете Recent Runs в Cove, достъпно и като джаджа.
- `needs-foreground` означава, че скриптът е използвал метод, който изисква Cove да е на екрана. Вижте списъка по-горе.
- `permission-denied` означава отказано разрешение. Включете го в Настройки › Приложения › Cove.
- Ако връзката не прави нищо, пътят `script` може да липсва в папката на Cove или да сте докоснали „Отказ“.

## Следващи стъпки

- Готови примери в папката `cove-sdk` с примери на Cove са `shortcuts_io.sh` (вход и изход с Run Shell Command) и `run_from_link.py` (стартиране от връзка `cove://run` и от резултат в Spotlight, както и какво показва `cove.context`).
- [Денят ви в едно сутрешно известие](morning-agenda.md) се изпълнява всяка сутрин чрез автоматизация.
- [Запазване на уеб страница като Markdown](save-web-page.md) се изпълнява от менюто за споделяне на Safari чрез бърза команда.
- В [Основни понятия](../concepts.md) ще намерите подробности за разрешенията, фоновия режим и грешките.
