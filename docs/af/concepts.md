# Konsepte

Hierdie bladsy verduidelik hoe die Cove SDK werk: hoe 'n roep beweeg, wat verkeerd kan loop, watter toestemmings dit nodig het, wat in die agtergrond werk en waar lêers gaan. Lees dit een keer; die gidse en die verwysing bou hierop voort.

## Hoe 'n roep werk

Elke metode het een volle naam, soos `pim.calendar.getEvents`. Cove hou een tabel van hierdie metodes. Python, Node en die terminaal bereik almal dieselfde tabel, sodat dieselfde metode oral dieselfde optree.

- **Python** (Cove Python: `python3` in Cove se terminaal, die Run-knoppie, notaboeke, die Kortpaaie-aksies): `import cove`. 'n Roep wag totdat dit klaar is en gee die resultaat terug. Name gebruik onderstrepe (`cove.pim.calendar.get_events`) en elke parameter word benoem (`start_date="2026-12-15"`). Terwyl 'n roep wag, bly ander Python-drade loop.
- **Node** (Cove Node: `node` in Cove se terminaal en die Run-knoppie): `import { pim } from 'cove'` of `const { pim } = require('cove')`. 'n Roep gee 'n Promise terug. Name gebruik camelCase en die parameters is een objek (`{ startDate: '2026-12-15' }`).
- **Die terminaal**: `cove call <method> '<json>'` druk die resultaat as JSON, gereed vir `jq`; wanneer die resultaat null is ('n Kanselleer, niks gevind nie) druk dit niks nie, so `[ -z "$answer" ]` sê vir jou. Dit werk vanuit enige taal en enige Linux-program. Dit sluit af met 0 wanneer die roep gewerk het, 1 wanneer dit misluk het, 2 wanneer die metodenaam of die parameters verkeerd is, en 130 ná Ctrl+C. Twee kort opdragte: `cove notify "Title" "Text"` en `cove methods`.

Parameters en resultate is JSON, 'n eenvoudige manier om data as teks te skryf: teks, getalle, waar en onwaar, lyste en objekte. Datums is ISO 8601-teks, soos `2026-12-15` of `2026-12-15T09:30` (plaaslike tyd sonder 'n sone).

Die mees gebruikte metodes het kort name in Python en Node: `cove.notify`, `cove.speak`, `cove.copy` en `cove.paste`.

Die `cove`-module kom saam met Cove en stem altyd ooreen met die app. Moenie `pip install` of `npm install` op 'n pakket genaamd `cove` gebruik nie; Cove se eie een word in elk geval eerste gevind. As jou Cove nuwer is as 'n metode wat jy in die module nodig het, roep dit by die naam: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` in Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` in Node.

Die module werk slegs binne Cove op iPhone en iPad (`python3`, `python3-linux` en Cove `node`). Op 'n rekenaar, of in die Linux `node-linux`, gee dit die fout `needs-app`. Ander Linux-programme kan `cove call` gebruik.

<a id="errors"></a>

## Foute

'n Roep wat nie werk nie, gee `cove.CoveError` in Python en `CoveError` in Node. In die terminaal druk `cove call` `cove: <code>: <message>`. Die fout het 'n `code`, 'n boodskap en `retryable`, wat sê of dit later weer kan werk as jy dit weer probeer.

