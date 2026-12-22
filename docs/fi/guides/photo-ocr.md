# Kopioi teksti kuvasta

Valitse kuva metodilla `media.photoPicker.pickSingle` ja tunnista sen teksti laitteella metodilla `media.scan.text`. Kymmenrivinen skripti poimii sivun, kyltin tai kuitin kuvasta kopioitavan tekstin.

## Mitä teet

Aja skripti ja valitse kuva. Skripti tulostaa tekstin ja kopioi sen leikepöydälle.

## Mitä tarvitset

- Cove iPhonessa tai iPadissa auki näytöllä, sillä kuvanvalitsin avautuu ikkunaan.
- Järjestelmän kuvanvalitsin jakaa vain valitsemasi kuvan, joten käyttöoikeuksia ei tarvita. Teksti tunnistetaan laitteella ilman verkkoyhteyttä.

<a id="in-python"></a>

## Skripti Pythonilla

Tallenna skripti nimellä `Scripts/photo_text.py`.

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

- `pick_single` kopioi kuvan kansioon `~/Cove SDK/Photos` ja palauttaa `{path, type, width, height, ...}`. Jos peruutat valinnan, se palauttaa arvon `None`.
- `scan.text` palauttaa `{text, lines}`. Jokaisella rivillä on teksti `text`, varmuusarvo `confidence` (0–1) ja sijainti `box`, joka ilmoitetaan suhteellisina koordinaatteina kuvan vasemmasta yläkulmasta.
- Kuvat ovat usein HEIC-muodossa. `scan.text` lukee HEIC-, JPEG- ja PNG-kuvia.

<a id="in-node"></a>

## Skripti Nodella

Tallenna skripti nimellä `Scripts/photo-text.mjs`.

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

## Aja skripti

Napauta editorissa Suorita tai kirjoita päätteeseen seuraava komento.

```sh
python3 Scripts/photo_text.py
```

Voit käsitellä päätteessä myös Coven kansiossa jo olevan kuvan.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Polut voivat olla absoluuttisia tai suhteessa Coven kansioon (Tiedostot-apissa Omassa iPhonessa › Cove).

## Parempia tuloksia

- Jos tiedät kielet, anna ne haluamassasi järjestyksessä, esimerkiksi `languages=["en-US", "zh-Hans"]`. Oletuksena kielet tunnistetaan automaattisesti.
- `level="fast"` nopeuttaa suuren ja selkeän tekstin tunnistusta. Oletusasetus `accurate` toimii paremmin pienellä tekstillä.
- Säilytä vain riittävän varmasti tunnistetut rivit lausekkeella `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Muita tapoja hankkia kuva

- Valitse useita kuvia kerralla. `cove.media.photo_picker.pick(limit=0)` palauttaa listan (0 tarkoittaa, ettei määrää ole rajattu).
- Ota uusi kuva. `cove.media.camera.take_photo()` pyytää ensimmäisellä kerralla kameran käyttöoikeutta.
- Skannaa asiakirja. `cove.media.scan.document()` avaa järjestelmän asiakirjaskannerin, suoristaa sivut ja palauttaa sivukuvien polut järjestyksessä. Anna kukin polku metodille `scan.text`.
- Hae uusin näyttökuva. `cove.media.photo_library.get_latest(limit=1)` palauttaa uusimmat kuvat ja näyttökuvat ilman valitsinta. Se tarvitsee koko kuvakirjaston käyttöoikeuden, jota järjestelmä pyytää ensimmäisellä kerralla.
- Lue QR- ja viivakoodeja kuvasta metodilla `cove.media.scan.barcode_in_image(path=...)`.

## Mahdolliset ongelmat

- `needs-foreground` – valitsin vaatii Coven auki näytöllä. Anna taustalla ajettavalle pikakomennolle tiedosto ja kutsu pelkkää `scan.text`-metodia, joka toimii ilman ikkunaa.
- `invalid-input` – polku ei osoita tiedostoon. Polut voivat olla absoluuttisia tai suhteessa Coven kansioon.
- `permission-denied` voi ilmetä vain kameran, asiakirjaskannerin tai `photo_library.get_latest`-metodin yhteydessä, jos käyttöoikeus on poistettu. Ota se käyttöön kohdassa Asetukset › Apit › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Seuraavaksi

- Valmis `photo_text.py` löytyy Coven esimerkkien `cove-sdk`-kansiosta. Saman kansion `camera_and_photos.py` ottaa kuvan, tallentaa kuvan Kuvat-appiin ja etsii uusimman näyttökuvan.
- Tiivistä tai käännä teksti. Katso [Tiivistä leikepöydän teksti](summarize-clipboard.md) ja [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Tallenna tulos muistutuksena metodilla [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Kaikki skannausmetodit löytyvät [media-nimiavaruuden dokumentaatiosta](../reference/media.md#media.scan.text).
