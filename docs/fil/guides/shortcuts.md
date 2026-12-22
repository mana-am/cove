# Magpatakbo ng mga script mula sa Shortcuts at mga link

Pinapatakbo ng mga action ng Cove sa Shortcuts ang mga script mo sa Python, Node o shell habang sarado ang Cove. Nagpapasa ng text papasok at palabas ang `shortcuts.getInput` at `shortcuts.setOutput`. Tumatawag ng shortcut mula sa script ang `shortcuts.run`, at makapagsisimula ka ng script kahit saan gamit ang mga link na `cove://run`.

## Mga action ng Cove sa Shortcuts

| Action | Ginagawa nito |
| --- | --- |
| **Run Python Code** | Pinapatakbo sa Cove Python ang code na tina-type mo habang sarado ang Cove. Napupunta ang Arguments sa `sys.argv[1:]`. Ibinabalik nito ang na-print ng code. |
| **Run Python Script** | Pinapatakbo ang `.py` file mula sa folder ng Cove, gaya ng `Scripts/report.py`, habang sarado ang Cove. Napupunta ang Arguments sa `sys.argv[1:]`. |
| **Run Shell Command** | Pinapatakbo ang command sa Linux ng Cove sa folder ng Cove habang sarado ang app. Nagiging standard input ang Input. Gamitin ito para sa Node (`node Scripts/tool.mjs`), Bash at iba pang wika. |
| **Run Command in Cove** | Binubuksan ang Cove at pinapatakbo ang command sa bagong terminal, kung saan makikita mo ang output. |

Gumagana ang lahat sa mga personal na automation at sa Siri. Sa unang tatlo, puwede mong i-on ang Stop if It Fails para huminto ang shortcut kapag natapos ang script nang may error.

## Input at output

Ibinabalik ng `shortcuts.getInput()` ang text na ipinasa ng shortcut sa script, mula sa Input ng **Run Shell Command**. Ibinabalik nito ang `None` (sa Node, `null`) kapag iba ang nagpatakbo sa script. Para sa mga Python action, ipasa ang text bilang Arguments at basahin ang `sys.argv`.

Itinatakda ng `shortcuts.setOutput` ang eksaktong ibabalik ng action kapalit ng buong na-print ng script. Ibinabalik ang text nang direkta at ang mga listahan at object bilang JSON na text. Nagbabalik ito ng false kapag iba ang nagpatakbo sa script.

Narito ang Python script para sa **Run Shell Command** gamit ang command na `python3 Scripts/words.py` at text sa Input:

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Nakukuha ng shortcut ang `{"words": 12, "characters": 64}`. Gamitin ang Get Dictionary from Input para basahin ang mga value.

Narito rin ito sa Node gamit ang command na `node Scripts/words.mjs`:

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Sa Bash, gamitin ang command sa terminal:

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Ano ang gumagana kahit walang window

Pinapatakbo ng mga action sa itaas, mga button sa widget at mga link na may x-callback-url ang script habang sarado ang Cove. Sa ganitong sitwasyon:

- Gumagana ang mga method na kayang tumakbo sa background, gaya ng mga notification, kalendaryo, mga paalala, mga contact, mga file, Keychain, iCloud, `web.evaluate`, modelo sa device at mga widget.
- Nagbabalik ng `needs-foreground` ang mga method na may ipinapakita o kailangan ang Cove sa screen, gaya ng `ui.*`, mga tagapili, camera, share sheet, pagbasa ng clipboard, kasalukuyang lokasyon, haptics at `shortcuts.run`.
- Kailangang bukas ang Cove para makahingi ng pahintulot. Patakbuhin muna ang script sa Cove, sagutin ang mga tanong at saka ito i-automate.
- Mas kaunti ang memory para sa mga app sa background. Maaaring ihinto ng system ang mabibigat na script (gaya ng may malalaking NumPy array o Pandas table). Gamitin ang **Run Command in Cove** para sa mga iyon.

Puwede mong alamin ito bago mo subukan. Nagbabalik ang `cove.app.capabilities.get()["methods"]["ui.alert"]` ng `{"available": false, "reason": "needs-foreground"}` kapag walang window.