| Kode | Wat gebeur het | Herhaalbaar |
| --- | --- | --- |
| `permission-denied` | Die gebruiker het dit nie toegelaat nie ('n stelseltoestemming of terminaaltoegang). | nee |
| `needs-foreground` | Dit het Cove oop op die skerm nodig, en Cove is nie ('n legstuk-knoppie, 'n Kortpaaie-lopie in die agtergrond). | ja |
| `capability-unavailable` | Hierdie toestel of stelsel kan dit nie doen nie: geen kamera, 'n ouer iOS, Apple Intelligence af, geen netwerk. | nee |
| `invalid-input` | 'n Parameter ontbreek, het die verkeerde tipe of 'n waarde wat dit nie kan aanvaar nie. | nee |
| `busy` | Iets anders gebruik dit tans. | ja |
| `timeout` | Dit het langer geneem as wat die metode toelaat. Cove het dit gestop. | ja |
| `cancelled` | Die program het dit gestop: Ctrl+C, of die program het eerste geëindig. | nee |
| `unknown-method` | Geen so 'n metode in hierdie Cove nie. Dateer Cove op, of gaan die naam na. | nee |
| `native-error` | iOS het 'n fout aangemeld. Die boodskap sê wat dit was. | nee |
| `needs-app` | Die module loop buite Cove. | nee |

Wat om oor elkeen te doen, in gewone woorde: [Wanneer iets verkeerd loop](troubleshooting.md).

'n Gebruiker wat kanselleer, is nie 'n fout nie. Wanneer iemand op Kanselleer in 'n dialoog tik, 'n kieser of 'n deelblad toemaak, gee die roep `None` in Python en `null` in Node terug. Gaan dit altyd na.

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

## Kanselleer met Ctrl+C

Druk Ctrl+C in die terminaal terwyl 'n roep wag, en die roep word ook gekanselleer: 'n oop dialoog sluit, spraak stop, 'n webblad hou op laai. In Python kry jy die gewone `KeyboardInterrupt`. `cove call` sluit af met 130. Wanneer 'n Node-program eindig, word sy onvoltooide roepe gekanselleer.

Elke metode het ook 'n tydsbeperking. Wanneer dit uitloop, kanselleer Cove die roep en misluk dit met `timeout`. Dialoë en kiesers wag tot tien minute; die meeste ander roepe 30 sekondes. Die verwysing lys elke metode se beperking.

## Toestemmings

Metodes wat persoonlike data lees of hardeware gebruik, het die eerste keer die stelseltoestemming nodig: Kalenders, Aanmanings, Kontakte, Ligging, Foto's, Kamera, Mikrofoon, Spraakherkenning, Kennisgewings, Beweging en Fiksheid, Bluetooth, Gesondheid en Alarms. Die verwysing sê watter toestemming elke metode nodig het.

- Die eerste roep wys die stelselversoek. Maak daardie eerste roep met Cove oop op die skerm, byvoorbeeld deur die skrip een keer vanuit die redigeerder te laat loop.
- As die gebruiker nee sê, misluk roepe met `permission-denied`. Die gebruiker verander dit in Instellings › Apps › Cove.
- Sommige areas het 'n metode wat slegs vra, soos `pim.calendar.requestAccess`. Jy het dit nie nodig nie: enige roep vra wanneer dit nodig is.

Skripte in Cove is joune, so Cove vra nie weer vir elke skrip nie. iOS besluit een keer vir die hele Cove.

### Die terminaal se eenmalige goedkeuring

Enige Linux-program kan in Cove se terminaal loop, insluitend pakkette wat jy geïnstalleer het. Dus, die eerste keer dat 'n terminaalprogram (`cove call` of 'n program wat dit laat loop) een soort persoonlike data lees, soos jou kalender of jou ligging, vra Cove jou: "Laat terminaalprogramme toe om kalender te gebruik?". Jou antwoord word vir daardie soort data gestoor.

- Programme in Cove Python en Cove Node (`python3`, `node`, die Run-knoppie) het dit nie nodig nie; slegs ander terminaalprogramme doen.
- Sien jou antwoorde met `cove call app.terminalAccess.list`. Vergeet dit met `cove call app.terminalAccess.reset`, sodat jy weer gevra word.
- As jy nee gesê het, misluk die roep met `permission-denied`. Die vraag het Cove op die skerm nodig; daarsonder misluk die roep met `needs-foreground`.

<a id="foreground-and-background"></a>

## Voorgrond en agtergrond

Sommige metodes wys iets op die skerm: dialoë, lyste, kiesers, die deelblad, die kamera, lêervoorskoue. Sommige het Cove om ander redes op die skerm nodig, soos die huidige ligging. Hulle werk slegs terwyl Cove oop op die skerm is.

Skripte kan ook sonder 'n venster loop: vanuit 'n Kortpaaie-aksie wat nie Cove oopmaak nie, vanuit 'n knoppie op 'n tuisskerm-legstuk, vanuit 'n legstuk se verfrissingskrip. Daar misluk daardie metodes met `needs-foreground`. Alles anders werk: kennisgewings, die kalender (sodra dit toegelaat is), die knipbord-skrywings, die Sleutelhanger, lêers, webblaaie buite sig, legstukke.

