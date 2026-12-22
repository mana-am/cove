# Фотодағы мәтінді көшіру

`media.photoPicker.pickSingle` фотосуретті таңдауға мүмкіндік береді, ал `media.scan.text` ондағы мәтінді құрылғының өзінде оқиды. Он жолдық скриптпен беттегі, маңдайшадағы немесе түбіртектегі жазуды көшіріп алуға болады.

## Не жасайсыз

Скриптті іске қосып, фотоны таңдаңыз. Скрипт мәтінді экранға шығарып, алмасу буферіне көшіреді.

## Не қажет

- iPhone немесе iPad экранында ашық тұрған Cove. Фото таңдау үшін терезе қажет.
- Жүйелік таңдау терезесі скриптке тек өзіңіз таңдаған фотоны береді, сондықтан рұқсат сұралмайды. Мәтін құрылғының өзінде оқылады, интернет қажет емес.

<a id="in-python"></a>

## Python скрипті

`Scripts/photo_text.py` деп сақтаңыз.

```python
import sys

import cove

photo = cove.media.photo_picker.pick_single(type="image")
if photo is None:
    sys.exit("No photo picked.")

result = cove.media.scan.text(path=photo["path"])
if not result["text"]:
    sys.exit("No text found in the photo.")

print(result["text"])
cove.copy(text=result["text"])
cove.ui.toast(text=f"Copied {len(result['lines'])} lines", style="success")
```

- `pick_single` фотоны `~/Cove SDK/Photos` қалтасына көшіріп, `{path, type, width, height, ...}` мәнін қайтарады. Бас тартсаңыз, `None` қайтарады.
- `scan.text` нәтижесі — `{text, lines}`. Әр жолда `text`, 0 мен 1 аралығындағы `confidence` және суреттің жоғарғы сол жақ бұрышынан бастап үлеспен берілген орнын көрсететін `box` бар.
- Фотолар көбіне HEIC пішімінде болады. `scan.text` HEIC, JPEG және PNG пішімдерін оқиды.

<a id="in-node"></a>

## Node скрипті

`Scripts/photo-text.mjs` деп сақтаңыз.

```js
import { data, media, ui } from 'cove';

const photo = await media.photoPicker.pickSingle({ type: 'image' });
if (!photo) {
  console.error('No photo picked.');
  process.exit(1);
}

const result = await media.scan.text({ path: photo.path });
if (!result.text) {
  console.error('No text found in the photo.');
  process.exit(1);
}

console.log(result.text);
await data.clipboard.write({ text: result.text });
await ui.toast({ text: `Copied ${result.lines.length} lines`, style: 'success' });
```

## Іске қосу

Редакторда «Іске қосу» түймесін түртіңіз немесе терминалға мына пәрменді енгізіңіз:

```sh
python3 Scripts/photo_text.py
```

Cove қалтасында тұрған суретті терминалдан да оқуға болады:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Файл жолы абсолютті немесе Cove қалтасына қатысты болады. Ол «Файлдар» қолданбасында «Менің iPhone құрылғымда › Cove» жолында орналасқан.

## Нәтижені жақсарту

- Мәтіннің тілдерін білсеңіз, оларды басымдық ретімен беріңіз: `languages=["en-US", "zh-Hans"]`. Әдепкіде тілдер автоматты түрде анықталады.
- Ірі әрі анық мәтінге `level="fast"` жылдамырақ. Ұсақ жазуға әдепкі `accurate` режимі қолайлы.
- Модель сенімді таныған жолдарды ғана қалдыруға болады: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Сурет алудың басқа жолдары

- Бірнеше фото таңдау үшін `cove.media.photo_picker.pick(limit=0)` қолданыңыз. Ол тізім қайтарады, ал 0 шектеудің жоқ екенін білдіреді.
- Жаңа фото түсіру үшін `cove.media.camera.take_photo()` қолданыңыз. Алғашқы жолы камераға рұқсат сұралады.
- Құжатты сканерлеу үшін `cove.media.scan.document()` қолданыңыз. Ол жүйелік сканерді ашып, әр бетті түзетеді де, сурет файлдарының жолдарын ретімен қайтарады. Әр жолды `scan.text` әдісіне беріңіз.
- Соңғы скриншотты алу үшін `cove.media.photo_library.get_latest(limit=1)` қолданыңыз. Ол соңғы фотолар мен скриншоттарды таңдау терезесін ашпай қайтарады. Бүкіл фотомедиатекаға қол жеткізу керек болғандықтан, жүйе алғаш рет рұқсат сұрайды.
- Суреттегі QR кодтар мен штрихкодтарды `cove.media.scan.barcode_in_image(path=...)` оқиды.

## Қате шықса

- `needs-foreground` — фото таңдау үшін Cove экранда ашық тұруы керек. Фондық пәрменнен файлды тікелей беріп, терезе қажет етпейтін `scan.text` әдісін ғана шақырыңыз.
- `invalid-input` — көрсетілген жол файлға апармайды. Абсолютті жолды немесе Cove қалтасына қатысты жолды қолданыңыз.
- `permission-denied` — камераға, құжат сканеріне немесе `photo_library.get_latest` әдісіне рұқсат өшірілген. Оны «Реттеулер › Қолданбалар › Cove» бөлімінен қосыңыз.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Келесі қадамдар

- Дайын `photo_text.py` нұсқасын Cove мысалдарының `cove-sdk` қалтасынан табасыз. Сол жердегі `camera_and_photos.py` фото түсіреді, суретті «Фотолар» қолданбасына сақтайды және соңғы скриншотты табады.
- Мәтінді қысқаша мазмұндаңыз немесе аударыңыз. [Алмасу буферіндегі мәтінді қысқарту](summarize-clipboard.md), [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Нәтижені еске салғыш ретінде сақтаңыз. [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Сканерлеудің барлық әдісін [media анықтамалығынан](../reference/media.md#media.scan.text) қараңыз.
