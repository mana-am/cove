# Başlanğıc

İlk Cove SDK skriptiniz bir neçə dəqiqə çəkir: o, bildiriş göndərir və ucadan salam deyir. Sizə Cove-dan başqa heç nə lazım deyil: `cove` modulu (skriptlərinizin danışdığı Cove hissəsi) daxili olaraq quraşdırılıb, ona görə də heç nə yükləməyə ehtiyac yoxdur.

## Python

Cove-da açdığınız istənilən qovluqda `hello.py` adlı fayl yaradın:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Redaktorun yuxarı sağ küncündə ▶ (Run) düyməsinə basın və ya Cove-un terminalında `python3 hello.py` yazın. İlk dəfə iOS Cove-un bildiriş göndərib-göndərməyəcəyini soruşur: İcazə ver seçiminə toxunun. Bundan sonra bildiriş görünür və cihazınız "Hello from Cove" deyir.

Python-da hər çağırış bitənə qədər gözləyir və nəticəni qaytarır. Adlarda alt xəttdən istifadə olunur və hər parametr (çağırışa verdiyiniz dəyər) adlandırılır: `title="..."`.

### Cove Python və Linux Python

Cove-a iki Python mühiti daxildir və `cove` modulu hər ikisində işləyir:

- **Cove Python (`python3`, `pip`, ▶ Run düyməsi, notebook-lar və Qısa Yollar)**: tətbiqin daxilində yerli olaraq işləyən Python 3.14. Millisaniyələr ərzində işə düşür, NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` və `apple_fm_sdk` daxili olaraq quraşdırılmış halda oflayn işləyir və `pip install` ilə xalis Python paketlərini quraşdırmağa imkan verir.
- **Linux Python (`python3-linux`, `pip-linux` və ya `COVE_PYTHON_DISABLE=1`)**: Cove-un terminal mühitindəki tam Linux Python. Paket yerli C/Rust kompilyasiyası və ya Linux sistem kitabxanaları tələb etdikdə, yaxud Cove-un qovluqlarından kənardakı fayllarla işləyərkən ondan istifadə edin.

## JavaScript və TypeScript

`hello.mjs` adlı fayl yaradın:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (Run) düyməsinə basın və ya terminalda `node hello.mjs` yazın. Node-da hər çağırış Promise qaytarır: bu, JavaScript-in "cavab bir az sonra gəlir" demək üsuludur. Onu gözləmək üçün çağırışın qarşısına `await` yazın. Parametrlər bir obyektdir: `{ title: '...' }`. `.mjs` sonluğu faylın yuxarısında `await` istifadə etməyə imkan verir. `.js` faylında isə `async` funksiyası daxilində `const { notify } = require('cove')` istifadə edin. TypeScript-ə üstünlük verirsiniz? Faylı `hello.ts` adlandırın: Cove onu olduğu kimi işə salır və redaktor hər metodun tipini bilir.

## Terminal

Cove-un terminalındakı istənilən proqram `cove call` ilə SDK-dan istifadə edə bilər, buna görə də Bash, PHP, Ruby və Linux proqramlarından da işləyir:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` metodun tam adını və onun parametrlərini JSON (mətn kimi yazılmış məlumat, məsələn `{"text":"Hi"}`) şəklində qəbul edir və nəticəni JSON kimi çap edir. Nəticə olmadıqda (`null`, məsələn Ləğv et-dən sonra) heç nə çap etmir. `cove methods` hər metodu və hazırda istifadə oluna bilib-bilmədiyini siyahılayır.

## Sual verin

Dialoqlar da eyni şəkildə işləyir. Bu skript adınızı soruşur və sizi salamlayır:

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

Ləğv et seçiminə toxunduqda çağırış Python-da `None`, Node-da isə `null` qaytarır. Bu, xəta deyil.

## Bir şey səhv getdikdə

İşləməyən çağırış səbəbini göstərən kodla xəta qaldırır:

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

Ən çox rast gəlinən kodlar: `permission-denied` (icazəyə yox dediniz; bunu Ayarlar › Tətbiqlər › Cove bölməsində dəyişin) və `needs-foreground` (metod ekranda nə isə göstərir, buna görə də Cove açıq olmalıdır). Hər kod sadə sözlərlə və nə etməli olduğunuzla birlikdə: [Bir şey səhv getdikdə](troubleshooting.md).

## İşə salmağa hazır nümunələr

Cove SDK-nın hər bir hissəsi üçün qısa nümunə skriptlərlə gəlir. Cove-da **File › Open Examples** seçin (və ya Cove-un ikonuna toxunub saxlayın və **Examples & Courses** seçin), `cove-sdk` qovluğunu açın, bir fayl açın və ▶ basın. [Nümunələr](examples.md) hamısını, hər birinin nə etdiyini və istəyə biləcəyi icazəni siyahılayır.

- `hello_device.py`: yuxarıdakı skriptlər bir faylda: cihaz məlumatı, hiss edə biləcəyiniz toxunuş, ucadan deyilən cümlə.
- `dialogs.py`: mətn sahələri, siyahılar, tarixlər, xəbərdarlıqlar və bannerlər.
- `notifications.py`: toxunduğunuzda skripti yenidən işə salan düyməli bildiriş.
- `device_status.sh`: eyni şey bash-dan, `cove call` və `jq` ilə.

Hər bir nümunə cihazda olmayan funksiyanı (simulyatorda kamera yoxdur) qısa mesajla idarə edir, beləliklə hamısını işə sala bilərsiniz.

## Növbəti addımlar

- Əsas ekran vidceti yaradın: [Su vidceti](guides/water-widget.md).
- Hər səhər bugünkü tədbirləri əldə edin: [Səhər gündəliyi](guides/morning-agenda.md).
- Qısa Yollar və ya Siri-dən skript işə salın: [Qısa Yollar](guides/shortcuts.md).
- Apple-ın öz Python paketi ilə, Mac-dakı eyni kodla Apple-ın cihazdaxili modeli ilə danışın: [Apple-ın Python paketi (apple_fm_sdk)](apple-foundation-models.md).
- AI köməkçisinin sizin üçün skriptlər yazmasına icazə verin: Command Palette-dən **Cove SDK: Add Instructions for AI to This Project** əmrini işə salın və ya baxın: [AI köməkçiləri ilə istifadə](ai-assistants.md).
- Bu sənədləri Cove-dan açın: Command Palette-dən və ya Help menyusundan **Cove SDK: Open Documentation** əmrini işə salın. Bu, onları vebsaytda öz dilinizdə, oflayn olduğunuzda isə Cove-un daxilinə yerləşdirilmiş ingiliscə nüsxədə açır.
- Bütün metodlara baxın: [İstinad](reference/index.md).
