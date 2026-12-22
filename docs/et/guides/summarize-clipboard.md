# Lõikelaua teksti kokkuvõte seadmes töötava mudeliga

`ai.local.generate` vastab viibale Apple’i seadmes töötava mudeliga. Skript saab lugeda kopeeritud teksti, teha sellest kokkuvõtte ja panna tulemuse lõikelauale. Kõik toimub seadmes ja võrguühenduseta.

## Mida lood

Kopeeri artikkel või pikk sõnum ja käivita skript. Dialoogis kuvatakse kolmest lausest koosnev kokkuvõte. Kui puudutad nuppu Kopeeri, asendab kokkuvõte lõikelaua senise sisu.

## Mida vajad

- iOS-i või iPadOS-i versioon 26 või uuem ning Apple Intelligence’it toetav seade, mille seadetes on Apple Intelligence sisse lülitatud.
- Cove peab olema ekraanil avatud nii lõikelaua lugemiseks kui ka dialoogi kuvamiseks.
- Võrguühendust ega API-võtit pole vaja. Andmed jäävad seadmesse.

Mudel on väike. See sobib hästi kokkuvõtete tegemiseks, teksti ümberkirjutamiseks ja üksikasjade leidmiseks. Väliseid faktiteadmisi nõudvates ülesannetes on selle võimekus piiratud.

## Kontrolli, kas mudel on saadaval

```python
import cove

print(cove.ai.local.get_status())
```

Kui mudelit saab kasutada, on `available` tõene. Muul juhul näitab `reason` põhjust: `os` (süsteemiversioon on alla 26) või `device` (seade). `detail` täpsustab põhjust, näiteks `appleIntelligenceNotEnabled` (funktsioon on välja lülitatud) või `modelNotReady` (mudelit alles laaditakse alla). `message` sisaldab lauset, mida saad kuvada.

<a id="in-python"></a>

## Skript Pythonis

Salvesta see failina `Scripts/summarize.py`.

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

- `cove.paste()` ja `cove.copy()` on meetodite `cove.data.clipboard.read()` ja `cove.data.clipboard.write()` lühinimed.
- `ui.alert` tagastab puudutatud nupu indeksi, seega 0 vastab nupule Kopeeri. Kui dialoog suletakse valikut tegemata, tagastab see `None`.
- Tekst kärbitakse 12 000 tähemärgini. Mudel suudab korraga töödelda piiratud koguse teksti ja väga pikk tekst põhjustab vea.

<a id="in-node"></a>

## Skript Node’is

Salvesta see failina `Scripts/summarize.mjs`.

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

## Käivitamine

Kopeeri tekst, ava Cove ja puuduta nuppu Käivita või sisesta terminalis järgmine käsk:

```sh
python3 Scripts/summarize.py
```

Süsteem võib küsida, kas Cove tohib teisest rakendusest kopeeritud sisu kleepida. Puuduta nuppu Luba kleepimine.

## Struktureeritud vastused

`ai.local.generate_object` (Node’is `ai.local.generateObject`) tagastab JSON Schema järgi struktureeritud andmed. Nii saad näiteks sõnumist välja võtta tegevused, mis vajavad tegemist:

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

Vastus järgib alati seda struktuuri. Iga omaduse väli `description` annab mudelile juhise.

## Kui midagi läheb valesti

- `capability-unavailable` tähendab, et mudelit ei saa siin kasutada. Põhjuse saad teada meetodiga `ai.local.getStatus()`.
- `needs-foreground` tähendab, et lõikelaua lugemine ja dialoogi kuvamine vajavad ekraanil avatud Covet. Seepärast ei tööta see skript vidinanupust ega taustal töötavast otseteest. Anna tekst otsetee sisendina ja saada kokkuvõte teavitusena.
- `invalid-input` tähendab, et viip ja vastus on mudeli jaoks liiga pikad või tekst on keeles, mida mudel ei toeta. Toetatud keelte loendi annab `status["languages"]`.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Järgmised sammud

- Cove näidete kaustas `cove-sdk` leiad käivitusvalmis failid `web_summary.mjs` (teeb veebilehest kokkuvõtte või selgitab, miks mudel pole saadaval) ja `clipboard.mjs` (korrastab kopeeritud teksti).
- Tõlgi kokkuvõte võrguühenduseta meetodiga [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Loe kokkuvõte valjusti ette meetodiga `cove.speak(text=summary)`.
- Veebilehtedest kokkuvõtete tegemiseks vaata juhendit [Veebilehe salvestamine Markdownina](save-web-page.md).
