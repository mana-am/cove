# Rith scripteanna ó Aicearraí agus ó naisc

Ritheann gníomhartha Aicearraí Cove scripteanna Python, Node nó blaoisce agus Cove dúnta. Glacann `shortcuts.getInput` le téacs isteach agus seolann `shortcuts.setOutput` téacs amach. Glaonn `shortcuts.run` ar aicearra ó script, agus tosaíonn naisc `cove://run` script ó áit ar bith.

## Gníomhartha Cove in Aicearraí

| Gníomh | An obair a dhéanann sé |
| --- | --- |
| **Rith Cód Python** | Ritheann sé an cód a chlóscríobhann tú in Cove Python agus Cove dúnta. Cuirtear na hargóintí in `sys.argv[1:]`. Tugann sé aschur clóite an chóid ar ais. |
| **Rith Script Python** | Ritheann sé comhad `.py` ó fhillteán Cove, mar shampla `Scripts/report.py`, agus Cove dúnta. Cuirtear na hargóintí in `sys.argv[1:]`. |
| **Rith Ordú Blaoisce** | Ritheann sé ordú i dtimpeallacht Linux Cove, i bhfillteán Cove agus an aip dúnta. Cuirtear ionchur ar fáil mar ionchur caighdeánach. Úsáid é le haghaidh Node (`node Scripts/tool.mjs`), Bash agus teangacha eile. |
| **Rith Ordú in Cove** | Osclaíonn sé Cove agus ritheann sé an t-ordú i dteirminéal nua, áit a bhfeicfidh tú an t-aschur. |

Oibríonn siad ar fad in uathoibrithe pearsanta agus le Siri. Sna chéad trí ghníomh, is féidir Stop má Theipeann Air a chasadh air chun an t-aicearra a stopadh nuair a scoireann an script le hearráid.

## Ionchur agus aschur

Tugann `shortcuts.getInput()` ar ais an téacs a thug an t-aicearra don rith seo, is é sin Ionchur **Rith Ordú Blaoisce**. Má thosaigh an rith taobh amuigh d’Aicearraí, faightear `None` (in Node, `null`). I ngníomhartha Python, tabhair téacs mar Argóintí agus léigh `sys.argv`.

Socraíonn `shortcuts.setOutput` an toradh a thugann an gníomh ar ais in áit aschur clóite iomlán na scripte. Tugtar téacs ar ais mar atá, agus tiontaítear liostaí agus réada go téacs JSON. Tugann sé false ar ais mura ndearna Aicearraí an script a thosú.

Seo script Python le haghaidh **Rith Ordú Blaoisce** leis an ordú `python3 Scripts/words.py` agus téacs éigin mar Ionchur:

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Faigheann an t-aicearra `{"words": 12, "characters": 64}`. Úsáid Faigh Foclóir ón Ionchur chun na luachanna a léamh.

Seo an rud céanna in Node leis an ordú `node Scripts/words.mjs`:

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Agus seo é in Bash trí ordú an teirminéil:

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## A n-oibríonn gan fhuinneog

Ritheann na gníomhartha thuas, cnaipí giuirléide agus naisc x-callback-url do script agus Cove dúnta. Sa chás sin:

- Oibríonn modhanna a fheidhmíonn sa chúlra, amhail fógraí, an féilire, meabhrúcháin, teagmhálaithe, comhaid, an eochairshlabhra, iCloud, `web.evaluate`, an tsamhail ar an ngléas agus giuirléidí.
- Teipeann ar mhodhanna a thaispeánann rud éigin nó a bhfuil Cove de dhíth orthu ar an scáileán le `needs-foreground`. Ina measc tá `ui.*`, roghnóirí, an ceamara, an bhileog chomhroinnte, léamh na gearrthaisce, an suíomh reatha, haiptic agus `shortcuts.run`.
- Iarrtar cead agus Cove ar oscailt amháin. Rith an script uair amháin in Cove, freagair na ceisteanna agus ansin uathoibrigh í.
- Faigheann aipeanna sa chúlra níos lú cuimhne. D’fhéadfadh an córas scripteanna troma a stopadh, mar shampla scripteanna le heagair mhóra NumPy nó táblaí móra Pandas. Úsáid **Rith Ordú in Cove** dóibh sin.

Is féidir leat seiceáil a dhéanamh roimh ré. Tugann `cove.app.capabilities.get()["methods"]["ui.alert"]` `{"available": false, "reason": "needs-foreground"}` ar ais nuair nach bhfuil fuinneog ann.

