# Kopiatu argazki bateko testua

`media.photoPicker.pickSingle` metodoarekin argazki bat hauta dezakezu, eta `media.scan.text` metodoak bertako testua irakurtzen du gailuan. Hamar bat lerroko script batekin, orri, kartel edo ordainagiri baten argazkitik kopiatzeko moduko testua lor dezakezu.

## Zer egingo duzu?

Exekutatu scripta eta hautatu argazkia. Scriptak argazkiko testua inprimatu eta arbelean kopiatuko du.

## Zer behar duzu?

- Cove iPhone edo iPad gailuaren pantailan irekita, argazki-hautatzaileak leiho bat behar duelako.
- Sistemak zuk hautatutako argazkia bakarrik partekatzen du, baimenik eskatu gabe. Testua gailuan bertan irakurtzen da, sarera konektatu gabe.

<a id="in-python"></a>

## Scripta Pythonen

Gorde `Scripts/photo_text.py` izenarekin.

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

- `pick_single` metodoak argazkia `~/Cove SDK/Photos` karpetan kopiatzen du eta `{path, type, width, height, ...}` itzultzen du. Hautaketa bertan behera uzten baduzu, `None` itzultzen du.
- `scan.text` metodoak `{text, lines}` itzultzen du. Lerro bakoitzak `text`, `confidence` (0tik 1era) eta `box` ditu. Azken horrek lerroa irudian non dagoen adierazten du, goiko ezkerreko izkinatik neurtutako zatikizko koordenatuen bidez.
- Argazkiak HEIC formatuan egon ohi dira. `scan.text` metodoak HEIC, JPEG eta PNG irakurtzen ditu.

<a id="in-node"></a>

## Scripta Node-n

Gorde `Scripts/photo-text.mjs` izenarekin.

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

## Exekutatu scripta

Sakatu Run scriptaren editorean, edo idatzi terminalean:

```sh
python3 Scripts/photo_text.py
```

Argazkia dagoeneko Cove-ren karpetan baduzu, zuzenean erabil dezakezu terminaletik:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Bideak absolutuak edo Cove-ren karpetarekiko erlatiboak izan daitezke (On My iPhone › Cove, Files aplikazioan).

## Emaitza hobeak lortzeko

- Hizkuntzak ezagutzen badituzu, eman lehentasunaren arabera ordenatuta: `languages=["en-US", "zh-Hans"]`. Lehenespenez, automatikoki detektatzen dira.
- `level="fast"` azkarragoa da testua handia eta argia denean. Letra txikirako, lehenetsitako `accurate` aukera hobea da.
- Gorde modeloak ziurtasun nahikoarekin irakurri dituen lerroak bakarrik: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Irudia lortzeko beste modu batzuk

- Hainbat argazki batera hautatzeko, erabili `cove.media.photo_picker.pick(limit=0)`. Zerrenda bat itzultzen du (0k mugarik ez dagoela adierazten du).
- Argazki berri bat egiteko, erabili `cove.media.camera.take_photo()`. Kamerarako baimena lehen aldian eskatzen du.
- Dokumentu bat eskaneatzeko, `cove.media.scan.document()` metodoak sistemaren eskaneatzailea irekitzen du, orri bakoitza zuzentzen du eta orrien irudi-fitxategien bideak ordenan itzultzen ditu. Pasatu bakoitza `scan.text` metodoari.
- Azken pantaila-argazkia lortzeko, erabili `cove.media.photo_library.get_latest(limit=1)`. Hautatzailerik ireki gabe itzultzen ditu azken argazkiak eta pantaila-argazkiak. Fototeka osorako sarbidea behar duenez, sistemak baimena lehen aldian eskatuko dizu.
- QR kodeak eta barra-kodeak irudi batetik irakurtzeko, erabili `cove.media.scan.barcode_in_image(path=...)`.

## Sor daitezkeen arazoak

- `needs-foreground` jaso duzu hautatzaileak Cove pantailan behar duelako. Atzeko planoko lasterbide batetik, pasatu fitxategia zuzenean `scan.text` metodoari. Metodo horrek ez du leihorik behar.
- `invalid-input` jaso duzu bideak ez duelako fitxategi batera eramaten. Eman bide absolutua edo Cove-ren karpetarekiko erlatiboa.
- `permission-denied` jaso dezakezu kameraren, dokumentu-eskaneatzailearen edo `photo_library.get_latest` metodoaren baimena desgaituta badago. Aktibatu Settings › Apps › Cove atalean.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Hurrengo urratsak

- Probatu Cove-ren adibideetako `cove-sdk` karpetako `photo_text.py`. Karpeta bereko `camera_and_photos.py` scriptak argazki bat egiten du, irudi bat Photos aplikazioan gordetzen du eta azken pantaila-argazkia bilatzen du.
- Laburtu edo itzuli testua. [Laburtu arbeleko testua](summarize-clipboard.md) eta [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Gorde emaitza oroigarri gisa. [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Ikusi eskaneatzeko metodo guztiak. [media erreferentzia](../reference/media.md#media.scan.text).
