# Պատճենեք լուսանկարի տեքստը

`media.photoPicker.pickSingle`-ով ընտրում եք լուսանկարը, իսկ `media.scan.text`-ը ճանաչում է դրա տեքստը հենց սարքում։ Մոտ տասը տող կոդով կարող եք էջի, ցուցանակի կամ կտրոնի լուսանկարից ստանալ պատճենման համար պատրաստ տեքստ։

## Ինչ եք ստեղծելու

Գործարկեք սկրիպտը և ընտրեք լուսանկար։ Սկրիպտը կտպի ճանաչված տեքստը և կպատճենի այն փոխանակման բուֆերում։

## Ինչ է անհրաժեշտ

- Cove-ը՝ iPhone-ի կամ iPad-ի էկրանին բաց վիճակում (լուսանկար ընտրելու համար պատուհան է բացվում)։
- Թույլտվություն պետք չէ։ Լուսանկարների համակարգային ընտրիչը փոխանցում է միայն ձեր ընտրած լուսանկարը։ Ինտերնետ էլ պետք չէ, քանի որ տեքստը ճանաչվում է հենց սարքում։

<a id="in-python"></a>

## Սկրիպտը Python-ով

Պահեք որպես `Scripts/photo_text.py`։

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

- `pick_single`-ը պատճենում է լուսանկարը `~/Cove SDK/Photos` պանակում և վերադարձնում `{path, type, width, height, ...}`։ Եթե չեղարկեք, այն կվերադարձնի `None`։
- `scan.text`-ը վերադարձնում է `{text, lines}`։ Յուրաքանչյուր տող ունի `text`, `confidence` (0-ից 1) և `box`, որը ցույց է տալիս տողի դիրքը՝ նկարի վերին ձախ անկյունից հաշվված հարաբերական կոորդինատներով։
- Լուսանկարները հաճախ HEIC ձևաչափով են։ `scan.text`-ը կարդում է HEIC, JPEG և PNG պատկերները։

<a id="in-node"></a>

## Սկրիպտը Node-ով

Պահեք որպես `Scripts/photo-text.mjs`։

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

## Գործարկում

Սկրիպտի խմբագրիչում հպեք «Գործարկել» կոճակին կամ տերմինալում մուտքագրեք՝

```sh
python3 Scripts/photo_text.py
```

Եթե նկարն արդեն Cove-ի պանակում է, կարող եք այն մշակել նաև տերմինալից։

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Ուղիները կարող են լինել բացարձակ կամ հարաբերական՝ Cove-ի պանակի նկատմամբ (Files հավելվածում՝ On My iPhone › Cove)։

## Ինչպես բարելավել արդյունքը

- Եթե գիտեք լեզուները, նշեք դրանք ըստ նախապատվության՝ `languages=["en-US", "zh-Hans"]`։ Լռելյայն դրանք որոշվում են ինքնաշխատ։
- `level="fast"`-ն ավելի արագ է խոշոր, հստակ տեքստի դեպքում։ Լռելյայն `accurate`-ը ավելի հարմար է մանր տառերի համար։
- Պահեք միայն այն տողերը, որոնց ճանաչման հարցում մոդելը բավական վստահ է՝ `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`։

## Նկար ստանալու այլ եղանակներ

- Միանգամից մի քանի լուսանկար ընտրելու համար օգտագործեք `cove.media.photo_picker.pick(limit=0)`։ Այն վերադարձնում է ցուցակ (0-ն նշանակում է, որ քանակի սահմանափակում չկա)։
- Նոր լուսանկար անելու համար օգտագործեք `cove.media.camera.take_photo()`։ Առաջին անգամ այն տեսախցիկի թույլտվություն է խնդրում։
- Փաստաթուղթ սկանավորելու համար օգտագործեք `cove.media.scan.document()`։ Այն բացում է համակարգային սկաները, ուղղում յուրաքանչյուր էջի պատկերը և հերթականությամբ վերադարձնում էջերի պատկերների ուղիները։ Յուրաքանչյուր ուղի փոխանցեք `scan.text`-ին։
- Վերջին էկրանակադրը գտնելու համար օգտագործեք `cove.media.photo_library.get_latest(limit=1)`։ Այն վերադարձնում է վերջին լուսանկարներն ու էկրանակադրերը՝ առանց ընտրիչ բացելու։ Դրա համար անհրաժեշտ է ամբողջ լուսադարանի հասանելիություն, որը համակարգը խնդրում է առաջին անգամ։
- QR կոդերն ու շտրիխ կոդերը նկարից կարդում է `cove.media.scan.barcode_in_image(path=...)`-ը։

## Հնարավոր խնդիրներ

- `needs-foreground` — ընտրիչը գործելու համար Cove-ը պետք է բաց լինի էկրանին։ Ֆոնային արագ հրամանից փոխանցեք ֆայլը և կանչեք միայն `scan.text`-ը, որը պատուհան չի պահանջում։
- `invalid-input` — ուղին ֆայլ չի մատնանշում։ Օգտագործեք բացարձակ ուղի կամ Cove-ի պանակի նկատմամբ հարաբերական ուղի։
- `permission-denied` — տեսախցիկի, փաստաթղթերի սկաների կամ `photo_library.get_latest`-ի հասանելիությունն անջատված է։ Միացրեք «Կարգավորումներ › Հավելվածներ › Cove» բաժնում։

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Հաջորդ քայլերը

- Պատրաստի օրինակ՝ `photo_text.py`-ը Cove-ի օրինակների `cove-sdk` պանակում։ Նույն պանակի `camera_and_photos.py`-ը լուսանկարում է, նկար է պահում Photos-ում և գտնում վերջին էկրանակադրը։
- Ամփոփեք կամ թարգմանեք տեքստը։ Տե՛ս [Ամփոփեք պատճենված տեքստը](summarize-clipboard.md) և [ai.translate.translate](../reference/ai.md#ai.translate.translate)։
- Պահեք արդյունքը որպես հիշեցում՝ [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder)։
- Սկանավորման բոլոր մեթոդները՝ [media տեղեկատուում](../reference/media.md#media.scan.text)։
