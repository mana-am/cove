# Keyrðu skriptur úr Flýtileiðum og tenglum

Aðgerðir Cove í Flýtileiðum keyra skriptur í Python, Node eða skel án þess að opna Cove. `shortcuts.getInput` tekur við texta og `shortcuts.setOutput` skilar honum. `shortcuts.run` keyrir flýtileið úr skriptu og `cove://run`-tenglar ræsa skriptu hvaðan sem er.

## Aðgerðir Cove í Flýtileiðum

| Aðgerð | Hvað hún gerir |
| --- | --- |
| **Run Python Code** | Keyrir kóðann sem þú slærð inn í Cove Python án þess að opna Cove. Viðföngin fara í `sys.argv[1:]`. Skilar því sem kóðinn skrifaði út. |
| **Run Python Script** | Keyrir `.py`-skrá úr Cove-möppunni, til dæmis `Scripts/report.py`, án þess að opna Cove. Viðföngin fara í `sys.argv[1:]`. |
| **Run Shell Command** | Keyrir skipun í Linux-umhverfi Cove úr Cove-möppunni án þess að opna Cove. Inntakið fer í staðlað inntak skipunarinnar. Notaðu aðgerðina fyrir Node (`node Scripts/tool.mjs`), Bash og önnur mál. |
| **Run Command in Cove** | Opnar Cove og keyrir skipunina í nýjum terminal þar sem þú sérð úttakið. |

Allar aðgerðirnar virka í persónulegri sjálfvirkni og með Siri. Fyrir fyrstu þrjár geturðu kveikt á Stop if It Fails til að stöðva flýtileiðina ef skriptan lýkur með villu.

## Inntak og úttak

`shortcuts.getInput()` skilar textanum sem flýtileiðin sendi í þessari keyrslu, úr reitnum Input í **Run Shell Command**. Aðferðin skilar `None` (í Node `null`) ef keyrslan kom ekki úr Flýtileiðum. Í Python-aðgerðunum sendirðu texta í Arguments og lest hann úr `sys.argv`.

`shortcuts.setOutput` tilgreinir hvað aðgerðin skilar og kemur í stað alls þess sem skriptan skrifaði út. Texti skilar sér óbreyttur og listar og hlutir sem JSON-texti. Aðferðin skilar ósönnu gildi ef Flýtileiðir ræstu keyrsluna ekki.

Hér er Python-skripta fyrir **Run Shell Command** með skipuninni `python3 Scripts/words.py` og texta í Input.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Flýtileiðin fær `{"words": 12, "characters": 64}`. Notaðu Get Dictionary from Input til að lesa gildin.

