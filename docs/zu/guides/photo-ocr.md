# Kopisha umbhalo osesithombeni

I-`media.photoPicker.pickSingle` ikuvumela ukhethe isithombe. I-`media.scan.text` ifunda umbhalo waso kudivayisi. Ngemigqa eyishumi yekhodi, ungathola umbhalo ongawukopisha esithombeni sekhasi, sophawu noma serisidi.

## Ozokwakha

Qalisa iskripthi bese ukhetha isithombe. Iskripthi sibonisa umbhalo waso bese siwukopishela ebhodini lokunamathisela.

## Okudingayo

- I-Cove evuliwe esikrinini se-iPhone noma se-iPad, ngoba isikhethi sezithombe sivuleka ewindini.
- Isikhethi sesistimu sabelana ngesithombe osikhethile kuphela, ngakho asidingi mvume. Umbhalo ufundwa kudivayisi, ngakho i-inthanethi ayidingeki.

<a id="in-python"></a>

## Iskripthi se-Python

Sigcine njenge-`Scripts/photo_text.py`.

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

- I-`pick_single` ikopishela isithombe ku-`~/Cove SDK/Photos` bese ibuyisa `{path, type, width, height, ...}`. Ibuyisa i-`None` uma ukhansela.
- I-`scan.text` ibuyisa `{text, lines}`. Umugqa ngamunye une-`text`, i-`confidence` (kusukela ku-0 kuya ku-1) ne-`box`, echaza indawo yawo ngezingxenyana ezikalwa kusukela ekhoneni eliphezulu kwesokunxele.
- Izithombe zivame ukuba ngefomethi ye-HEIC. I-`scan.text` ifunda i-HEIC, i-JPEG ne-PNG.

<a id="in-node"></a>

## Iskripthi se-Node

Sigcine njenge-`Scripts/photo-text.mjs`.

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

## Qalisa iskripthi

Thepha u-Run esihleleni seskripthi noma ufake lo myalo kutheminali.

```sh
python3 Scripts/photo_text.py
```

Ungasebenzisa netheminali uma isithombe sesivele sikufolda ye-Cove.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Sebenzisa umzila ogcwele wefayela noma umzila oqala kufolda ye-Cove (On My iPhone › Cove ku-Files).

## Ukuthola imiphumela engcono

- Uma uzazi izilimi, zinikeze ngokulandelana ozikhethayo, njengokuthi `languages=["en-US", "zh-Hans"]`. Ngokuzenzakalela, ziyatholwa.
- I-`level="fast"` iyashesha uma umbhalo umkhulu futhi ucacile. Okuzenzakalelayo okuthi `accurate` kungcono kumbhalo omncane.
- Gcina kuphela imigqa imodeli eqiniseka ngayo nge-`[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Ezinye izindlela zokuthola isithombe

- Ukuze ukhethe izithombe eziningi ngesikhathi esisodwa, i-`cove.media.photo_picker.pick(limit=0)` ibuyisa uhlu (u-0 usho ukuthi awukho umkhawulo).
- Ukuze uthathe isithombe esisha, sebenzisa i-`cove.media.camera.take_photo()`. Icela imvume yekhamera okokuqala.
- Ukuze uskene idokhumenti, i-`cove.media.scan.document()` ivula isithwebuli sesistimu, iqondise ikhasi ngalinye bese ibuyisa imizila yezithombe zamakhasi ngokulandelana. Dlulisela umzila ngamunye ku-`scan.text`.
- Ukuze uthole isithombe-skrini sakamuva, i-`cove.media.photo_library.get_latest(limit=1)` ibuyisa izithombe nezithombe-skrini zakamuva ngaphandle kwesikhethi. Idinga ukufinyelela kuyo yonke ilabhulali yezithombe, ngakho isistimu icela imvume okokuqala.
- I-`cove.media.scan.barcode_in_image(path=...)` ifunda amakhodi e-QR namabhakhodi esithombeni.

## Okungase kungahambi kahle

- `needs-foreground` isho ukuthi isikhethi sidinga i-Cove esikrinini. Uma usebenzisa isinqamuleli esisebenza ngemuva, dlulisela ifayela ku-`scan.text` kuphela, ngoba yona ayidingi iwindi.
- `invalid-input` isho ukuthi umzila awukhombi ifayela. Sebenzisa umzila ogcwele noma oqala kufolda ye-Cove.
- `permission-denied` ivela kuphela uma imvume yekhamera, yesithwebuli samadokhumenti noma ye-`photo_library.get_latest` ivaliwe. Yivule ku-Settings › Apps › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Ongakwenza ngokulandelayo

- Zama i-`photo_text.py` kufolda ethi `cove-sdk` ku-Examples ye-Cove. I-`camera_and_photos.py` ekuyo ithatha isithombe, igcine isithombe ku-Photos bese ithola isithombe-skrini sakamuva.
- Fingqa noma uhumushe umbhalo. Bheka [Fingqa umbhalo osebhodini lokunamathisela](summarize-clipboard.md) ne-[ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Gcina umphumela njengesikhumbuzi nge-[pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Bheka yonke imisebenzi yokuskena [encwadini yereferensi ye-media](../reference/media.md#media.scan.text).
