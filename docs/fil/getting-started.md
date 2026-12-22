# Pagsisimula

Ilang minuto lang ang aabutin ng iyong unang Cove SDK script: nagpapadala ito ng notification at nagsasalita ng hello nang malakas. Ang kailangan mo lang ay Cove: nakapaloob na ang `cove` module (ang bahagi ng Cove na kinakausap ng iyong mga script), kaya wala nang kailangang i-install.

## Python

Gumawa ng file na tinatawag na `hello.py` sa alinmang folder na nakabukas sa Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Pindutin ang ▶ (Run) sa kanang itaas ng editor, o i-type ang `python3 hello.py` sa terminal ng Cove. Sa unang pagkakataon, itatanong ng iOS kung maaaring magpadala ng mga notification ang Cove: i-tap ang Payagan. Pagkatapos ay lalabas ang notification, at sasabihin ng iyong device ang "Hello from Cove".

Sa Python, naghihintay ang bawat call hanggang matapos ito at ibinabalik ang resulta. Gumagamit ng mga underscore ang mga pangalan, at may pangalan ang bawat parameter (isang value na ibinibigay mo sa call): `title="..."`.

### Cove Python at Linux Python

May kasamang dalawang Python environment ang Cove, at gumagana ang `cove` module sa pareho:

- **Cove Python (`python3`, `pip`, ang ▶ Run button, mga notebook at Shortcuts)**: Python 3.14 na tumatakbo nang native sa loob ng app. Nagsisimula ito sa loob ng ilang millisecond, gumagana offline na may kasama nang NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` at `apple_fm_sdk`, at hinahayaan kang mag-install ng mga pure-Python package gamit ang `pip install`.
- **Linux Python (`python3-linux`, `pip-linux`, o `COVE_PYTHON_DISABLE=1`)**: ang buong Linux Python sa loob ng terminal environment ng Cove. Gamitin ito kapag kailangan ng isang package ng native C/Rust compilation o mga Linux system library, o kapag nagtatrabaho sa mga file sa labas ng mga folder ng Cove.

## JavaScript at TypeScript

Gumawa ng file na tinatawag na `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Pindutin ang ▶ (Run), o i-type ang `node hello.mjs` sa terminal. Sa Node, nagbabalik ng Promise ang bawat call: ang paraan ng JavaScript sa pagsasabing "darating ang sagot pagkatapos ng ilang sandali". Isulat ang `await` sa harap ng call para hintayin ito. Isang object ang mga parameter, `{ title: '...' }`. Hinahayaan ka ng `.mjs` na dulo na gamitin ang `await` sa itaas ng file. Sa isang `.js` file, gamitin ang `const { notify } = require('cove')` sa loob ng isang `async` function. Mas gusto ang TypeScript? Pangalanan ang file na `hello.ts`: pinapatakbo ito ng Cove nang ganoon, at alam ng editor ang mga type ng bawat method.

## Ang terminal

Maaaring gamitin ng alinmang program sa terminal ng Cove ang SDK gamit ang `cove call`, kaya gumagana rin ito mula sa Bash, PHP, Ruby at mga Linux program:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

Kinukuha ng `cove call` ang buong pangalan ng method at ang mga parameter nito bilang JSON (data na nakasulat bilang text, gaya ng `{"text":"Hi"}`), at ipini-print ang resulta bilang JSON. Kapag walang resulta (`null`, halimbawa pagkatapos ng Kanselahin), wala itong ipini-print. Inililista ng `cove methods` ang bawat method at kung magagamit ito ngayon.

## Magtanong

Pareho lang ang paggana ng mga dialog. Tinatanong ng script na ito ang iyong pangalan at binabati ka:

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

Kapag na-tap mo ang Kanselahin, nagbabalik ang call ng `None` sa Python at `null` sa Node. Hindi iyon isang error.

## Kapag may nagkamali

Ang isang call na hindi gumagana ay naglalabas ng error na may code na nagsasabi kung bakit:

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

Ang mga pinakakaraniwang code: `permission-denied` (tumanggi ka sa isang pahintulot; baguhin ito sa Mga Setting › Mga App › Cove) at `needs-foreground` (may ipinapakita ang method sa screen, kaya dapat nakabukas ang Cove). Bawat code, sa simpleng salita at kung ano ang gagawin: [Kapag may nagkamali](troubleshooting.md).

## Mga halimbawang handa nang patakbuhin

May kasamang maiikling example script ang Cove para sa bawat bahagi ng SDK. Piliin ang **File › Open Examples** sa Cove (o pindutin nang matagal ang icon ng Cove at piliin ang **Examples & Courses**), buksan ang `cove-sdk` folder, buksan ang isang file at pindutin ang ▶. Inililista ng [Mga Halimbawa](examples.md) ang lahat ng ito, kasama ang ginagawa ng bawat isa at ang pahintulot na maaari nitong hingin.

- `hello_device.py`: ang mga script sa itaas sa isang file: impormasyon ng device, isang tap na mararamdaman mo, isang pangungusap nang malakas.
- `dialogs.py`: mga text field, listahan, petsa, alert at banner.
- `notifications.py`: isang notification na may mga button na nagpapatakbo muli sa script kapag na-tap mo ito.
- `device_status.sh`: ganoon din mula sa bash, gamit ang `cove call` at `jq`.

Pinapangasiwaan ng bawat halimbawa ang isang feature na wala sa device (walang camera ang simulator) gamit ang isang maikling mensahe, kaya mapapatakbo mo ang lahat ng ito.

## Mga susunod na hakbang

- Gumawa ng home screen widget: [Water widget](guides/water-widget.md).
- Kunin ang mga event ngayong araw tuwing umaga: [Morning agenda](guides/morning-agenda.md).
- Magpatakbo ng script mula sa Shortcuts o Siri: [Shortcuts](guides/shortcuts.md).
- Makipag-usap sa on-device model ng Apple gamit ang sariling Python package ng Apple, ang parehong code tulad ng sa Mac: [Python package ng Apple (apple_fm_sdk)](apple-foundation-models.md).
- Hayaang magsulat ng mga script ang isang AI assistant para sa iyo: patakbuhin ang **Cove SDK: Add Instructions for AI to This Project** mula sa Command Palette, o tingnan ang [Gamitin sa mga AI assistant](ai-assistants.md).
- Buksan ang mga doc na ito mula sa Cove: patakbuhin ang **Cove SDK: Open Documentation** mula sa Command Palette o sa Help menu. Binubuksan nito ang mga ito sa website sa iyong wika, o ang kopyang English na nakapaloob sa Cove kapag offline ka.
- Tingnan ang bawat method: [Sanggunian](reference/index.md).