## Rith aicearra ó script

Osclaíonn `shortcuts.run` an aip Aicearraí, ritheann sé aicearra faoina ainm beacht, filleann sé ar Cove agus tugann sé aschur an aicearra ar ais mar théacs. Caithfidh Cove a bheith ar oscailt ar an scáileán.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Tugann sé `None` (`null`) ar ais mura dtugann an t-aicearra aschur nó má stopann tú é. Teipeann air le `timeout` tar éis `timeout` soicind (300 de réir réamhshocraithe) mura bhfilleann Aicearraí ar Cove. Ní dhéanann `shortcuts.open(name="Log Water")` ach an t-aicearra a thaispeáint.

## Tosaigh script le nasc

Is féidir le haip, leathanach gréasáin nó aicearra ar bith (Oscail URLanna) script i bhfillteán Cove a thosú:

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- Is conair í `script` atá coibhneasta le fillteán Cove, nó is conair absalóideach í. Oibríonn scripteanna Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby agus blaoisce.
- Is argóint amháin é gach `arg` (`sys.argv[1:]`, `process.argv.slice(2)`).
- Cuireann `input=` téacs leis a aimsíonn an script in `cove.context["input"]`.
- Osclaíonn Cove agus ritheann sé an script i dteirminéal nua. An chéad uair, tugann Cove na roghanna Rith, Ceadaigh i gCónaí agus Cealaigh duit. Is féidir le leathanach gréasáin ar bith nasc mar seo a oscailt, mar sin ná tabhair cead ach do scripteanna a bhfuil muinín agat astu.

Chun script a rith gan teirminéal a oscailt agus an t-aschur a fháil ar ais, úsáid an leagan x-callback-url:

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Má chríochnaíonn an script le stádas 0, osclaíonn Cove `x-success` le `result=<what it printed>`. Murach sin, osclaíonn sé `x-error` le `errorMessage` agus `errorCode`.

## Conas a tosaíodh an script

Insíonn `cove.context` (Python) agus `context` (Node) don script conas a tosaíodh í. Faightear `{}` má ritheann tú féin í nó má thosaíonn gníomh Aicearraí í. Úsáid `shortcuts.getInput()` i ngníomh Aicearraí.

| `source` | A thosaigh é | Sa chomhthéacs freisin |
| --- | --- | --- |
| `link` | nasc `cove://run` | `url`, `input` |
| `x-callback-url` | nasc `cove://x-callback-url/run` | `url`, `input` |
| `notification` | tapáil ar fhógra a seoladh le `run` | `notification` ina bhfuil `{id, action}` (`open` nó aitheantas an chnaipe) |
| `widget` | cnaipe giuirléide nó a script athnuachana | `widget` (a aitheantas), `action` (`button` nó `refresh`) |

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

Tá an comhthéacs ar fáil mar JSON san athróg timpeallachta `COVE_CONTEXT`. Is féidir le scripteanna blaoisce agus teangacha eile é a léamh freisin.

## Fadhbanna a d’fhéadfadh teacht chun cinn

- Toradh folamh. Níor phriontáil an script aon rud agus níor ghlaoigh sí ar `setOutput`. Féach ar Rite le Déanaí in Cove (ar fáil mar ghiuirléid freisin) chun a fháil amach cad a tharla.
- `needs-foreground` — d’úsáid an script modh a bhfuil Cove de dhíth air ar an scáileán. Féach ar an liosta thuas.
- `permission-denied` — diúltaíodh cead. Cumasaigh é in Socruithe › Aipeanna › Cove.
- Nasc gan toradh. Níl conair `script` ann i bhfillteán Cove nó thapáil tú Cealaigh.

## Na chéad chéimeanna eile

- I bhfillteán `cove-sdk` i samplaí Cove, tá `shortcuts_io.sh` (ionchur agus aschur le Rith Ordú Blaoisce) agus `run_from_link.py` (nasc `cove://run` agus mír Spotlight a thosaíonn í, agus an méid a deir `cove.context`).
- Ritheann [Do lá in aon fhógra maidine amháin](morning-agenda.md) gach maidin ó uathoibriú.
- Ritheann [Sábháil leathanach gréasáin mar Markdown](save-web-page.md) ó roghchlár comhroinnte Safari trí aicearra.
- Tá tuilleadh faoi cheadanna, rith sa chúlra agus earráidí in [Coincheapa](../concepts.md).
