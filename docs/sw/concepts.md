# Dhana

Ukurasa huu unaeleza jinsi Cove SDK inavyofanya kazi: jinsi mwito unavyosafiri, nini kinaweza kwenda kombo, ruhusa zipi zinahitajika, nini kinafanya kazi chinichini, na mahali faili zinapoenda. Usome mara moja; miongozo na marejeleo yanajengwa juu yake.

## Jinsi mwito unavyofanya kazi

Kila mbinu ina jina moja kamili, kama vile `pim.calendar.getEvents`. Cove huhifadhi jedwali moja la mbinu hizi. Python, Node na terminal zote hufikia jedwali lilelile, kwa hivyo mbinu ileile hufanya kazi kwa njia ileile kila mahali.

- **Python** (Cove Python: `python3` katika terminal ya Cove, kitufe cha Run, madaftari, vitendo vya Mikato): `import cove`. Mwito husubiri hadi ukamilike na kurejesha matokeo. Majina hutumia mistari ya chini (`cove.pim.calendar.get_events`) na kila parameta hupewa jina (`start_date="2026-12-15"`). Wakati mwito unasubiri, nyuzi zingine za Python huendelea kufanya kazi.
- **Node** (Cove Node: `node` katika terminal ya Cove na kitufe cha Run): `import { pim } from 'cove'` au `const { pim } = require('cove')`. Mwito hurejesha Promise. Majina hutumia camelCase na parameta ni kipengee kimoja (`{ startDate: '2026-12-15' }`).
- **Terminal**: `cove call <method> '<json>'` huchapisha matokeo kama JSON, tayari kwa `jq`; matokeo yanapokuwa null (Ghairi, hakuna kilichopatikana) haichapishi chochote, kwa hivyo `[ -z "$answer" ]` hukuambia. Inafanya kazi kutoka kwa lugha yoyote na programu yoyote ya Linux. Huondoka na 0 mwito unapofanikiwa, 1 unaposhindwa, 2 jina la mbinu au parameta zinapokuwa si sahihi, na 130 baada ya Ctrl+C. Amri mbili fupi: `cove notify "Title" "Text"` na `cove methods`.

Parameta na matokeo ni JSON, njia rahisi ya kuandika data kama maandishi: maandishi, nambari, true na false, orodha na vipengee. Tarehe ni maandishi ya ISO 8601, kama vile `2026-12-15` au `2026-12-15T09:30` (saa za eneo bila ukanda).

Mbinu zinazotumika zaidi zina majina mafupi katika Python na Node: `cove.notify`, `cove.speak`, `cove.copy` na `cove.paste`.

Moduli ya `cove` huja na Cove na daima hulingana na programu. Usitumie `pip install` au `npm install` kwa kifurushi kinachoitwa `cove`; cha Cove chenyewe hupatikana kwanza hata hivyo. Ikiwa Cove yako ni mpya kuliko mbinu unayohitaji katika moduli, iite kwa jina: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` katika Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` katika Node.

Moduli hufanya kazi ndani ya Cove pekee kwenye iPhone na iPad (`python3`, `python3-linux` na Cove `node`). Kwenye kompyuta, au katika `node-linux` ya Linux, huibua hitilafu `needs-app`. Programu zingine za Linux zinaweza kutumia `cove call`.

<a id="errors"></a>

## Hitilafu

Mwito ambao haufanyi kazi huibua `cove.CoveError` katika Python na `CoveError` katika Node. Katika terminal, `cove call` huchapisha `cove: <code>: <message>`. Hitilafu ina `code`, ujumbe, na `retryable`, ambayo inasema ikiwa kujaribu tena baadaye kunaweza kufanya kazi.

| Msimbo | Kilichotokea | Inaweza kujaribiwa tena |
| --- | --- | --- |
| `permission-denied` | Mtumiaji hakuruhusu (ruhusa ya mfumo, au ufikiaji wa terminal). | hapana |
| `needs-foreground` | Inahitaji Cove iwe wazi kwenye skrini, na Cove haiko wazi (kitufe cha wijeti, Mikato inayoendeshwa chinichini). | ndiyo |
| `capability-unavailable` | Kifaa hiki au mfumo hauwezi kufanya hivyo: hakuna kamera, iOS ya zamani, Apple Intelligence imezimwa, hakuna mtandao. | hapana |
| `invalid-input` | Parameta haipo, ina aina isiyo sahihi, au thamani isiyoweza kuchukua. | hapana |
| `busy` | Kitu kingine kinaitumia hivi sasa. | ndiyo |
| `timeout` | Ilichukua muda mrefu kuliko mbinu inavyoruhusu. Cove iliisimamisha. | ndiyo |
| `cancelled` | Programu iliisimamisha: Ctrl+C, au programu iliisha kwanza. | hapana |
| `unknown-method` | Hakuna mbinu kama hiyo katika Cove hii. Sasisha Cove, au angalia jina. | hapana |
| `native-error` | iOS iliripoti hitilafu. Ujumbe unasema ilikuwa nini. | hapana |
| `needs-app` | Moduli inaendeshwa nje ya Cove. | hapana |

