# Tús a chur leis

Ní thógann do chéad script Cove SDK ach cúpla nóiméad: seolann sí fógra agus deir sí dia dhuit os ard. Níl uait ach Cove agus ní gá aon rud eile: tá an modúl `cove` (an chuid de Cove a labhraíonn do chuid scripteanna leis) ionsuite, mar sin níl aon rud le suiteáil.

## Python

Cruthaigh comhad dar teideal `hello.py` in aon fhillteán atá oscailte agat in Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Brúigh ▶ (Rith) ag barr ar dheis an eagarthóra, nó clóscríobh `python3 hello.py` i dteirminéal Cove. An chéad uair, fiafraíonn iOS an bhfuil cead ag Cove fógraí a sheoladh: tapáil Ceadaigh. Ansin taispeántar an fógra, agus deir do ghléas "Hello from Cove".

In Python fanann gach glao go dtí go mbíonn sé críochnaithe agus tugann sé an toradh ar ais. Úsáideann ainmneacha fostríocanna, agus tá ainm ar gach paraiméadar (luach a thugann tú don ghlao): `title="..."`.

### Cove Python agus Linux Python

Áiríonn Cove dhá thimpeallacht Python, agus oibríonn an modúl `cove` sa dá cheann:

- **Cove Python (`python3`, `pip`, an cnaipe ▶ Rith, leabhair nótaí agus Aicearraí)**: Python 3.14 ag rith go dúchasach laistigh den aip. Tosaíonn sé i milleasoicindí, oibríonn sé as líne le NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` agus `apple_fm_sdk` ionsuite cheana féin, agus ligeann sé duit pacáistí Python íon a shuiteáil le `pip install`.
- **Linux Python (`python3-linux`, `pip-linux`, nó `COVE_PYTHON_DISABLE=1`)**: an Python iomlán Linux laistigh de thimpeallacht teirminéil Cove. Úsáid é nuair a bhíonn tiomsú dúchasach C/Rust nó leabharlanna córais Linux ag teastáil ó phacáiste, nó nuair a bhíonn tú ag obair le comhaid lasmuigh d'fhillteáin Cove.

## JavaScript agus TypeScript

Cruthaigh comhad dar teideal `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Brúigh ▶ (Rith), nó clóscríobh `node hello.mjs` sa teirminéal. In Node filleann gach glao Promise: bealach JavaScript chun a rá "tiocfaidh an freagra beagán níos déanaí". Scríobh `await` os comhair an ghlao chun fanacht leis. Is réad amháin iad na paraiméadair, `{ title: '...' }`. Ligeann an iarmhír `.mjs` duit `await` a úsáid ag barr an chomhaid. I gcomhad `.js`, úsáid `const { notify } = require('cove')` taobh istigh d'fheidhm `async`. An fearr leat TypeScript? Tabhair `hello.ts` ar an gcomhad: ritheann Cove é mar atá sé, agus tá eolas ag an eagarthóir ar chineálacha gach modha.

## An teirminéal

Is féidir le haon ríomhchlár i dteirminéal Cove an SDK a úsáid le `cove call`, mar sin oibríonn sé ó Bash, PHP, Ruby agus ríomhchláir Linux freisin:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

Glacann `cove call` ainm iomlán an mhodha agus a pharaiméadair mar JSON (sonraí scríofa mar théacs, ar nós `{"text":"Hi"}`), agus priontálann sé an toradh mar JSON. Nuair nach mbíonn aon toradh ann (`null`, mar shampla tar éis Cealaigh), ní phriontálann sé tada. Liostaíonn `cove methods` gach modh agus an féidir é a úsáid faoi láthair.

## Cuir ceist

Oibríonn dialóga ar an mbealach céanna. Fiafraíonn an script seo d'ainm agus cuireann sí fáilte romhat:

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

Nuair a thapálann tú Cealaigh, filleann an glao `None` in Python agus `null` in Node. Ní earráid é sin.

## Nuair a théann rud éigin amú

Ardaíonn glao nach n-oibríonn earráid le cód a deir cén fáth:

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

Na cóid is coitianta: `permission-denied` (dúirt tú níl le cead; athraigh é i Socruithe › Aipeanna › Cove) agus `needs-foreground` (taispeánann an modh rud éigin ar an scáileán, mar sin ní mór do Cove a bheith oscailte). Gach cód, i bhfocail shimplí agus leis an méid le déanamh: [Nuair a théann rud éigin amú](troubleshooting.md).

## Samplaí réidh le rith

Tagann Cove le scripteanna samplacha gearra do gach cuid den SDK. Roghnaigh **File › Open Examples** in Cove (nó brúigh agus coinnigh deilbhín Cove agus roghnaigh **Examples & Courses**), oscail an fillteán `cove-sdk`, oscail comhad agus brúigh ▶. Liostaíonn [Samplaí](examples.md) iad go léir, leis an méid a dhéanann gach ceann agus an cead a d'fhéadfadh sé a iarraidh.

- `hello_device.py`: na scripteanna thuas in aon chomhad amháin: faisnéis ghléis, tapáil ar féidir leat a mhothú, abairt os ard.
- `dialogs.py`: réimsí téacs, liostaí, dátaí, foláirimh agus meirgí.
- `notifications.py`: fógra le cnaipí a ritheann an script arís nuair a thapálann tú é.
- `device_status.sh`: an rud céanna ó bash, le `cove call` agus `jq`.

Láimhseálann gach sampla gné nach bhfuil ag an ngléas (níl aon cheamara ag insamhlóir) le teachtaireacht ghearr, ionas gur féidir leat iad go léir a rith.

## Na chéad chéimeanna eile

- Déan giuirléid don scáileán baile: [Giuirléid uisce](guides/water-widget.md).
- Faigh imeachtaí an lae inniu gach maidin: [Clár oibre na maidine](guides/morning-agenda.md).
- Rith script ó Aicearraí nó Siri: [Aicearraí](guides/shortcuts.md).
- Labhair le samhail ar an ngléas Apple le pacáiste Python Apple féin, an cód céanna is atá ar Mac: [Pacáiste Python Apple (apple_fm_sdk)](apple-foundation-models.md).
- Lig do chúntóir AI scripteanna a scríobh duit: rith **Cove SDK: Add Instructions for AI to This Project** ón Command Palette, nó féach [Úsáid le cúntóirí AI](ai-assistants.md).
- Oscail na doiciméid seo ó Cove: rith **Cove SDK: Open Documentation** ón Command Palette nó ón roghchlár Help. Osclaíonn sé iad ar an suíomh Gréasáin i do theanga, nó an chóip Bhéarla atá ionsuite in Cove nuair a bhíonn tú as líne.
- Féach ar gach modh: [Tagairt](reference/index.md).
