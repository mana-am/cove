# Mga Konsepto

Ipinapaliwanag ng pahinang ito kung paano gumagana ang Cove SDK: paano tumatakbo ang isang call, ano ang maaaring magkamali, aling mga pahintulot ang kailangan nito, ano ang gumagana sa background, at saan napupunta ang mga file. Basahin ito nang isang beses; nakabatay rito ang mga gabay at sanggunian.

## Paano gumagana ang isang call

Ang bawat method ay may isang buong pangalan, tulad ng `pim.calendar.getEvents`. May isang talahanayan ang Cove para sa mga method na ito. Parehong naaabot ng Python, Node at ng terminal ang iisang talahanayan, kaya pareho ang takbo ng isang method saanman.

- **Python** (Cove Python: `python3` sa terminal ng Cove, ang Run button, mga notebook, ang mga Shortcuts action): `import cove`. Naghihintay ang isang call hanggang matapos ito at ibinabalik ang resulta. Gumagamit ng underscore ang mga pangalan (`cove.pim.calendar.get_events`) at pinapangalanan ang bawat parameter (`start_date="2026-12-15"`). Habang naghihintay ang isang call, patuloy na tumatakbo ang ibang mga Python thread.
- **Node** (Cove Node: `node` sa terminal ng Cove at sa Run button): `import { pim } from 'cove'` o `const { pim } = require('cove')`. Nagbabalik ng Promise ang isang call. Gumagamit ng camelCase ang mga pangalan at isang object ang mga parameter (`{ startDate: '2026-12-15' }`).
- **Ang terminal**: ipinapakita ng `cove call <method> '<json>'` ang resulta bilang JSON, handa para sa `jq`; kapag null ang resulta (isang Cancel, walang nahanap) wala itong ipinapakita, kaya malalaman mo sa `[ -z "$answer" ]`. Gumagana ito mula sa anumang wika at anumang Linux program. Nag-e-exit ito nang may 0 kapag gumana ang call, 1 kapag nabigo ito, 2 kapag mali ang pangalan ng method o ang mga parameter, at 130 pagkatapos ng Ctrl+C. Dalawang maiikling command: `cove notify "Title" "Text"` at `cove methods`.

Ang mga parameter at resulta ay JSON, isang simpleng paraan ng pagsulat ng data bilang text: text, mga numero, true at false, mga list at mga object. Ang mga petsa ay ISO 8601 text, tulad ng `2026-12-15` o `2026-12-15T09:30` (lokal na oras na walang zone).

Ang mga pinakamadalas gamiting method ay may maiikling pangalan sa Python at Node: `cove.notify`, `cove.speak`, `cove.copy` at `cove.paste`.

Kasama sa Cove ang `cove` module at palaging tugma sa app. Huwag mag-`pip install` o `npm install` ng package na tinatawag na `cove`; unang nahahanap ang sarili ng Cove kahit paano. Kung mas bago ang iyong Cove kaysa sa method na kailangan mo sa module, tawagin ito gamit ang pangalan: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` sa Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` sa Node.

Gumagana lang ang module sa loob ng Cove sa iPhone at iPad (`python3`, `python3-linux` at Cove `node`). Sa isang computer, o sa Linux `node-linux`, naglalabas ito ng error na `needs-app`. Maaaring gumamit ng `cove call` ang ibang mga Linux program.

<a id="errors"></a>

## Mga Error

Ang isang call na hindi gumana ay naglalabas ng `cove.CoveError` sa Python at `CoveError` sa Node. Sa terminal, ipinapakita ng `cove call` ang `cove: <code>: <message>`. Ang error ay may `code`, isang mensahe, at `retryable`, na nagsasabi kung maaaring gumana kapag sinubukan ulit mamaya.

| Code | Ano ang nangyari | Retryable |
| --- | --- | --- |
| `permission-denied` | Hindi ito pinayagan ng user (isang system permission, o terminal access). | hindi |
| `needs-foreground` | Kailangan nitong nakabukas ang Cove sa screen, at hindi ito nakabukas (isang widget button, isang Shortcuts run sa background). | oo |
| `capability-unavailable` | Hindi ito magawa ng device o system na ito: walang camera, mas lumang iOS, naka-off ang Apple Intelligence, walang network. | hindi |
| `invalid-input` | Kulang ang isang parameter, mali ang uri, o may value na hindi nito matanggap. | hindi |
| `busy` | May ibang gumagamit nito ngayon. | oo |
| `timeout` | Mas matagal ito kaysa sa pinapayagan ng method. Itinigil ito ng Cove. | oo |
| `cancelled` | Itinigil ito ng program: Ctrl+C, o naunang natapos ang program. | hindi |
| `unknown-method` | Walang ganoong method sa Cove na ito. I-update ang Cove, o suriin ang pangalan. | hindi |
| `native-error` | Nag-ulat ng error ang iOS. Sinasabi ng mensahe kung ano ito. | hindi |
| `needs-app` | Tumatakbo ang module sa labas ng Cove. | hindi |

