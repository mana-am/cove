# Fingqa umbhalo osebhodini lokunamathisela ngemodeli ekudivayisi

I-`ai.local.generate` iphendula umyalelo ngemodeli ye-Apple ekudivayisi. Iskripthi singafunda umbhalo owukopishile, siwufingqe bese sibuyisela isifinyezo ebhodini lokunamathisela, konke kudivayisi ngaphandle kwe-inthanethi.

## Ozokwakha

Kopisha i-athikili noma umlayezo omude bese uqalisa iskripthi. Ibhokisi lesaziso libonisa isifinyezo esinemisho emithathu. Thepha u-Copy ukuze isifinyezo sithathe indawo yombhalo osebhodini lokunamathisela.

## Okudingayo

- I-iOS noma i-iPadOS 26 noma eyakamuva, nedivayisi esekela i-Apple Intelligence. Vula i-Apple Intelligence ku-Settings.
- I-Cove evuliwe esikrinini ukuze kufundwe ibhodi lokunamathisela futhi kuboniswe ibhokisi lesaziso.
- Konke kuhlala kudivayisi. Uxhumano lwe-inthanethi nokhiye we-API akudingeki.

Imodeli incane. Isebenza kahle ekufingqeni, ekubhaleni kabusha nasekukhipheni imininingwane embhalweni. Kunzima kuyo ukuphendula ngemibuzo edinga ulwazi olungaphandle kombhalo.

## Hlola ukuthi imodeli ikhona yini

```python
import cove

print(cove.ai.local.get_status())
```

I-`available` iba ngu-true uma imodeli ingasetshenziswa. Uma ingatholakali, i-`reason` iveza isizathu, kungaba i-`os` (isistimu indala kunenguqulo 26) noma i-`device`. I-`detail` inikeza imininingwane eyengeziwe, njenge-`appleIntelligenceNotEnabled` noma i-`modelNotReady` (isalandwa). I-`message` ingumusho ongawubonisa.

<a id="in-python"></a>

## Iskripthi se-Python

Sigcine njenge-`Scripts/summarize.py`.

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

- I-`cove.paste()` ne-`cove.copy()` amagama amafushane e-`cove.data.clipboard.read()` ne-`cove.data.clipboard.write()`.
- I-`ui.alert` ibuyisa inombolo ekhomba inkinobho ethenjiwe, ngakho u-0 usho u-Copy. Ibuyisa i-`None` uma ibhokisi lesaziso livalwa kungakhethwanga lutho.
- Umbhalo usikwa ezinhlamvini ezingu-12 000. Imodeli ingafunda inani elilinganiselwe ngesikhathi esisodwa, ngakho umbhalo omude kakhulu udala iphutha.

<a id="in-node"></a>

## Iskripthi se-Node

Sigcine njenge-`Scripts/summarize.mjs`.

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

## Qalisa iskripthi

Kopisha umbhalo, uye ku-Cove bese uthepha u-Run noma ufake lo myalo kutheminali.

```sh
python3 Scripts/summarize.py
```

Isistimu ingabuza ukuthi i-Cove inganamathisela yini umbhalo ovela kwenye i-app. Thepha u-Allow Paste.

## Izimpendulo ezinesakhiwo

I-`ai.local.generate_object` (ku-Node, `ai.local.generateObject`) ibuyisa idatha elandela i-JSON Schema esikhundleni sombhalo ovamile. Ngokwesibonelo, ingakhipha uhlu lwemisebenzi eshiwo emlayezweni.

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

Impendulo ihlale ilandela leso sakhiwo. I-`description` yenkambu ngayinye iqondisa imodeli.

## Okungase kungahambi kahle

- `capability-unavailable` isho ukuthi imodeli ayikwazi ukusebenza lapha. I-`ai.local.getStatus()` ichaza isizathu.
- `needs-foreground` isho ukuthi ukufunda ibhodi lokunamathisela nokubonisa ibhokisi lesaziso kudinga i-Cove esikrinini. Ukuze isebenze ngenkinobho yewijethi noma ngesinqamuleli esisebenza ngemuva, dlulisa umbhalo njengokufakwayo kwesinqamuleli bese uthumela isifinyezo njengesaziso.
- `invalid-input` isho ukuthi umyalelo nempendulo kude kakhulu kumodeli noma umbhalo ungolimi engalusekeli (`status["languages"]` ibala izilimi ezisekelwayo).

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Ongakwenza ngokulandelayo

- Zama izibonelo kufolda ethi `cove-sdk` ku-Examples ye-Cove. I-`web_summary.mjs` ifingqa ikhasi lewebhu noma ichaze ukuthi kungani imodeli ingatholakali. I-`clipboard.mjs` ilungisa umbhalo owukopishile.
- Humusha isifinyezo ngaphandle kwe-inthanethi nge-[ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Yenza isifinyezo sifundwe ngokuzwakalayo nge-`cove.speak(text=summary)`.
- Fingqa amakhasi ewebhu. Bheka [Gcina ikhasi lewebhu njenge-Markdown](save-web-page.md).
