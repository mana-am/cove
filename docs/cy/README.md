# Cove SDK

Gwnewch i'ch iPhone neu iPad wneud pethau gydag ychydig linellau o god: nodyn atgoffa bob bore, teclyn gyda botwm, y testun mewn llun. Mae Cove SDK wedi'i adeiladu i mewn i Cove. Does dim byd i'w osod, mae'n gweithio all-lein, ac mae'r un peth yn Python, Node a'r derfynell.

## Beth allwch chi ei wneud

Mae pob un o'r rhain yn rysáit fer gyda'r sgript gyfan, yn barod i'w chopïo.

- **[Teclyn gyda botwm](guides/water-widget.md)**: Cyfrwch wydrau o ddŵr o'ch Sgrin Gartref, heb agor Cove.
- **[Eich diwrnod mewn un hysbysiad](guides/morning-agenda.md)**: Digwyddiadau heddiw o'ch calendr, bob bore.
- **[Testun o lun](guides/photo-ocr.md)**: Dewiswch lun a chopïwch y testun sydd ynddo.
- **[Crynhowch yr hyn a gopïoch](guides/summarize-clipboard.md)**: AI ar y ddyfais gan Apple, am ddim ac yn breifat.
- **[Cadw tudalen we](guides/save-web-page.md)**: Cadwch unrhyw erthygl fel Markdown glân.
- **[Safari a'r Ddalen Rhannu](guides/safari-and-share.md)**: Rhedwch sgriptiau defnyddiwr yn Safari ac anfonwch dudalennau, testun neu luniau i Cove.
- **[Ei redeg o Llwybrau Byr neu Siri](guides/shortcuts.md)**: Pasiwch fewnbwn i mewn a chael canlyniad yn ôl.
- **[Ble ydw i, a'r tywydd](guides/location-weather.md)**: Eich cyfeiriad, y rhagolygon a choffi gerllaw.
- **[Enghreifftiau parod](examples.md)**: Eisoes ar eich dyfais. Agorwch un a phwyswch Rhedeg.

## Eich sgript gyntaf

Mae hyn yn cymryd llai na munud. Agorwch Cove, crëwch ffeil newydd o'r enw `hello.py` (neu `hello.mjs` ar gyfer Node), a gludwch hyn:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
```

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
```

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
```

Pwyswch ▶ (Rhedeg) ar y dde uchaf yn y golygydd. Y tro cyntaf, mae iOS yn gofyn a gaiff Cove anfon hysbysiadau: tapiwch Caniatáu. Mae hysbysiad yn ymddangos, ac mae eich dyfais yn dweud helo.

Dyna'r cyfan yw galwad SDK: enw, fel `notify`, ac ychydig o werthoedd, fel y teitl. Mae [Cychwyn arni](getting-started.md) yn mynd un cam ymhellach, gyda chwestiwn ac ateb.

## Beth all ei wneud

- Hysbysiadau, teclynnau Sgrin Gartref, Gweithgareddau Byw a chwilio Spotlight.
- Eich calendrau, nodiadau atgoffa a chysylltiadau, eich lleoliad, mapiau, larymau ac amseryddion, y tywydd ac Iechyd.
- Lluniau a'r camera, darllen testun a chodau QR, siarad a gwrando, chwarae a recordio sain.
- Y clipfwrdd, y Gadwyn Allweddi ar gyfer cyfrineiriau ac allweddi, y dewiswr ffeiliau ac iCloud Drive.
- Rhybuddion, rhestrau, dewisyddion dyddiad, rhagolygon ffeiliau a thudalennau we, ar y sgrin.
- Llwybrau Byr a Siri, dolenni sy'n rhedeg eich sgriptiau, ac AI a chyfieithu ar y ddyfais gan Apple.

Mae popeth yn rhedeg ar eich dyfais. Does gan Cove ddim gweinydd yn y canol: nid yw eich calendr, lluniau na lleoliad byth yn gadael eich iPhone neu iPad oni bai bod eich sgript eich hun yn eu hanfon i rywle.

## Geiriau y byddwch chi'n eu gweld

- **Dull**: un peth y gall yr SDK ei wneud, fel `pim.calendar.getEvents` (darllen digwyddiadau calendr). Y rhan cyn y dot olaf yw ei grŵp: `pim` ar gyfer data personol, `media` ar gyfer lluniau a sain, ac ati.
- **Paramedr**: gwerth rydych chi'n ei roi i ddull, fel `title` hysbysiad.
- **Caniatâd**: mae iOS yn gofyn i chi unwaith cyn y gall Cove ddefnyddio eich calendr, lluniau, lleoliad a phethau preifat eraill. Gallwch newid eich ateb yn ddiweddarach yn Gosodiadau › Apiau › Cove.
- **JSON**: ffordd syml o ysgrifennu data fel testun, fel `{"title": "Hi"}`. Mae'r derfynell yn ei ddefnyddio ar gyfer paramedrau a chanlyniadau.
- **Promise ac await**: yn Node, mae galwad yn rhoi Promise yn ôl, sy'n golygu "mae'r ateb yn dod ychydig yn ddiweddarach". Ysgrifennwch `await` o flaen yr alwad i aros amdano.

## Ble i fynd nesaf

- [Cychwyn arni](getting-started.md): eich sgriptiau cyntaf yn Python, Node a'r derfynell, gam wrth gam.
- [Enghreifftiau](examples.md): y sgriptiau parod, beth mae pob un yn ei wneud a sut i'w hagor.
- [Pan aiff rhywbeth o'i le](troubleshooting.md): pob gwall mewn geiriau plaen, a beth i'w wneud.
- [Defnyddio gyda chynorthwywyr AI](ai-assistants.md): gadewch i ChatGPT, Claude, Codex neu Cursor ysgrifennu sgriptiau Cove i chi.
- [Cysyniadau](concepts.md): sut mae galwadau, caniatadau, y cefndir a ffeiliau yn gweithio.
- [Dod o Scriptable](from-scriptable.md): pob API Scriptable a beth i'w ddefnyddio yn Cove yn ei le.
- [Dod o Pythonista](from-pythonista.md): modiwlau Pythonista yn Cove, beth sy'n gweithio a beth nad yw'n gweithio.
- [Pecyn Python Apple (apple_fm_sdk)](apple-foundation-models.md): pecyn swyddogol Apple ar gyfer ei fodel ar y ddyfais, wedi'i adeiladu i mewn i Cove: sgyrsiau, ffrydio ac offer, gyda'r un cod ag ar Mac.
- [Cyfeirnod](reference/index.md): pob dull, gyda defnydd Python, Node a'r derfynell ac enghraifft.

I agor y dogfennau hyn o Cove, rhedwch **Cove SDK: Open Documentation** o'r ddewislen Gymorth, neu o'r Palet Gorchmynion (y rhestr chwiliadwy o holl orchmynion Cove; ⇧⌘P ar fysellfwrdd). Mae'n eu hagor ar y wefan hon yn eich iaith chi. Mae copi Saesneg wedi'i adeiladu i mewn i Cove ar gyfer pan fyddwch chi all-lein.