Nini cha kufanya kuhusu kila moja, kwa maneno rahisi: [Mambo yanapoenda kombo](troubleshooting.md).

Mtumiaji anayeghairi si hitilafu. Mtu anapogonga Ghairi katika kidirisha, kufunga kichaguzi au laha ya kushiriki, mwito hurejesha `None` katika Python na `null` katika Node. Kagua hilo kila wakati.

```python
import cove

try:
    photo = cove.media.photo_picker.pick_single()
    if photo is None:
        print("No photo chosen.")
except cove.CoveError as error:
    if error.code == "needs-foreground":
        print("Open Cove and run this again.")
    else:
        raise
```

## Kughairi kwa Ctrl+C

Bonyeza Ctrl+C katika terminal wakati mwito unasubiri, na mwito pia hughairiwa: kidirisha kilicho wazi hufungwa, usemi husimama, ukurasa wa wavuti huacha kupakia. Katika Python unapata `KeyboardInterrupt` ya kawaida. `cove call` huondoka na 130. Programu ya Node inapomalizika, miito yake isiyokamilika hughairiwa.

Kila mbinu pia ina kikomo cha muda. Kinapoisha, Cove hughairi mwito na hushindwa na `timeout`. Vidirisha na vichaguzi husubiri hadi dakika kumi; miito mingine mingi sekunde 30. Marejeleo yanaorodhesha kikomo cha kila mbinu.

## Ruhusa

Mbinu zinazosoma data ya kibinafsi au kutumia maunzi zinahitaji ruhusa ya mfumo mara ya kwanza: Kalenda, Vikumbusho, Anwani, Mahali, Picha, Kamera, Maikrofoni, Utambuzi wa Usemi, Arifa, Mwendo na Siha, Bluetooth, Afya na Kengele. Marejeleo yanasema ni ruhusa gani kila mbinu inahitaji.

- Mwito wa kwanza huonyesha kidirisha cha mfumo. Fanya mwito huo wa kwanza Cove ikiwa wazi kwenye skrini, kwa mfano kwa kuendesha hati mara moja kutoka kwa kihariri.
- Ikiwa mtumiaji atasema hapana, miito hushindwa na `permission-denied`. Mtumiaji huibadilisha katika Mipangilio › Programu › Cove.
- Baadhi ya maeneo yana mbinu inayouliza tu, kama vile `pim.calendar.requestAccess`. Huhitaji hiyo: mwito wowote huuliza inapohitajika.

Hati katika Cove ni zako, kwa hivyo Cove haiulizi tena kwa kila hati. iOS huamua mara moja kwa Cove yote.

### Idhini ya mara moja ya terminal

Programu yoyote ya Linux inaweza kuendeshwa katika terminal ya Cove, ikijumuisha vifurushi ulivyosakinisha. Kwa hivyo mara ya kwanza programu ya terminal (`cove call` au programu inayoendesha) inaposoma aina moja ya data ya kibinafsi, kama vile kalenda yako au mahali ulipo, Cove hukuuliza: "Allow terminal programs to use calendar?". Jibu lako huhifadhiwa kwa aina hiyo ya data.

- Programu katika Cove Python na Cove Node (`python3`, `node`, kitufe cha Run) hazihitaji hili; programu zingine za terminal pekee ndizo zinahitaji.
- Tazama majibu yako kwa `cove call app.terminalAccess.list`. Yasahau kwa `cove call app.terminalAccess.reset`, ili uulizwe tena.
- Ikiwa ulisema hapana, mwito hushindwa na `permission-denied`. Swali linahitaji Cove kwenye skrini; bila hiyo mwito hushindwa na `needs-foreground`.

<a id="foreground-and-background"></a>

## Mbele na chinichini

Baadhi ya mbinu huonyesha kitu kwenye skrini: vidirisha, orodha, vichaguzi, laha ya kushiriki, kamera, maonyesho ya awali ya faili. Zingine zinahitaji Cove kwenye skrini kwa sababu zingine, kama vile mahali ulipo sasa. Zinafanya kazi tu wakati Cove iko wazi kwenye skrini.

Hati pia zinaweza kuendeshwa bila dirisha: kutoka kwa kitendo cha Mikato ambacho hakifungui Cove, kutoka kwa kitufe kwenye wijeti ya skrini ya nyumbani, kutoka kwa hati ya kusasisha ya wijeti. Hapo, mbinu hizo hushindwa na `needs-foreground`. Kila kitu kingine hufanya kazi: arifa, kalenda (mara tu ikiruhusiwa), uandishi wa ubao wa kunakili, Keychain, faili, kurasa za wavuti zisizoonekana, wijeti.

Kagua kabla ya kuita. `app.capabilities.get` hurejesha, kwa kila mbinu, ikiwa inaweza kutumika hapa na sasa na kwa nini la:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Sababu ni `device` (kifaa hiki hakina), `os` (inahitaji iOS mpya zaidi), `needs-foreground` (Cove haiko kwenye skrini) au `entry` (njia hii ya kuendesha haiwezi kuitumia). Kutoka kwa terminal, `cove methods` huonyesha orodha ileile.

<a id="files-and-paths"></a>

