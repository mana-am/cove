# Déan achoimre ar an ngearrthaisce le samhail ar an ngléas

Freagraíonn `ai.local.generate` leid le samhail Apple ar an ngléas. Is féidir le script an téacs a chóipeáil tú a léamh, achoimre a dhéanamh air agus an achoimre a chur ar ais sa ghearrthaisce. Tarlaíonn sé ar fad ar an ngléas agus as líne.

## An rud a chruthóidh tú

Cóipeáil alt nó teachtaireacht fhada agus rith an script. Taispeánfar achoimre trí abairt i bhfoláireamh. Tapáil Cóipeáil chun an achoimre a chur sa ghearrthaisce in áit an bhuntéacs.

## A bhfuil uait

- iOS nó iPadOS 26 nó níos déanaí, gléas a thacaíonn le Apple Intelligence agus Apple Intelligence casta air sna Socruithe.
- Cove ar oscailt ar an scáileán chun an ghearrthaisce a léamh agus foláireamh a thaispeáint.
- Oibríonn sé as líne gan eochair API. Fanann gach rud ar an ngléas.

Is samhail bheag í atá go maith ag déanamh achoimrí, ag athscríobh agus ag baint sonraí as téacs. Is beag leas a bhaintear aisti má tá eolas fíorasach eile ag teastáil.

## Seiceáil an bhfuil an tsamhail ar fáil

```python
import cove

print(cove.ai.local.get_status())
```

Tá `available` fíor más féidir an tsamhail a úsáid. Mura féidir, tugann `reason` an chúis, `os` (tá an córas níos sine ná 26) nó `device`. Tugann `detail` tuilleadh eolais, mar shampla `appleIntelligenceNotEnabled` nó `modelNotReady` (an íoslódáil fós ar siúl). Is abairt í `message` is féidir leat a thaispeáint.

<a id="in-python"></a>

## An script in Python

Sábháil mar `Scripts/summarize.py` é.

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- Is leaganacha gearra de `cove.data.clipboard.read()` agus `cove.data.clipboard.write()` iad `cove.paste()` agus `cove.copy()`, faoi seach.
- Tugann `ui.alert` innéacs an chnaipe a tapáladh ar ais. Seasann 0 do Cóipeáil. Tugann sé `None` ar ais má dhúntar an foláireamh gan rogha a dhéanamh.
- Gearrtar an téacs ag 12,000 carachtar. Ní féidir leis an tsamhail ach méid áirithe a léamh ag an am, mar sin teipfidh ar théacsanna an-fhada.

<a id="in-node"></a>

## An script in Node

Sábháil mar `Scripts/summarize.mjs` é.

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## Rith an script

Cóipeáil téacs, téigh go Cove agus tapáil Rith, nó clóscríobh sa teirminéal:

```sh
python3 Scripts/summarize.py
```

D’fhéadfadh an córas a fhiafraí an bhfuil cead ag Cove greamú ó aip eile. Tapáil Ceadaigh Greamú.

## Freagraí struchtúrtha

Tugann `ai.local.generate_object` (`ai.local.generateObject` in Node) sonraí ar ais de réir JSON Schema. D’fhéadfá é a úsáid, mar shampla, chun na tascanna i dteachtaireacht a bhaint amach:

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

Cloíonn an freagra leis an struchtúr sin i gcónaí. Treoraíonn `description` gach airí an tsamhail.

## Fadhbanna a d’fhéadfadh teacht chun cinn

- `capability-unavailable` — níl an tsamhail ar fáil anseo. Tugann `ai.local.getStatus()` an chúis.
- `needs-foreground` — caithfidh Cove a bheith ar an scáileán don ghearrthaisce agus do na foláirimh. Dá bhrí sin, teipfidh ar an script seo ó chnaipe giuirléide nó ó aicearra sa chúlra. Tabhair an téacs mar ionchur don aicearra agus seol an achoimre mar fhógra.
- `invalid-input` — tá an leid agus an freagra rófhada don tsamhail, nó tá an téacs i dteanga nach dtacaíonn sí léi. Liostaíonn `status["languages"]` na teangacha a dtacaíonn sí leo.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Na chéad chéimeanna eile

- Samplaí atá réidh le rith san fhillteán `cove-sdk` i samplaí Cove. Déanann `web_summary.mjs` achoimre ar leathanach gréasáin nó míníonn sé cén fáth nach bhfuil an tsamhail ar fáil. Cuireann `clipboard.mjs` slacht ar an téacs cóipeáilte.
- Aistrigh an achoimre as líne le [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Léigh os ard í le `cove.speak(text=summary)`.
- Déan achoimre ar leathanaigh ghréasáin. [Sábháil leathanach gréasáin mar Markdown](save-web-page.md).