Ano ang gagawin sa bawat isa, sa simpleng salita: [Kapag may nagkamali](troubleshooting.md).

Hindi error ang pag-cancel ng user. Kapag nag-tap ng Cancel sa isang dialog, nagsara ng picker o share sheet, nagbabalik ang call ng `None` sa Python at `null` sa Node. Palaging suriin ito.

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

## Pag-cancel gamit ang Ctrl+C

Pindutin ang Ctrl+C sa terminal habang naghihintay ang isang call, at maka-cancel din ang call: magsasara ang nakabukas na dialog, hihinto ang pagsasalita, hihinto sa pag-load ang web page. Sa Python makakakuha ka ng karaniwang `KeyboardInterrupt`. Nag-e-exit ang `cove call` nang may 130. Kapag natapos ang isang Node program, maka-cancel ang mga hindi pa tapos na call nito.

May time limit din ang bawat method. Kapag naubos ito, ika-cancel ng Cove ang call at mabibigo ito nang may `timeout`. Naghihintay ng hanggang sampung minuto ang mga dialog at picker; 30 segundo naman ang karamihan sa ibang mga call. Nakalista sa sanggunian ang limitasyon ng bawat method.

## Mga Pahintulot

Ang mga method na nagbabasa ng personal na data o gumagamit ng hardware ay nangangailangan ng system permission sa unang pagkakataon: Calendars, Reminders, Contacts, Location, Photos, Camera, Microphone, Speech Recognition, Notifications, Motion & Fitness, Bluetooth, Health at Alarms. Sinasabi ng sanggunian kung aling pahintulot ang kailangan ng bawat method.

- Ipinapakita ng unang call ang system prompt. Gawin ang unang call na iyon habang nakabukas ang Cove sa screen, halimbawa sa pamamagitan ng pagpapatakbo ng script nang isang beses mula sa editor.
- Kung tumanggi ang user, mabibigo ang mga call nang may `permission-denied`. Babaguhin ito ng user sa Settings › Apps › Cove.
- May mga bahagi na may method na nagtatanong lang, tulad ng `pim.calendar.requestAccess`. Hindi mo ito kailangan: nagtatanong ang anumang call kapag kailangan.

Sa iyo ang mga script sa Cove, kaya hindi na nagtatanong ulit ang Cove para sa bawat script. Nagpapasya ang iOS nang isang beses para sa buong Cove.

### Ang minsanang pag-apruba ng terminal

Maaaring tumakbo ang anumang Linux program sa terminal ng Cove, kabilang ang mga package na in-install mo. Kaya sa unang pagkakataon na magbasa ng isang uri ng personal na data ang isang terminal program (`cove call` o isang program na nagpapatakbo nito), tulad ng iyong calendar o lokasyon, tatanungin ka ng Cove: "Allow terminal programs to use calendar?". Itinatabi ang sagot mo para sa ganoong uri ng data.

- Hindi ito kailangan ng mga program sa Cove Python at Cove Node (`python3`, `node`, ang Run button); tanging ibang mga terminal program lang.
- Tingnan ang mga sagot mo gamit ang `cove call app.terminalAccess.list`. Kalimutan ang mga ito gamit ang `cove call app.terminalAccess.reset`, para tanungin ka ulit.
- Kung tumanggi ka, mabibigo ang call nang may `permission-denied`. Kailangan ng tanong na nakabukas ang Cove sa screen; kung wala ito, mabibigo ang call nang may `needs-foreground`.

<a id="foreground-and-background"></a>

## Foreground at background

May mga method na nagpapakita ng isang bagay sa screen: mga dialog, list, picker, ang share sheet, ang camera, mga file preview. May mga nangangailangan ng Cove sa screen para sa ibang dahilan, tulad ng kasalukuyang lokasyon. Gumagana lang ang mga ito habang nakabukas ang Cove sa screen.

Maaari ding tumakbo ang mga script nang walang window: mula sa isang Shortcuts action na hindi nagbubukas ng Cove, mula sa isang button sa home screen widget, mula sa refresh script ng isang widget. Doon, mabibigo ang mga method na iyon nang may `needs-foreground`. Gumagana ang lahat ng iba pa: mga notification, ang calendar (kapag pinayagan na), mga pag-sulat sa clipboard, ang Keychain, mga file, mga web page na hindi nakikita, mga widget.

Suriin bago ka tumawag. Ibinabalik ng `app.capabilities.get`, para sa bawat method, kung magagamit ito ngayon at dito at kung bakit hindi:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Ang dahilan ay `device` (wala nito ang device na ito), `os` (kailangan nito ng mas bagong iOS), `needs-foreground` (wala sa screen ang Cove) o `entry` (hindi ito magagamit ng ganitong paraan ng pagtakbo). Mula sa terminal, ipinapakita ng `cove methods` ang parehong listahan.

<a id="files-and-paths"></a>

## Mga file at path