## Faili na njia

Faili ambazo SDK inakutengenezea huenda kwa `~/Cove SDK/<kind>`: folda ya Cove SDK katika folda ya nyumbani ya terminal (`~`), ambayo Linux inayo kila wakati, bila kujali folda gani kihariri kimefungua. Iko ndani ya programu, kwa hivyo programu ya Faili haionyeshi: ili kuhifadhi faili, ihamishe hadi kwenye folda ya Cove au mradi, au mruhusu mtumiaji aihifadhi kwa `data.fileExport.save`. Kwa mfano:

- `Photos`: picha ulizochagua, au zile mpya zaidi kutoka kwa maktaba yako.
- `Camera`: picha na video ulizopiga.
- `Scans`: kurasa za hati zilizochanganuliwa.
- `Imports`: faili ulizochagua kwa kichaguzi cha faili cha mfumo.
- `Clipboard`: picha kutoka kwa ubao wa kunakili.
- `Recordings`: sauti uliyorekodi.

Picha za skrini za kurasa za wavuti (`web.screenshot`) hupata folda hapo pia. Mbinu hurejesha njia kamili ya kila faili. Njia ileile hufanya kazi katika Cove Python, Cove Node na terminal, bila kujali folda gani umefungua. Hamisha au futa faili hizi wakati huzihitaji tena.

Unapopa mbinu njia ya faili:

- Njia kamili ni salama zaidi: `os.path.abspath("notes.txt")` katika Python, `path.resolve('notes.txt')` katika Node.
- Parameta ambazo aina yake ni `path` katika marejeleo huchukua njia ya jamaa kama jamaa na folda ya sasa ya programu (folda ya sasa ya terminal kwa `cove call`).
- Parameta zingine za faili husoma njia ya jamaa kama jamaa na folda ya Cove (Documents), kama vile `Scripts/water.py`. Hati zilizotajwa na kitufe cha wijeti, arifa au kiungo cha `cove://run` hufanya kazi kwa njia ileile.
- Kutoka kwa terminal, faili lazima iwe katika folda ambayo Cove ilifungua (kama vile folda ya Cove yenyewe au mradi uliofungua), si ndani ya Linux pekee (kama vile `/tmp`). Folda ya nyumbani `~` hufanya kazi pia, ambapo faili zilizo hapo juu zipo.

## Mahali mwendesho ulipotoka

Hati zako zinaweza kuanza kutoka nje ya kihariri: kiungo, kitufe cha wijeti ya skrini ya nyumbani, arifa iliyogongwa, au Mikato. Hati hugundua jinsi ilivyoanza katika `cove.context` (Python) au `context` (Node). Inasomwa kutoka kwa kigezo cha mazingira `COVE_CONTEXT`, kwa hivyo programu katika lugha zingine zinaweza kuisoma pia. Unapoendesha hati kwa mkono, inakuwa tupu.

| `source` | Ilianzishwa na | Sehemu zingine |
| --- | --- | --- |
| `link` | kiungo cha `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | kiungo cha `cove://x-callback-url/run?script=...` kutoka kwa programu nyingine | `url`, `input` |
| `notification` | kugonga arifa iliyotumwa na `run` | `notification`: `{ id, action }` |
| `widget` | kitufe cha wijeti, au hati yake ya kusasisha | `widget`, `action` (`button` au `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Viungo:

- `cove://run?script=Scripts/report.py&arg=today` huendesha hati katika terminal mpya, kwa hivyo unaona matokeo yake. Rudia `arg` kwa hoja zaidi; zinafika kama `sys.argv[1:]` au `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` huiendesha bila dirisha na kufungua `x-success` ikiwa na `result=<output>` (`x-error` ikiwa na `errorMessage=` inaposhindwa). Programu zinazozungumza x-callback-url zinaweza kuitumia.
- Mara ya kwanza kiungo kinapotaja hati, Cove huuliza ikiwa iiendeshe. "Always Allow" hukumbuka hati hiyo.

Kutoka kwa Mikato, vitendo vya Cove vya Run Shell Command, Run Python Code na Run Python Script huanzisha hati yako bila kufungua Cove. Hati husoma ingizo la mkato kwa `shortcuts.getInput` na kuweka matokeo ya kitendo kwa `shortcuts.setOutput`. Tazama [mwongozo wa Mikato](guides/shortcuts.md).

## Kukagua kinachofanya kazi

- `cove methods` katika terminal huorodhesha kila mbinu na ikiwa inaweza kutumika sasa.
- `app.capabilities.get` hutoa vilevile katika hati, ikiwa na toleo la SDK na toleo la mfumo.
- Kila ingizo la marejeleo la mbinu linasema mahali inapofanya kazi, ruhusa gani inahitaji, kikomo chake cha muda, na toleo la Cove lililoiongeza.

Kwa watu wanaofanya kazi kwenye Cove yenyewe: SDK ina jaribio la kibinafsi katika `sdk/tests` ya msimbo chanzo wa Cove. Huendesha kila mbinu inayoweza katika Python, Node na terminal, katika kiigaji, na huorodhesha ukaguzi ambao mtu pekee anaweza kufanya.
