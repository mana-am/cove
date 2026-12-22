# ტექსტის კოპირება ფოტოდან

`media.photoPicker.pickSingle` ფოტოს არჩევის საშუალებას გაძლევთ, `media.scan.text` კი მასზე გამოსახულ ტექსტს პირდაპირ მოწყობილობაზე კითხულობს. ათიოდე სტრიქონით გვერდის, აბრის თუ ქვითრის ფოტოდან ტექსტს მიიღებთ და დააკოპირებთ.

## რას შექმნით

გაუშვით სკრიპტი და აირჩიეთ ფოტო. ტექსტი ეკრანზე გამოჩნდება და გაცვლის ბუფერში დაკოპირდება.

## რა დაგჭირდებათ

- Cove iPhone-ზე ან iPad-ზე. აპი ეკრანზე გახსნილი უნდა იყოს, რადგან ფოტოს ასარჩევად ფანჯარა იხსნება.
- სისტემური ფანჯარა სკრიპტს მხოლოდ არჩეულ ფოტოს გადასცემს, ამიტომ ნებართვა არ გჭირდებათ. ტექსტი პირდაპირ მოწყობილობაზე იკითხება და ინტერნეტიც არ სჭირდება.

<a id="in-python"></a>

## სკრიპტი Python-ში

შეინახეთ სახელით `Scripts/photo_text.py`.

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

- `pick_single` ფოტოს `~/Cove SDK/Photos`-ში აკოპირებს და აბრუნებს `{path, type, width, height, ...}`-ს. თუ არჩევას გააუქმებთ, დააბრუნებს `None`-ს.
- `scan.text` აბრუნებს `{text, lines}`-ს. თითოეულ სტრიქონს აქვს `text`, `confidence` (0-დან 1-მდე) და `box`, ანუ მდებარეობა სურათზე, ზედა მარცხენა კუთხიდან ათვლილი ფარდობითი კოორდინატებით.
- ფოტოები ხშირად HEIC ფორმატშია. `scan.text` კითხულობს HEIC-ს, JPEG-სა და PNG-ს.

<a id="in-node"></a>

## სკრიპტი Node-ში

შეინახეთ სახელით `Scripts/photo-text.mjs`.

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

## გაშვება

სკრიპტის რედაქტორში შეეხეთ „გაშვებას“ ან ტერმინალში აკრიფეთ შემდეგი ბრძანება.

```sh
python3 Scripts/photo_text.py
```

თუ ფოტო უკვე Cove-ის საქაღალდეშია, ტერმინალიდანაც შეგიძლიათ მისი დამუშავება.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

მიუთითეთ აბსოლუტური მისამართი ან გამოიყენეთ მისამართი Cove-ის საქაღალდის მიმართ (Files-ში On My iPhone › Cove).

## როგორ გააუმჯობესოთ შედეგი

- თუ იცით, რა ენებზეა ტექსტი, მიუთითეთ ენები სასურველი რიგითობით, მაგალითად `languages=["en-US", "zh-Hans"]`. ნაგულისხმევად ენები ავტომატურად ამოიცნობა.
- `level="fast"` უფრო სწრაფია დიდი, მკაფიო ტექსტისთვის. წვრილი შრიფტისთვის ნაგულისხმევი `accurate` უკეთ მუშაობს.
- დატოვეთ მხოლოდ ის სტრიქონები, რომლებიც მოდელმა დამაჯერებლად ამოიცნო: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## სურათის მიღების სხვა გზები

- რამდენიმე ფოტო ერთდროულად — `cove.media.photo_picker.pick(limit=0)` სიას აბრუნებს (0 ნიშნავს, რომ რაოდენობა შეუზღუდავია).
- ახალი ფოტოს გადაღება — `cove.media.camera.take_photo()` პირველად კამერაზე წვდომას მოგთხოვთ.
- დოკუმენტის სკანირება — `cove.media.scan.document()` ხსნის სისტემურ სკანერს, ასწორებს თითოეულ გვერდს და გვერდების სურათების მისამართებს თანმიმდევრობით აბრუნებს. თითოეული მათგანი გადაეცით `scan.text`-ს.
- უახლესი ეკრანის ანაბეჭდი — `cove.media.photo_library.get_latest(limit=1)` უახლეს ფოტოებსა და ეკრანის ანაბეჭდებს არჩევის ფანჯრის გარეშე აბრუნებს. მას მთელ ფოტობიბლიოთეკაზე წვდომა სჭირდება, ამიტომ სისტემა პირველად ნებართვას მოგთხოვთ.
- QR-კოდები და შტრიხკოდები — `cove.media.scan.barcode_in_image(path=...)` მათ სურათიდან კითხულობს.

## შესაძლო პრობლემები

- `needs-foreground` — ასარჩევი ფანჯრისთვის Cove ეკრანზე უნდა იყოს გახსნილი. ფონური მალსახმობიდან ფაილი პირდაპირ გადაეცით `scan.text`-ს. ამ მეთოდს ფანჯარა არ სჭირდება.
- `invalid-input` — მისამართი ფაილზე არ მიუთითებს. გამოიყენეთ აბსოლუტური მისამართი ან მიუთითეთ ის Cove-ის საქაღალდის მიმართ.
- `permission-denied` — ეს შეცდომა მხოლოდ კამერის, დოკუმენტის სკანერის ან `photo_library.get_latest`-ის გამოყენებისას ჩნდება, თუ წვდომა გამორთულია. ჩართეთ Settings › Apps › Cove-ში.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## შემდეგი ნაბიჯები

- მზა `photo_text.py` Cove-ის მაგალითების `cove-sdk` საქაღალდეშია. იქვეა `camera_and_photos.py`, რომელიც ფოტოებს იღებს, სურათს Photos-ში ინახავს და ეკრანის უახლეს ანაბეჭდს პოულობს.
- შეაჯამეთ ან თარგმნეთ ტექსტი. იხილეთ [ბუფერში კოპირებული ტექსტის შეჯამება](summarize-clipboard.md) და [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- შეინახეთ შედეგი შეხსენებად მეთოდით [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- სკანირების ყველა მეთოდი იხილეთ [მედიამეთოდების ცნობარში](../reference/media.md#media.scan.text).
