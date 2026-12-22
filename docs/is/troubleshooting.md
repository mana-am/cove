# Þegar eitthvað fer úrskeiðis

Finndu skilaboðin sem þú sást hér að neðan. Í hverjum hluta er útskýrt á mannamáli hvað þau þýða og hvað þú getur gert.

## Villur í stuttu máli

Þegar kall tekst ekki stöðvast skriftan með villu sem hefur stuttan kóða. Python og Node sýna `CoveError` og útstöðin prentar `cove: <code>: <message>`.

| Kóði | Hvað það þýðir | Hvað skal gera |
| --- | --- | --- |
| `permission-denied` | Þú (eða sá sem notar skriftuna) neitaðir heimild. | Kveiktu á henni í Stillingar › Forrit › Cove. [Meira](#permission-denied) |
| `needs-foreground` | Aðferðin sýnir eitthvað á skjánum en Cove er ekki opið. | Opnaðu Cove og keyrðu hana þar. [Meira](#needs-foreground) |
| `capability-unavailable` | Þetta tæki eða iOS-útgáfa getur ekki gert þetta. | Athugaðu með `cove methods`. [Meira](#capability-unavailable) |
| `timeout` | Þetta tók of langan tíma svo Cove stöðvaði það. | Reyndu aftur eða gefðu því meiri tíma. [Meira](#timeout) |
| `invalid-input` | Gildi sem þú gafst upp vantar, er rangt stafað eða af rangri gerð. | Berðu saman við síðu aðferðarinnar í uppflettiritinu. [Meira](#invalid-input) |
| `busy` | Eitthvað annað er að nota þetta núna. | Bíddu augnablik og reyndu aftur. |
| `cancelled` | Forritið stöðvaði kallið: Ctrl+C, eða því lauk fyrst. | Í Node skaltu nota `await` við hvert kall. |
| `unknown-method` | Þessi útgáfa af Cove er ekki með þessa aðferð. | Athugaðu stafsetninguna eða uppfærðu Cove. |
| `native-error` | iOS tilkynnti um vandamál. | Lestu skilaboðin: þau segja hvað iOS sagði. |
| `needs-app` | Skriftan keyrir utan Cove. | Keyrðu hana í Cove. [Meira](#needs-app) |

Að ýta á Hætta við í glugga eða veljara er ekki villa. Kallið skilar `None` í Python og `null` í Node, svo athugaðu það.

<a id="permission-denied"></a>

## `permission-denied`: þú sagðir nei

iOS spyr einu sinni áður en Cove má nota persónuleg gögn: dagatöl, áminningar, tengiliði, myndir, staðsetningu, myndavél, hljóðnema og svo framvegis. Ef þú ýttir á Ekki leyfa mistekst hvert síðara kall með `permission-denied` og iOS spyr ekki aftur.

Til að laga þetta skaltu opna Stillingar, fara í **Forrit › Cove** og kveikja á heimildinni. Keyrðu svo skriftuna aftur.

> Aðeins er spurt um heimild á meðan Cove er opið á skjánum. Keyrðu nýja skriftu einu sinni í Cove og svaraðu spurningunum áður en þú ræsir hana úr græju eða flýtileið.

<a id="terminal-approval"></a>

## Útstöðin spyr „Leyfa forritum í útstöð að nota …?“

Hvaða Linux-forrit sem er getur keyrt í útstöð Cove, þar á meðal forrit sem þú settir upp. Því spyr Cove þig einu sinni í fyrsta skipti sem forrit í útstöðinni les eina tegund persónulegra gagna með `cove call`, eins og dagatalið þitt. Svarið þitt er vistað fyrir þá tegund gagna.

- Python- og Node-skriftur í Cove (`python3`, `node`, Keyra-hnappurinn) spyrja ekki. Aðeins önnur forrit í útstöðinni gera það.
- Skoðaðu svörin þín: `cove call app.terminalAccess.list`.
- Skiptirðu um skoðun: `cove call app.terminalAccess.reset` gleymir öllum svörum svo þú verður spurð(ur) aftur næst. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` gleymir aðeins einu.

Ef þú sagðir nei mistekst kallið með `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove er ekki á skjánum

Sumar aðferðir sýna eitthvað: viðvaranir, lista, veljara, myndavélina, deilingarblaðið. Aðrar þurfa að Cove sé á skjánum af öðrum ástæðum, eins og fyrir núverandi staðsetningu eða lestur af klippiborði. Þær virka aðeins á meðan Cove er opið.

Skriftur sem ræstar eru frá græjuhnappi, uppfærsluskriftu græju eða aðgerð í Flýtileiðum sem opnar ekki Cove keyra án glugga. Þar mistakast þessar aðferðir með `needs-foreground`.

- Keyrðu skriftuna frekar í Cove, með ▶ eða í útstöðinni.
- Í Flýtileiðum skaltu nota **Run Command in Cove**: hún opnar Cove fyrst.
- Eða athugaðu fyrst og gerðu eitthvað hljóðlátara, eins og tilkynningu. `app.capabilities.get` segir þér hvað virkar núna. Sjá [Forgrunnur og bakgrunnur](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: þetta tæki getur ekki gert þetta

Aðferðin er til, en þetta tæki eða þessi iOS-útgáfa getur ekki framkvæmt hana. Algengar ástæður:

- Tækið skortir vélbúnaðinn: iPad getur ekki lesið NFC-merki eða spilað snertiviðbrögð og hermirinn er ekki með myndavél.
- iOS er of gamalt: gervigreind á tækinu (`ai.local`), þýðingar (`ai.translate`) og vekjarar (`pim.alarm`) þurfa iOS 26 eða nýrra.
- Slökkt er á stillingu: gervigreind á tækinu krefst þess að kveikt sé á Apple Intelligence í Stillingum.
- Ekkert internet er til staðar: veður og kort þurfa nettengingu.

Sláðu inn `cove methods` í útstöðinni til að sjá allar aðferðir og hvort þær virki á þessu tæki núna. Í skriftu gefur `app.capabilities.get` sama lista ásamt ástæðunni. Í [dæmunum](examples.md) er eiginleika sem vantar sleppt með stuttum skilaboðum, svo þú getur afritað hvernig þau gera það.

<a id="timeout"></a>

## `timeout`: þetta tók of langan tíma

Hver aðferð hefur tímamörk svo skrifta bíði aldrei endalaust. Viðvaranir og veljarar bíða í allt að tíu mínútur eftir þér; flest önnur köll í 30 sekúndur. Síða hverrar aðferðar í uppflettiritinu segir til um tímamörk hennar.

- Reyndu aftur: hægt net eða upptekið tæki er oft ástæðan.
- Vefsíður (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` og niðurhal frá iCloud taka við `timeout`-viðfangi: gefðu þeim fleiri sekúndur.

<a id="invalid-input"></a>

## `invalid-input`: gildi er rangt

Viðfang vantar, er rangt stafað eða af rangri gerð (texti þar sem tala á að vera). Athugaðu þetta fyrst:

- Nöfn: Python notar undirstrik (`start_date`), Node notar camelCase í einum hlut (`{ startDate }`) og útstöðin notar sömu nöfn og Node, í JSON.
- Dagsetningar eru texti eins og `2026-12-15` eða `2026-12-15T09:30`.
- Í útstöðinni skaltu setja JSON innan einfaldra gæsalappa: `cove call ui.toast '{"text":"Hi"}'`.

Villuskilaboðin nefna viðfangið. Síða hverrar aðferðar í [uppflettiritinu](reference/index.md) telur upp viðföng hennar.

## Tilkynningar birtast ekki

- Hugsanlega er slökkt á tilkynningum fyrir Cove. Athugaðu Stillingar › Forrit › Cove › Tilkynningar, eða keyrðu `cove call extension.notification.getStatus`.
- Einbeiting, eins og Ónáðið ekki eða Svefn, gæti falið þær.
- Tilkynning með `delay` eða `date` birtist síðar. `extension.notification.getPending` telur upp þær sem enn bíða.
- Að senda aftur með sama `id` kemur í stað fyrri tilkynningar í stað þess að bæta annarri við.

<a id="files"></a>

## Hvar eru skrárnar mínar?

Skrár sem SDK býr til fyrir þig, svo sem myndir sem þú valdir, skannanir, upptökur og skjámyndir af vefsíðum, fara í möppu sem heitir `Cove SDK` í heimamöppu útstöðvarinnar: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` og svo framvegis. Aðferðir skila fullri slóð hverrar skráar og sú slóð virkar í Python, Node og útstöðinni.

Forritið Skrár sýnir ekki þessa möppu. Til að halda skrá skaltu færa hana í möppu Cove eða verkefni, eða leyfa notandanum að vista hana með `data.fileExport.save`. Eyddu skrám sem þú þarft ekki lengur á að halda.

Þegar þú gefur aðferð skráarslóð er öruggast að nota fulla slóð. Afstæðar slóðir eru útskýrðar í [Skrár og slóðir](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, eða „No module named cove“

Einingin `cove` virkar aðeins inni í Cove á iPhone og iPad.

- Á tölvu getur hún ekki virkað: það er ekkert tæki til að tala við. Skrifaðu skriftuna á tölvunni og keyrðu hana svo í Cove.
- Ekki keyra `pip install cove` eða `npm install cove`. Það eru pakkar annarra með sama nafni. Eigin eining Cove er þegar til staðar.
- Í útstöð Cove er Linux-útgáfan `node-linux` ekki með hana (`python3-linux` er með hana). Notaðu `python3` eða `node` frá Cove, eða `cove call` úr hvaða öðru Linux-forriti sem er.

## Enn í vandræðum?

- Keyrðu `cove methods` og `cove call app.capabilities.get` og skoðaðu hvað þau segja um aðferðina.
- Prófaðu samsvarandi [dæmi](examples.md). Ef það virkar skaltu bera það saman við skriftuna þína.
- Spyrðu okkur: [Aðstoð](https://coveide.app/support/).
