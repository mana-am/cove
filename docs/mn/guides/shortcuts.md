# Shortcuts болон холбоосоор скрипт ажиллуулах

Cove-ийн Shortcuts үйлдлүүд Python, Node болон shell скриптийг Cove-ийг нээлгүйгээр ажиллуулна. `shortcuts.getInput` болон `shortcuts.setOutput` нь текст хүлээн авч, буцаана. `shortcuts.run` нь скриптээс товчлол дуудна. `cove://run` холбоосоор хаанаас ч скрипт эхлүүлж болно.

## Shortcuts дахь Cove-ийн үйлдлүүд

| Үйлдэл | Юу хийдэг вэ |
| --- | --- |
| **Python код ажиллуулах** | Таны бичсэн кодыг Cove-ийг нээлгүйгээр Cove Python-д ажиллуулна. Аргументуудыг `sys.argv[1:]`-ээр авч, кодын хэвлэсэн үр дүнг буцаана. |
| **Python скрипт ажиллуулах** | `Scripts/report.py` гэх мэт Cove-ийн хавтас дахь `.py` файлыг Cove-ийг нээлгүйгээр ажиллуулна. Аргументуудыг `sys.argv[1:]`-ээр авна. |
| **Shell команд ажиллуулах** | Cove-ийг нээлгүйгээр Cove-ийн Linux орчинд, Cove-ийн хавтаснаас команд ажиллуулна. Оролтыг стандарт оролтоор дамжуулна. Node (`node Scripts/tool.mjs`), Bash болон бусад хэлд ашиглана. |
| **Cove дотор команд ажиллуулах** | Cove-ийг нээж, командыг шинэ терминалд ажиллуулна. Үр дүнг терминалд харна. |

Бүх үйлдэл хувийн автоматжуулалт болон Siri-тэй ажиллана. Эхний гурван үйлдэлд алдаа гарвал зогсоох тохиргоог асааж болно. Тэгвэл скрипт алдаатай дуусахад товчлол зогсоно.

## Оролт ба гаралт

`shortcuts.getInput()` нь энэ удаагийн ажиллуулалтад товчлолоос өгсөн текст буюу **Shell команд ажиллуулах** үйлдлийн оролтыг буцаана. Shortcuts-оос эхлүүлээгүй бол `None` (Node-д `null`) буцаана. Python үйлдлүүдэд текстийг аргументаар өгч, `sys.argv`-аар уншина.

`shortcuts.setOutput` нь үйлдлээс буцаах үр дүнг тохируулна. Ингэснээр скриптийн хэвлэсэн бүх зүйл гаралтад орохгүй. Текстийг хэвээр нь, жагсаалт болон объектыг JSON текстээр буцаана. Shortcuts-оос эхлүүлээгүй бол false буцаана.

**Shell команд ажиллуулах** үйлдэлд `python3 Scripts/words.py` командыг өгч, оролтод текст дамжуулах Python жишээ:

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Товчлол `{"words": 12, "characters": 64}` үр дүн авна. Утгуудыг уншихдаа Get Dictionary from Input үйлдлийг ашиглана.

Node-д ижил үйлдлийг `node Scripts/words.mjs` командаар ажиллуулна.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bash-д терминалын командаар ажиллуулах жишээ:

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Цонхгүй үед юу ажиллах вэ

Дээрх үйлдлүүд, виджетийн товч болон x-callback-url холбоос нь Cove хаалттай үед скрипт ажиллуулна.

- Мэдэгдэл, календарь, сануулга, харилцагчид, файл, Keychain, iCloud, `web.evaluate`, төхөөрөмж дээрх загвар, виджет зэрэг цонх шаарддаггүй арга ажиллана.
- Дэлгэц дээр зүйл харуулдаг эсвэл Cove-ийг нээлттэй байлгах шаардлагатай аргууд `needs-foreground` алдаа өгнө. Үүнд `ui.*`, сонгох цонх, камер, хуваалцах цэс, хуулсан өгөгдөл унших, одоогийн байршил, чичиргээ, `shortcuts.run` орно.
- Cove нээлттэй үед л зөвшөөрөл асууна. Автоматжуулахаасаа өмнө скриптийг Cove дотор нэг удаа ажиллуулж, асуултад хариулаарай.
- Далд горимд аппад бага санах ой хуваарилдаг. Систем том NumPy массив, том Pandas хүснэгт боловсруулдаг скриптийг зогсоож магадгүй. Ийм скриптэд **Cove дотор команд ажиллуулах** үйлдлийг ашиглана.

Ажиллуулахаасаа өмнө шалгаж болно. Цонхгүй үед `cove.app.capabilities.get()["methods"]["ui.alert"]` нь `{"available": false, "reason": "needs-foreground"}` гэж харуулна.

