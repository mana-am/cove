# Як скапіяваць тэкст з фота

`media.photoPicker.pickSingle` дазваляе выбраць фота, а `media.scan.text` распазнае тэкст на ім проста на прыладзе. Дзесяць радкоў кода — і тэкст са здымка старонкі, шыльды або чэка можна скапіяваць.

## Што атрымаецца

Запусціце скрыпт і выберыце фота. Скрыпт выведзе тэкст і скапіюе яго ў буфер абмену.

## Што спатрэбіцца

- Cove, адкрыты на экране iPhone або iPad (выбар фота адбываецца ў асобным акне).
- Сістэма перадае скрыпту толькі выбранае фота, таму дазволы не патрэбныя. Тэкст распазнаецца на прыладзе без інтэрнэту.

<a id="in-python"></a>

## Скрыпт на Python

Захавайце яго як `Scripts/photo_text.py`.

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

- `pick_single` капіюе фота ў `~/Cove SDK/Photos` і вяртае `{path, type, width, height, ...}`. Пры скасаванні вяртае `None`.
- `scan.text` вяртае `{text, lines}`. Кожны радок мае `text`, `confidence` (ад 0 да 1) і `box` з адноснымі каардынатамі ад верхняга левага кута выявы.
- Фота часта захоўваюцца ў HEIC. `scan.text` чытае HEIC, JPEG і PNG.

<a id="in-node"></a>

## Скрыпт на Node

Захавайце яго як `Scripts/photo-text.mjs`.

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

## Запуск

Націсніце Run у рэдактары скрыпта або ўвядзіце ў тэрмінале:

```sh
python3 Scripts/photo_text.py
```

Калі выява ўжо ў папцы Cove, яе можна апрацаваць і з тэрмінала:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Шляхі могуць быць абсалютнымі або адноснымі да папкі Cove («На маім iPhone › Cove» у праграме «Файлы»).

## Як палепшыць вынік

- Калі ведаеце мовы тэксту, пералічыце іх у парадку перавагі, напрыклад `languages=["en-US", "zh-Hans"]`. Па змаўчанні мовы вызначаюцца аўтаматычна.
- `level="fast"` хутчэй апрацоўвае буйны, выразны тэкст. Стандартны рэжым `accurate` лепш падыходзіць для дробнага шрыфту.
- Пакіньце толькі радкі, у якіх мадэль упэўненая: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Іншыя спосабы атрымаць выяву

- Некалькі фота адразу. `cove.media.photo_picker.pick(limit=0)` вяртае спіс (0 азначае, што абмежавання няма).
- Новы здымак. `cove.media.camera.take_photo()` пры першым выкліку запытвае доступ да камеры.
- Сканаванне дакумента. `cove.media.scan.document()` адкрывае сістэмны сканер, выраўноўвае кожную старонку і вяртае шляхі да выяў у парадку старонак. Перадайце кожны шлях у `scan.text`.
- Найноўшы здымак экрана. `cove.media.photo_library.get_latest(limit=1)` вяртае найноўшыя фота і здымкі экрана без акна выбару. Пры першым выкліку сістэма запытвае доступ да ўсёй медыятэкі.
- QR-коды і штрыхкоды. `cove.media.scan.barcode_in_image(path=...)` чытае іх з выявы.

## Што можа пайсці не так

- `needs-foreground` — для выбару фота Cove мусіць быць адкрыты на экране. Пры фонавым запуску з «Каманд» перадайце файл і выклічце толькі `scan.text`, якому акно не патрэбнае.
- `invalid-input` — шлях не вядзе да файла. Укажыце абсалютны шлях або шлях адносна папкі Cove.
- `permission-denied` — доступ быў адключаны. Гэта датычыцца толькі камеры, сканера дакументаў і `photo_library.get_latest`. Уключыце доступ у раздзеле «Налады › Праграмы › Cove».

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Што далей

- Гатовы скрыпт `photo_text.py` ёсць у папцы `cove-sdk` у прыкладах Cove. Скрыпт `camera_and_photos.py` з той жа папкі робіць здымак, захоўвае выяву ў «Фота» і знаходзіць найноўшы здымак экрана.
- Сцісніце або перакладзіце тэкст. Глядзіце [Кароткі змест тэксту з буфера абмену](summarize-clipboard.md) і [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Захавайце вынік як напамін з дапамогай [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Усе метады сканавання ёсць у [даведніку па media](../reference/media.md#media.scan.text).
