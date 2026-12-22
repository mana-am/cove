# Qalisa

Iskripthi sakho sokuqala se-Cove SDK sithatha imizuzu embalwa: sithumela isaziso bese sisho sawubona ngokuzwakalayo. Udinga i-Cove kuphela: imojuli ye-`cove` (ingxenye ye-Cove izikripthi zakho ezikhuluma nayo) yakhelwe ngaphakathi, ngakho akukho okudingeka ukufakwe.

## Python

Yenza ifayela elibizwa ngokuthi `hello.py` kunoma iyiphi ifolda oyivulile ku-Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Cindezela u-▶ (Run) phezulu ngakwesokudla somhleli, noma uthayiphe `python3 hello.py` ku-terminal ye-Cove. Ngokokuqala, i-iOS ibuza ukuthi i-Cove ingathumela yini izaziso: thepha u-Allow. Bese isaziso siyavela, futhi idivayisi yakho ithi "Hello from Cove".

Ku-Python ucingo ngalunye lulinda luze luqede bese lubuyisela umphumela. Amagama asebenzisa ama-underscore, futhi ipharamitha ngayinye (inani olinika ucingo) inegama: `title="..."`.

### Cove Python kanye ne-Linux Python

I-Cove ihlanganisa izindawo ezimbili ze-Python, futhi imojuli ye-`cove` isebenza kuzo zombili:

- **Cove Python (`python3`, `pip`, inkinobho ye-▶ Run, ama-notebook kanye ne-Shortcuts)**: i-Python 3.14 esebenza ngokwendabuko ngaphakathi kuhlelo lokusebenza. Iqala ngama-millisecond, isebenza ungaxhumekile ku-inthanethi ne-NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` kanye ne-`apple_fm_sdk` esezakhelwe ngaphakathi, futhi ikuvumela ukuthi ufake amaphakheji e-Python kuphela nge-`pip install`.
- **Linux Python (`python3-linux`, `pip-linux`, noma `COVE_PYTHON_DISABLE=1`)**: i-Linux Python ephelele ngaphakathi kwendawo ye-terminal ye-Cove. Yisebenzise lapho iphakheji idinga ukuhlanganiswa kwe-C/Rust kwemvelo noma imitapo yolwazi yesistimu ye-Linux, noma lapho usebenza namafayela angaphandle kwamafolda e-Cove.

## JavaScript kanye ne-TypeScript

Yenza ifayela elibizwa ngokuthi `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Cindezela u-▶ (Run), noma uthayiphe `node hello.mjs` ku-terminal. Ku-Node ucingo ngalunye lubuyisela i-Promise: indlela ye-JavaScript yokuthi "impendulo iza kamuva kancane". Bhala u-`await` phambi kocingo ukuze ululinde. Amapharamitha ayinto eyodwa, `{ title: '...' }`. Isiphetho se-`.mjs` sikuvumela ukuthi usebenzise u-`await` phezulu efayeleni. Efayeleni le-`.js`, sebenzisa u-`const { notify } = require('cove')` ngaphakathi komsebenzi we-`async`. Ukhetha i-TypeScript? Biza ifayela ngokuthi `hello.ts`: i-Cove ilisebenzisa njengoba linjalo, futhi umhleli uyazi izinhlobo zayo yonke indlela.

## I-terminal

Noma yiluphi uhlelo oluku-terminal ye-Cove lungasebenzisa i-SDK nge-`cove call`, ngakho lusebenza naku-Bash, PHP, Ruby kanye nezinhlelo ze-Linux futhi:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

I-`cove call` ithatha igama eligcwele lendlela kanye namapharamitha ayo njenge-JSON (idatha ebhalwe njengombhalo, njenge-`{"text":"Hi"}`), bese iphrinta umphumela njenge-JSON. Uma kungekho mphumela (`null`, isibonelo ngemva kuka-Cancel), ayiphrinti lutho. I-`cove methods` ibhala yonke indlela nokuthi ingasetshenziswa yini khona manje.

## Buza umbuzo

Izingxoxo zisebenza ngendlela efanayo. Lesi sikripthi sibuza igama lakho bese sikubingelela:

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

Uma uthepha u-Cancel, ucingo lubuyisela u-`None` ku-Python kanye no-`null` ku-Node. Lokho akulona iphutha.

## Lapho okuthile kungahambi kahle

Ucingo olungasebenzi luveza iphutha elinekhodi esho ukuthi kungani:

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

Amakhodi avame kakhulu: `permission-denied` (uthe cha emvumeni; yishintshe ku-Settings › Apps › Cove) kanye no-`needs-foreground` (indlela ibonisa okuthile esikrinini, ngakho i-Cove kufanele ivulwe). Wonke amakhodi, ngamagama alula nokuthi wenzeni: [Lapho okuthile kungahambi kahle](troubleshooting.md).

## Izibonelo ezilungele ukusebenza

I-Cove iza nezibonelo ezimfushane zezikripthi zengxenye ngayinye ye-SDK. Khetha i-**File › Open Examples** ku-Cove (noma thinta bese ubamba isithonjana se-Cove bese ukhetha i-**Examples & Courses**), vula ifolda ye-`cove-sdk`, vula ifayela bese ucindezela u-▶. [Izibonelo](examples.md) izibhala zonke, kanye nokuthi ngayinye yenzani nemvume engayicela.

- `hello_device.py`: izikripthi ezingenhla efayeleni elilodwa: ulwazi lwedivayisi, ukuthepha ongakuzwa, umusho ozwakalayo.
- `dialogs.py`: izinkambu zombhalo, uhlu, izinsuku, izexwayiso namabhanela.
- `notifications.py`: isaziso esinezinkinobho esiphinda sisebenzise iskripthi uma usithepha.
- `device_status.sh`: okufanayo kusuka ku-bash, nge-`cove call` ne-`jq`.

Isibonelo ngasinye siphatha isici idivayisi engenaso (i-simulator ayinakho ikhamera) ngomlayezo omfushane, ukuze ukwazi ukuzisebenzisa zonke.

## Izinyathelo ezilandelayo

- Yenza i-widget yesikrini sasekhaya: [I-widget yamanzi](guides/water-widget.md).
- Thola imicimbi yanamuhla njalo ekuseni: [I-ajenda yasekuseni](guides/morning-agenda.md).
- Sebenzisa iskripthi kusuka ku-Shortcuts noma ku-Siri: [Shortcuts](guides/shortcuts.md).
- Khuluma nemodeli ye-Apple ekudivayisi ngephakheji ye-Python ye-Apple uqobo, ikhodi efanayo neyaku-Mac: [Iphakheji ye-Python ye-Apple (apple_fm_sdk)](apple-foundation-models.md).
- Vumela umsizi we-AI akubhalele izikripthi: sebenzisa i-**Cove SDK: Add Instructions for AI to This Project** kusuka ku-Command Palette, noma ubheke [Sebenzisa nabasizi be-AI](ai-assistants.md).
- Vula lawa madokhumenti kusuka ku-Cove: sebenzisa i-**Cove SDK: Open Documentation** kusuka ku-Command Palette noma kumenyu ye-Help. Iwavula kuwebhusayithi ngolimi lwakho, noma ikhophi yesiNgisi eyakhelwe ku-Cove lapho ungaxhumekile ku-inthanethi.
- Bona yonke indlela: [Inkomba](reference/index.md).