Hér er sama dæmi í Node með skipuninni `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Í Bash geturðu notað skipanirnar í terminalnum.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Hvað virkar án glugga

Aðgerðirnar hér að ofan, græjuhnappar og tenglar með x-callback-url keyra skriptuna á meðan Cove er lokað. Við þær aðstæður gildir eftirfarandi.

- Aðferðir sem þurfa engan glugga virka, til dæmis tilkynningar, dagatal, áminningar, tengiliðir, skrár, lyklakippan, iCloud, `web.evaluate`, líkanið í tækinu og græjur.
- Aðferðir sem birta eitthvað eða þurfa Cove á skjánum skila `needs-foreground`. Þar á meðal eru `ui.*`, valgluggar, myndavélin, deilingarvalmyndin, lestur klippiborðs, núverandi staðsetning, snertisvörun og `shortcuts.run`.
- Aðeins er beðið um leyfi þegar Cove er opið. Keyrðu skriptuna einu sinni í Cove og svaraðu spurningunum áður en þú gerir keyrsluna sjálfvirka.
- Forrit í bakgrunni fá minna minni. Kerfið gæti stöðvað krefjandi skriptur, til dæmis þær sem vinna með stór NumPy-fylki eða stórar Pandas-töflur. Notaðu **Run Command in Cove** fyrir þær.

Þú getur athugað fyrir fram hvað virkar. `cove.app.capabilities.get()["methods"]["ui.alert"]` skilar `{"available": false, "reason": "needs-foreground"}` þegar enginn gluggi er opinn.

## Keyrðu flýtileið úr skriptu

`shortcuts.run` opnar Flýtileiðir, keyrir flýtileiðina sem ber nákvæmlega uppgefna heitið, fer aftur í Cove og skilar úttaki flýtileiðarinnar sem texta. Cove þarf að vera opið á skjánum.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Aðferðin skilar `None` (`null`) ef flýtileiðin skilar engu eða þú stöðvar hana. Ef Flýtileiðir fara ekki aftur í Cove kemur `timeout` eftir `timeout` sekúndur (300 sjálfgefið). `shortcuts.open(name="Log Water")` birtir flýtileiðina eina og sér.

## Ræstu skriptu með tengli

Forrit, vefsíða eða flýtileið (Open URLs) getur ræst skriptu í Cove-möppunni.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` er full slóð eða slóð miðað við Cove-möppuna. Skriptur í Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby og skel virka.
- Hvert `arg` verður að einu viðfangi (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` bætir við texta sem skriptan finnur í `cove.context["input"]`.
- Cove opnast og keyrir skriptuna í nýjum terminal. Í fyrsta sinn biður Cove þig að velja Run, Always Allow eða Cancel. Hvaða vefsíða sem er getur opnað slíkan tengil, svo leyfðu aðeins skriptum sem þú treystir að keyra með þessum hætti.

Til að keyra skriptu án þess að opna terminal og fá úttakið til baka skaltu nota x-callback-url.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Ef skriptan lýkur með stöðukóðanum 0 opnar Cove `x-success` með `result=<what it printed>`. Annars opnar það `x-error` með `errorMessage` og `errorCode`.

## Hvað ræsti skriptuna?

`cove.context` (Python) og `context` (Node) segja skriptunni hvernig hún var ræst. Gildið er `{}` ef þú keyrðir hana sjálf eða sjálfur og líka ef hún var keyrð úr aðgerð í Flýtileiðum (notaðu þá `shortcuts.getInput()`).

| `source` | Ræst af | Einnig í samhenginu |
| --- | --- | --- |
| `link` | `cove://run`-tengli | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run`-tengli | `url`, `input` |
| `notification` | Pikki á tilkynningu sem var send með `run` | `notification` geymir `{id, action}` (`open` eða auðkenni hnappsins) |
| `widget` | Hnappi eða uppfærsluskriptu græju | `widget` (auðkenni hennar), `action` (`button` eða `refresh`) |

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

Samhengið er geymt sem JSON í umhverfisbreytunni `COVE_CONTEXT`, svo skeljaskriptur og önnur forritunarmál geta líka lesið það.

## Ef eitthvað fer úrskeiðis

- Ef aðgerðin skilar engu skrifaði skriptan ekkert út og kallaði ekki á `setOutput`. Skoðaðu Recent Runs í Cove (líka fáanlegt sem græja) til að sjá hvað gerðist.
- `needs-foreground` þýðir að skriptan notaði aðferð sem þarf Cove á skjánum. Sjá listann hér að ofan.
- `permission-denied` þýðir að leyfi var hafnað. Veittu leyfið í Settings › Apps › Cove.
- Ef tengill gerir ekkert finnst `script`-slóðin ekki í Cove-möppunni eða þú pikkaðir á Cancel.

## Næstu skref

- Í möppunni `cove-sdk` í dæmasafni Cove eru `shortcuts_io.sh` (inntak og úttak með Run Shell Command) og `run_from_link.py` (ræsing úr `cove://run`-tengli eða Spotlight-atriði og upplýsingar úr `cove.context`).
- [Dagurinn þinn í einni morguntilkynningu](morning-agenda.md) keyrir sjálfkrafa á hverjum morgni.
- [Vistaðu vefsíðu sem Markdown](save-web-page.md) keyrir með flýtileið úr deilingarvalmynd Safari.
- Í [Hugtökum](../concepts.md) er fjallað nánar um leyfi, bakgrunnskeyrslu og villur.