Ang mga file na ginagawa ng SDK para sa iyo ay napupunta sa `~/Cove SDK/<kind>`: ang Cove SDK folder sa home folder ng terminal (`~`), na palaging mayroon ang Linux, anuman ang folder na nakabukas sa editor. Nasa loob ito ng app, kaya hindi ito ipinapakita ng Files app: para mapanatili ang isang file, ilipat ito sa folder ng Cove o sa isang project, o hayaan ang user na i-save ito gamit ang `data.fileExport.save`. Halimbawa:

- `Photos`: mga larawang pinili mo, o ang mga pinakabago mula sa iyong library.
- `Camera`: mga larawan at video na kinuha mo.
- `Scans`: mga na-scan na pahina ng dokumento.
- `Imports`: mga file na pinili mo gamit ang system file picker.
- `Clipboard`: mga larawan mula sa clipboard.
- `Recordings`: tunog na na-record mo.

Nagkakaroon din ng folder doon ang mga screenshot ng mga web page (`web.screenshot`). Ibinabalik ng mga method ang buong path ng bawat file. Gumagana ang parehong path sa Cove Python, Cove Node at sa terminal, anuman ang folder na nakabukas sa iyo. Ilipat o i-delete ang mga file na ito kapag hindi mo na kailangan.

Kapag nagbigay ka ng file path sa isang method:

- Pinakaligtas ang mga buong path: `os.path.abspath("notes.txt")` sa Python, `path.resolve('notes.txt')` sa Node.
- Ang mga parameter na may uri na `path` sa sanggunian ay kumukuha ng relative path na nakabatay sa kasalukuyang folder ng program (ang kasalukuyang folder ng terminal para sa `cove call`).
- Ang ibang mga file parameter ay nagbabasa ng relative path na nakabatay sa folder ng Cove (Documents), tulad ng `Scripts/water.py`. Pareho ang takbo ng mga script na tinukoy ng isang widget button, isang notification o isang `cove://run` link.
- Mula sa terminal, dapat nasa isang folder na binuksan ng Cove ang file (tulad ng sariling folder ng Cove o isang project na binuksan mo), hindi lang sa loob ng Linux (tulad ng `/tmp`). Gumagana rin ang home folder `~`, kung saan naroroon ang mga file sa itaas.

## Saan nagmula ang isang run

Maaaring magsimula ang iyong mga script mula sa labas ng editor: isang link, button ng home screen widget, isang na-tap na notification, o Shortcuts. Malalaman ng script kung paano ito nagsimula sa `cove.context` (Python) o `context` (Node). Binabasa ito mula sa environment variable na `COVE_CONTEXT`, kaya mababasa rin ito ng mga program sa ibang wika. Kapag mano-mano mong pinatakbo ang isang script, walang laman ito.

| `source` | Sinimulan ng | Ibang mga field |
| --- | --- | --- |
| `link` | isang `cove://run?script=...` link | `url`, `input` |
| `x-callback-url` | isang `cove://x-callback-url/run?script=...` link mula sa ibang app | `url`, `input` |
| `notification` | pag-tap sa isang notification na ipinadala gamit ang `run` | `notification`: `{ id, action }` |
| `widget` | button ng isang widget, o ang refresh script nito | `widget`, `action` (`button` o `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Mga Link:

- Pinapatakbo ng `cove://run?script=Scripts/report.py&arg=today` ang script sa isang bagong terminal, kaya makikita mo ang output nito. Ulitin ang `arg` para sa mas maraming argument; dumarating ang mga ito bilang `sys.argv[1:]` o `process.argv.slice(2)`.
- Pinapatakbo ito ng `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` nang walang window at binubuksan ang `x-success` nang may `result=<output>` (`x-error` nang may `errorMessage=` kapag nabigo ito). Magagamit ito ng mga app na nakakaintindi ng x-callback-url.
- Sa unang pagkakataon na magbanggit ng script ang isang link, magtatanong ang Cove kung patatakbuhin ito. Tatandaan ng "Always Allow" ang script na iyon.

Mula sa Shortcuts, sinisimulan ng mga action ng Cove na Run Shell Command, Run Python Code at Run Python Script ang iyong script nang hindi binubuksan ang Cove. Binabasa ng script ang input ng shortcut gamit ang `shortcuts.getInput` at itinatakda ang resulta ng action gamit ang `shortcuts.setOutput`. Tingnan ang [gabay sa Shortcuts](guides/shortcuts.md).

## Pagsusuri kung ano ang gumagana

- Inililista ng `cove methods` sa terminal ang bawat method at kung magagamit ito ngayon.
- Ibinibigay ng `app.capabilities.get` ang pareho sa isang script, kasama ang bersyon ng SDK at ang bersyon ng system.
- Sinasabi ng entry sa sanggunian ng bawat method kung saan ito gumagana, aling pahintulot ang kailangan nito, ang time limit nito, at ang bersyon ng Cove na nagdagdag nito.

Para sa mga taong nagtatrabaho mismo sa Cove: may self-test ang SDK sa `sdk/tests` ng source code ng Cove. Pinapatakbo nito ang bawat method na kaya nito sa Python, Node at sa terminal, sa isang simulator, at inililista ang mga pagsusuring tao lang ang makakagawa.