## Magpatakbo ng shortcut mula sa script

Binubuksan ng `shortcuts.run` ang Shortcuts app, pinapatakbo ang shortcut na may eksaktong pangalang ibinigay mo, bumabalik sa Cove at ibinabalik ang output bilang text. Kailangang bukas sa screen ang Cove.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Nagbabalik ito ng `None` (`null`) kapag walang output ang shortcut o pinahinto mo ito. Kapag walang tugon ang Shortcuts, maglalabas ito ng `timeout` pagkalipas ng `timeout` segundo (300 bilang default). Ipinapakita lang ng `shortcuts.open(name="Log Water")` ang shortcut.

## Magsimula ng script gamit ang link

Makapagsisimula ng script sa folder ng Cove ang anumang app, web page o shortcut (Open URLs):

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- Ang `script` ay path na relative sa folder ng Cove o absolute path. Gumagana ang mga script sa Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby at shell.
- Nagiging isang argument ang bawat `arg` (`sys.argv[1:]`, `process.argv.slice(2)`).
- Nagdaragdag ang `input=` ng text na makikita ng script sa `cove.context["input"]`.
- Magbubukas ang Cove at patatakbuhin ito sa bagong terminal. Sa unang beses, papipiliin ka ng Cove sa Run, Always Allow o Cancel. Kayang magbukas ng ganitong link ng anumang web page, kaya payagan lang ang mga script na pinagkakatiwalaan mong tumakbo sa ganitong paraan.

Para patakbuhin ang script nang walang terminal na bubuksan at makuha ang output nito, gamitin ang anyong x-callback-url:

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Kapag nagtapos ang script na may status na 0, bubuksan ng Cove ang `x-success` na may `result=<what it printed>`. Sa ibang status, bubuksan nito ang `x-error` na may `errorMessage` at `errorCode`.

## Saan nagsimula ang script

Sinasabi ng `cove.context` (Python) at `context` (Node) kung paano sinimulan ang script. Pareho itong `{}` kapag ikaw mismo ang nagpatakbo o kapag mula ito sa Shortcuts action (gamitin ang `shortcuts.getInput()` doon).

| `source` | Nagpatakbo sa script | Kasama rin sa context |
| --- | --- | --- |
| `link` | link na `cove://run` | `url`, `input` |
| `x-callback-url` | link na `cove://x-callback-url/run` | `url`, `input` |
| `notification` | pag-tap sa notification na ipinadala gamit ang `run` | `notification`: `{id, action}` (`open` o ang ID ng button) |
| `widget` | button o script sa pag-refresh ng widget | `widget` (ang ID nito), `action` (`button` o `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

Nasa environment variable na `COVE_CONTEXT` ang context bilang JSON, kaya mababasa rin ito ng mga shell script at program sa ibang wika.

## Mga posibleng problema

- Walang ibinabalik ang action. Walang na-print ang script at wala ring tawag sa `setOutput`. Tingnan ang Recent Runs sa Cove (may widget din ito) para malaman ang nangyari.
- `needs-foreground`. Gumamit ang script ng method na nangangailangan ng Cove sa screen. Tingnan ang listahan sa itaas.
- `permission-denied`. Tinanggihan ang isang pahintulot. I-on ito sa Settings › Apps › Cove.
- Walang nangyayari sa pagbukas ng link. Walang katumbas na file ang path na `script` sa folder ng Cove, o tinap mo ang Cancel.

## Mga susunod na hakbang

- Nasa folder na `cove-sdk` sa Examples ng Cove ang mga handa nang patakbuhing `shortcuts_io.sh` (input at output gamit ang Run Shell Command) at `run_from_link.py` (link na `cove://run` at item sa Spotlight na nagpapasimula nito, kasama ang laman ng `cove.context`).
- Patakbuhin ang [Ang iskedyul mo sa isang notification tuwing umaga](morning-agenda.md) tuwing umaga mula sa automation.
- Patakbuhin ang [Mag-save ng web page bilang Markdown](save-web-page.md) mula sa share menu ng Safari gamit ang shortcut.
- Basahin ang [Mga konsepto](../concepts.md) para sa detalye tungkol sa mga pahintulot, pagtakbo sa background at mga error.
