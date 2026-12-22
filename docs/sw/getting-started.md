# Kuanza

Hati yako ya kwanza ya Cove SDK inachukua dakika chache tu: inatuma arifa na kusema salamu kwa sauti. Unahitaji Cove pekee na si kingine: moduli ya `cove` (sehemu ya Cove ambayo hati zako zinawasiliana nayo) imejengwa ndani tayari, kwa hivyo hakuna cha kusakinisha.

## Python

Tengeneza faili linaloitwa `hello.py` katika folda yoyote uliyofungua ndani ya Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Bonyeza ▶ (Run) juu kulia mwa kihariri, au andika `python3 hello.py` kwenye terminal ya Cove. Mara ya kwanza, iOS itauliza kama Cove inaweza kutuma arifa: gusa Ruhusu. Kisha arifa itaonekana, na kifaa chako kitasema "Hello from Cove".

Katika Python kila wito unasubiri hadi ukamilike na kurejesha matokeo. Majina yanatumia mistari ya chini, na kila paramita (thamani unayotoa kwa wito) inapewa jina: `title="..."`.

### Cove Python na Linux Python

Cove inajumuisha mazingira mawili ya Python, na moduli ya `cove` inafanya kazi katika yote mawili:

- **Cove Python (`python3`, `pip`, kitufe cha ▶ Run, notebooks na Shortcuts)**: Python 3.14 inayofanya kazi moja kwa moja ndani ya programu. Inaanza kwa milisekunde chache, inafanya kazi nje ya mtandao ikiwa na NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` na `apple_fm_sdk` zilizojengwa ndani tayari, na inakuruhusu kusakinisha vifurushi vya Python tupu kwa kutumia `pip install`.
- **Linux Python (`python3-linux`, `pip-linux`, au `COVE_PYTHON_DISABLE=1`)**: Python kamili ya Linux ndani ya mazingira ya terminal ya Cove. Itumie wakati kifurushi kinahitaji ukusanyaji asili wa C/Rust au maktaba za mfumo wa Linux, au unapofanya kazi na faili zilizo nje ya folda za Cove.

## JavaScript na TypeScript

Tengeneza faili linaloitwa `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Bonyeza ▶ (Run), au andika `node hello.mjs` kwenye terminal. Katika Node kila wito unarejesha Promise: njia ya JavaScript ya kusema "jibu litakuja baadaye kidogo". Andika `await` mbele ya wito ili kulisubiri. Paramita ni kitu kimoja, `{ title: '...' }`. Kiishio cha `.mjs` kinakuruhusu kutumia `await` juu ya faili. Katika faili la `.js`, tumia `const { notify } = require('cove')` ndani ya kitendakazi cha `async`. Unapendelea TypeScript? Liite faili `hello.ts`: Cove inaliendesha jinsi lilivyo, na kihariri kinajua aina za kila mbinu.

## Terminal

Programu yoyote katika terminal ya Cove inaweza kutumia SDK kupitia `cove call`, kwa hivyo inafanya kazi kutoka Bash, PHP, Ruby na programu za Linux pia:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` inachukua jina kamili la mbinu na paramita zake kama JSON (data iliyoandikwa kama maandishi, kama vile `{"text":"Hi"}`), na kuchapisha matokeo kama JSON. Wakati hakuna matokeo (`null`, kwa mfano baada ya Ghairi), haichapishi chochote. `cove methods` inaorodhesha kila mbinu na kama inaweza kutumika sasa hivi.

## Uliza swali

Vidirisha vya mazungumzo vinafanya kazi kwa njia ile ile. Hati hii inauliza jina lako na kukusalimia:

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

Unapogusa Ghairi, wito unarejesha `None` katika Python na `null` katika Node. Hilo si kosa.

## Wakati kitu kinakwenda vibaya

Wito ambao haufanyi kazi unatoa kosa lenye msimbo unaoeleza sababu:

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

Misimbo ya kawaida zaidi: `permission-denied` (ulikataa ruhusa; ibadilishe katika Mipangilio › Programu › Cove) na `needs-foreground` (mbinu inaonyesha kitu kwenye skrini, kwa hivyo Cove lazima iwe wazi). Kila msimbo, kwa maneno rahisi na nini cha kufanya: [Wakati kitu kinakwenda vibaya](troubleshooting.md).

## Mifano iliyo tayari kuendeshwa

Cove inakuja na hati fupi za mfano kwa kila sehemu ya SDK. Chagua **File › Open Examples** katika Cove (au gusa na ushikilie ikoni ya Cove kisha uchague **Examples & Courses**), fungua folda ya `cove-sdk`, fungua faili na ubonyeze ▶. [Mifano](examples.md) inaziorodhesha zote, pamoja na kile ambacho kila moja inafanya na ruhusa inayoweza kuomba.

- `hello_device.py`: hati zilizo hapo juu katika faili moja: taarifa za kifaa, mguso unaoweza kuhisi, sentensi kwa sauti.
- `dialogs.py`: sehemu za maandishi, orodha, tarehe, tahadhari na mabango.
- `notifications.py`: arifa yenye vitufe vinavyoendesha hati tena unapovigusa.
- `device_status.sh`: vivyo hivyo kutoka bash, kwa kutumia `cove call` na `jq`.

Kila mfano unashughulikia kipengele ambacho kifaa hakina (kiigaji hakina kamera) kwa ujumbe mfupi, kwa hivyo unaweza kuziendesha zote.

## Hatua zinazofuata

- Tengeneza wijeti ya skrini ya nyumbani: [Wijeti ya maji](guides/water-widget.md).
- Pata matukio ya leo kila asubuhi: [Ajenda ya asubuhi](guides/morning-agenda.md).
- Endesha hati kutoka Shortcuts au Siri: [Shortcuts](guides/shortcuts.md).
- Zungumza na modeli ya Apple iliyo kwenye kifaa kwa kutumia kifurushi cha Python cha Apple chenyewe, msimbo ule ule kama kwenye Mac: [Kifurushi cha Python cha Apple (apple_fm_sdk)](apple-foundation-models.md).
- Ruhusu msaidizi wa AI akuandikie hati: endesha **Cove SDK: Add Instructions for AI to This Project** kutoka Command Palette, au angalia [Tumia na wasaidizi wa AI](ai-assistants.md).
- Fungua nyaraka hizi kutoka Cove: endesha **Cove SDK: Open Documentation** kutoka Command Palette au menyu ya Help. Inazifungua kwenye tovuti katika lugha yako, au nakala ya Kiingereza iliyojengwa ndani ya Cove ukiwa nje ya mtandao.
- Tazama kila mbinu: [Marejeleo](reference/index.md).