Gaan na voordat jy roep. `app.capabilities.get` gee vir elke metode terug of dit hier en nou gebruik kan word en hoekom nie:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Die rede is `device` (hierdie toestel het dit nie), `os` (dit het 'n nuwer iOS nodig), `needs-foreground` (Cove is nie op die skerm nie) of `entry` (hierdie manier van loop kan dit nie gebruik nie). Vanuit die terminaal wys `cove methods` dieselfde lys.

<a id="files-and-paths"></a>

## Lêers en paaie

Lêers wat die SDK vir jou maak, gaan na `~/Cove SDK/<kind>`: die Cove SDK-vouer in die terminaal se tuisvouer (`~`), wat Linux altyd het, ongeag watter vouer die redigeerder oop het. Dit is binne die app, so die Lêers-app wys dit nie: om 'n lêer te hou, skuif dit na Cove se vouer of 'n projek, of laat die gebruiker dit stoor met `data.fileExport.save`. Byvoorbeeld:

- `Photos`: foto's wat jy gekies het, of die nuutstes uit jou biblioteek.
- `Camera`: foto's en video's wat jy geneem het.
- `Scans`: geskandeerde dokumentbladsye.
- `Imports`: lêers wat jy met die stelsellêerkieser gekies het.
- `Clipboard`: beelde vanaf die knipbord.
- `Recordings`: klank wat jy opgeneem het.

Skermkiekies van webblaaie (`web.screenshot`) kry ook 'n vouer daar. Metodes gee die volle pad van elke lêer terug. Dieselfde pad werk in Cove Python, Cove Node en die terminaal, ongeag watter vouer jy oop het. Skuif of skrap hierdie lêers wanneer jy dit nie meer nodig het nie.

Wanneer jy 'n metode 'n lêerpad gee:

- Volle paaie is die veiligste: `os.path.abspath("notes.txt")` in Python, `path.resolve('notes.txt')` in Node.
- Parameters waarvan die tipe `path` in die verwysing is, neem 'n relatiewe pad as relatief tot die program se huidige vouer (die terminaal se huidige vouer vir `cove call`).
- Ander lêerparameters lees 'n relatiewe pad as relatief tot Cove se vouer (Documents), soos `Scripts/water.py`. Skripte wat deur 'n legstuk-knoppie, 'n kennisgewing of 'n `cove://run`-skakel genoem word, werk op dieselfde manier.
- Vanuit die terminaal moet die lêer in 'n vouer wees wat Cove oopgemaak het (soos Cove se eie vouer of 'n projek wat jy oopgemaak het), nie net binne Linux (soos `/tmp`) nie. Die tuisvouer `~` werk ook, wat is waar die lêers hierbo is.

## Waar 'n lopie vandaan gekom het

Jou skripte kan van buite die redigeerder begin: 'n skakel, 'n tuisskerm-legstuk se knoppie, 'n getikte kennisgewing of Kortpaaie. Die skrip vind uit hoe dit begin het in `cove.context` (Python) of `context` (Node). Dit word gelees vanuit die omgewingsveranderlike `COVE_CONTEXT`, so programme in ander tale kan dit ook lees. Wanneer jy 'n skrip met die hand laat loop, is dit leeg.

| `source` | Begin deur | Ander velde |
| --- | --- | --- |
| `link` | 'n `cove://run?script=...`-skakel | `url`, `input` |
| `x-callback-url` | 'n `cove://x-callback-url/run?script=...`-skakel vanuit 'n ander app | `url`, `input` |
| `notification` | tik op 'n kennisgewing wat met `run` gestuur is | `notification`: `{ id, action }` |
| `widget` | 'n legstuk se knoppie, of sy verfrissingskrip | `widget`, `action` (`button` of `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Skakels:

- `cove://run?script=Scripts/report.py&arg=today` laat loop die skrip in 'n nuwe terminaal, sodat jy sy afvoer sien. Herhaal `arg` vir meer argumente; hulle kom aan as `sys.argv[1:]` of `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` laat loop dit sonder 'n venster en maak `x-success` oop met `result=<output>` (`x-error` met `errorMessage=` wanneer dit misluk). Apps wat x-callback-url praat, kan dit gebruik.
- Die eerste keer dat 'n skakel 'n skrip noem, vra Cove of dit moet loop. "Laat altyd toe" onthou daardie skrip.

Vanuit Kortpaaie begin Cove se aksies Run Shell Command, Run Python Code en Run Python Script jou skrip sonder om Cove oop te maak. Die skrip lees die kortpad se invoer met `shortcuts.getInput` en stel die aksie se resultaat met `shortcuts.setOutput`. Sien die [Kortpaaie-gids](guides/shortcuts.md).

## Gaan na wat werk

- `cove methods` in die terminaal lys elke metode en of dit nou gebruik kan word.
- `app.capabilities.get` gee dieselfde in 'n skrip, met die SDK-weergawe en die stelselweergawe.
- Elke metode se verwysingsinskrywing sê waar dit werk, watter toestemming dit nodig het, sy tydsbeperking en die Cove-weergawe wat dit bygevoeg het.

Vir mense wat aan Cove self werk: die SDK het 'n selftoets in `sdk/tests` van Cove se bronkode. Dit laat loop elke metode wat dit kan in Python, Node en die terminaal, in 'n simulator, en lys die kontroles wat slegs 'n persoon kan maak.
