# Эхлэх

Таны анхны Cove SDK скрипт хэдхэн минут л зарцуулна: мэдэгдэл илгээж, чангаар мэндчилнэ. Танд Cove-оос өөр юу ч хэрэггүй: `cove` модуль (таны скрипттэй харилцах Cove-ийн хэсэг) дотор нь суулгаастай тул нэмж суулгах шаардлагагүй.

## Python

Cove дээр нээсэн дурын хавтастаа `hello.py` нэртэй файл үүсгээрэй:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Засварлагчийн баруун дээд буланд байгаа ▶ (Run) товчийг дарах эсвэл Cove-ийн терминал дээр `python3 hello.py` гэж бичээрэй. Эхний удаад iOS нь Cove-д мэдэгдэл илгээхийг зөвшөөрөх эсэхийг асууна: Allow дээр товшино уу. Дараа нь мэдэгдэл гарч ирж, таны төхөөрөмж "Hello from Cove" гэж хэлнэ.

Python дээр дуудлага бүр дуустал нь хүлээгээд үр дүнг нь буцаадаг. Нэрс нь доогуур зураас ашиглах ба параметр бүр (дуудлагад өгөх утга) нэртэй байна: `title="..."`.

### Cove Python болон Linux Python

Cove нь хоёр Python орчинтой бөгөөд `cove` модуль хоёуланд нь ажилладаг:

- **Cove Python (`python3`, `pip`, ▶ Run товч, нөүтбүүк болон Shortcuts)**: Апп дотор шууд ажилладаг Python 3.14. Миллисекундын дотор асдаг бөгөөд NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` болон `apple_fm_sdk` зэрэг сангууд суулгаастай тул офлайн ажиллаж, `pip install` ашиглан цэвэр Python багцуудыг суулгах боломжтой.
- **Linux Python (`python3-linux`, `pip-linux`, эсвэл `COVE_PYTHON_DISABLE=1`)**: Cove-ийн терминал орчин дахь бүрэн Linux Python. Багцад C/Rust хөрвүүлэлт эсвэл Linux системийн сан шаардлагатай үед, эсвэл Cove-ийн хавтаснаас гаднах файлуудтай ажиллахдаа үүнийг ашиглаарай.

## JavaScript болон TypeScript

`hello.mjs` нэртэй файл үүсгээрэй:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (Run) товчийг дарах эсвэл терминал дээр `node hello.mjs` гэж бичээрэй. Node дээр дуудлага бүр Promise буцаадаг: энэ нь JavaScript-ийн "хариу нь арай хожуу ирнэ" гэж хэлэх арга юм. Хариуг нь хүлээхийн тулд дуудлагын өмнө `await` бичнэ. Параметрүүд нь `{ title: '...' }` гэсэн нэг объект байна. `.mjs` өргөтгөл нь файлын эхэнд `await` ашиглах боломжийг олгодог. `.js` файл дотор бол `async` функц дотор `const { notify } = require('cove')` гэж ашиглаарай. TypeScript илүүд үздэг үү? Файлаа `hello.ts` гэж нэрлээрэй: Cove үүнийг шууд ажиллуулах ба засварлагч нь бүх аргын төрлийг мэднэ.

## Терминал

Cove-ийн терминал дахь ямар ч програм `cove call` ашиглан SDK-г хэрэглэж болох тул Bash, PHP, Ruby болон Linux програмуудаас ч ажиллана:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` нь аргын бүтэн нэр болон параметрүүдийг JSON хэлбэрээр (жишээ нь `{"text":"Hi"}` гэх мэт текстээр бичсэн өгөгдөл) авч, үр дүнг JSON хэлбэрээр хэвлэдэг. Үр дүн байхгүй үед (`null`, жишээ нь Cancel дарсны дараа) юу ч хэвлэхгүй. `cove methods` нь бүх аргыг болон одоо ашиглах боломжтой эсэхийг жагсаадаг.

## Асуулт асуух

Харилцах цонхнууд ч мөн адил ажилладаг. Энэ скрипт таны нэрийг асуугаад мэндчилнэ:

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

Та Cancel дээр товших үед дуудлага Python дээр `None`, Node дээр `null` буцаана. Энэ нь алдаа биш.

## Алдаа гарсан үед

Ажиллахгүй байгаа дуудлага нь шалтгааныг нь заасан кодтой алдаа гаргадаг:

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

Хамгийн түгээмэл кодууд: `permission-denied` (та зөвшөөрөл өгөхөөс татгалзсан; Settings › Apps › Cove хэсгээс өөрчилнө үү) болон `needs-foreground` (энэ арга нь дэлгэц дээр ямар нэгэн зүйл харуулдаг тул Cove нээлттэй байх ёстой). Бүх кодыг энгийн үгээр болон юу хийх зааврын хамт: [Алдаа гарсан үед](troubleshooting.md).

## Шууд ажиллуулах жишээнүүд

Cove нь SDK-ийн хэсэг бүрд зориулсан богино жишээ скриптүүдтэй ирдэг. Cove дотор **File › Open Examples** (эсвэл Cove-ийн дүрс дээр удаан дарж **Examples & Courses**)-ийг сонгоод, `cove-sdk` хавтсыг нээн, дурын файлаа нээж ▶ дарна уу. [Жишээнүүд](examples.md) хэсэгт бүгдийг нь юу хийдэг, ямар зөвшөөрөл асууж болохын хамт жагсаасан байгаа.

- `hello_device.py`: дээрх скриптүүдийг нэг файлд багтаасан: төхөөрөмжийн мэдээлэл, мэдрэгдэх товшилт, чангаар унших өгүүлбэр.
- `dialogs.py`: текст талбар, жагсаалт, огноо, анхааруулга болон баннерууд.
- `notifications.py`: товших үед скриптийг дахин ажиллуулдаг товчлууртай мэдэгдэл.
- `device_status.sh`: bash дээр `cove call` болон `jq` ашигласан ижил жишээ.

Жишээ бүр төхөөрөмжид байхгүй боломжийг (жишээ нь симуляторт камер байхгүй) богино мессежээр зохицуулдаг тул та бүгдийг нь ажиллуулж үзэх боломжтой.

## Дараагийн алхмууд

- Үндсэн дэлгэцийн виджет хийх: [Усны виджет](guides/water-widget.md).
- Өглөө бүр өнөөдрийн үйл явдлуудыг авах: [Өглөөний хөтөлбөр](guides/morning-agenda.md).
- Shortcuts эсвэл Siri-ээс скрипт ажиллуулах: [Shortcuts](guides/shortcuts.md).
- Apple-ийн өөрийн Python багцаар Mac дээрхтэй ижил кодоор Apple-ийн төхөөрөмж дээрх загвартай харилцах: [Apple-ийн Python багц (apple_fm_sdk)](apple-foundation-models.md).
- AI туслахаар скрипт бичүүлэх: Command Palette-аас **Cove SDK: Add Instructions for AI to This Project** командыг ажиллуулах эсвэл [AI туслахтай ашиглах](ai-assistants.md) хэсгийг үзнэ үү.
- Энэ баримт бичгийг Cove-оос нээх: Command Palette эсвэл Help цэснээс **Cove SDK: Open Documentation** командыг ажиллуулна уу. Энэ нь вэбсайт дээр таны хэлээр, эсвэл офлайн үед Cove дотор суулгаастай англи хувилбарыг нээнэ.
- Бүх аргыг харах: [Лавлах](reference/index.md).