## Скриптээс товчлол ажиллуулах

`shortcuts.run` нь Shortcuts аппыг нээж, товчлолыг яг нэрээр нь ажиллуулаад Cove руу буцна. Товчлолын гаралтыг текстээр буцаана. Cove дэлгэц дээр нээлттэй байх ёстой.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Товчлол гаралт өгөөгүй эсвэл та зогсоосон бол `None` (`null`) буцаана. Shortcuts-оос буцаж ирэхгүй бол `timeout` секундийн дараа (анхдагчаар 300) `timeout` алдаа өгнө. `shortcuts.open(name="Log Water")` зөвхөн товчлолыг харуулна.

## Холбоосоор скрипт эхлүүлэх

Дурын апп, вэб хуудас эсвэл товчлол (Open URLs) Cove-ийн хавтас дахь скриптийг эхлүүлж болно.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` нь Cove-ийн хавтастай харьцангуй эсвэл бүрэн зам. Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby болон shell скрипт ажиллана.
- `arg` бүр нэг аргумент болно (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=`-ээр өгсөн текстийг скрипт `cove.context["input"]` дотроос авна.
- Cove нээгдэж, скриптийг шинэ терминалд ажиллуулна. Эхний удаа ажиллуулах, үргэлж зөвшөөрөх эсвэл цуцлах сонголт гарна. Дурын вэб хуудас ийм холбоос нээж болох тул зөвхөн итгэдэг скриптээ ингэж ажиллуулахыг зөвшөөрөөрэй.

Терминал нээлгүй скрипт ажиллуулж, гаралтыг авахдаа x-callback-url хэлбэрийг ашиглана.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Скрипт 0 төлөвөөр дуусвал Cove `x-success` холбоосыг `result=<what it printed>` утгатай нээнэ. Бусад тохиолдолд `x-error` холбоосыг `errorMessage` болон `errorCode` утгатай нээнэ.

## Скрипт хаанаас эхэлснийг мэдэх

`cove.context` (Python) болон `context` (Node) нь скрипт хэрхэн эхэлснийг мэдээлнэ. Өөрөө ажиллуулсан эсвэл Shortcuts үйлдлээс эхэлсэн бол `{}` байна. Shortcuts үйлдэлд `shortcuts.getInput()` ашиглана.

| `source` | Юунаас эхэлсэн | Бусад мэдээлэл |
| --- | --- | --- |
| `link` | `cove://run` холбоос | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run` холбоос | `url`, `input` |
| `notification` | `run`-аар илгээсэн мэдэгдэл дээр товшсон | `notification` нь `{id, action}` (`open` эсвэл товчны ID) |
| `widget` | Виджетийн товч эсвэл шинэчлэх скрипт | `widget` (виджетийн ID), `action` (`button` эсвэл `refresh`) |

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

Энэ мэдээлэл `COVE_CONTEXT` орчны хувьсагчид JSON хэлбэрээр байдаг тул shell скрипт болон бусад хэлээр ч уншиж болно.

## Гарч болох асуудал

- Үйлдэл үр дүн буцаахгүй бол скрипт юу ч хэвлээгүй, `setOutput` дуудаагүй байна. Юу болсныг Cove-ийн сүүлийн ажиллуулалтын жагсаалтаас шалгана. Үүнийг виджетээр ч харж болно.
- `needs-foreground` гарвал скрипт Cove дэлгэц дээр нээлттэй байхыг шаарддаг арга ашигласан. Дээрх жагсаалтыг харна уу.
- `permission-denied` гарвал зөвшөөрөл өгөөгүй байна. Settings › Apps › Cove хэсэгт идэвхжүүлнэ.
- Холбоос ажиллахгүй бол `script` зам Cove-ийн хавтаст байхгүй эсвэл та цуцлах товч дарсан байна.

## Дараагийн алхам

- Cove-ийн жишээнүүдийн `cove-sdk` хавтаст шууд ажиллуулах жишээнүүд бий. `shortcuts_io.sh` нь Shell команд ажиллуулах үйлдлээр оролт, гаралт дамжуулна. `run_from_link.py` нь `cove://run` холбоос болон Spotlight-оос ажиллаж, `cove.context` ямар мэдээлэл өгөхийг харуулна.
- [Өдрийн хуваариа өглөөний нэг мэдэгдлээр авах](morning-agenda.md) жишээг автоматжуулалт өглөө бүр ажиллуулна.
- [Вэб хуудсыг Markdown хэлбэрээр хадгалах](save-web-page.md) жишээг Safari-ийн хуваалцах цэснээс товчлолоор ажиллуулна.
- Зөвшөөрөл, далд горим, алдааны талаар [Үндсэн ойлголтууд](../concepts.md) хэсгээс уншаарай.
