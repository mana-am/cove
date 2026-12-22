# Apkopo starpliktuves tekstu ar ierīcē iebūvēto modeli

`ai.local.generate` atbild uz uzvedni ar Apple ierīcē iebūvēto modeli. Skripts var nolasīt nokopēto tekstu, to apkopot un ievietot kopsavilkumu starpliktuvē. Tas viss notiek ierīcē un bezsaistē.

## Ko izveidosi

Nokopē rakstu vai garu ziņu un palaid skriptu. Dialogā parādīsies kopsavilkums trīs teikumos. Pieskaries Kopēt, lai aizstātu starpliktuves saturu ar kopsavilkumu.

## Kas vajadzīgs

- iOS vai iPadOS 26 vai jaunāka versija, ierīce, kas atbalsta Apple Intelligence, un iestatījumos ieslēgts Apple Intelligence.
- Ekrānā atvērta lietotne Cove, lai varētu lasīt starpliktuvi un rādīt dialogu.
- Viss paliek ierīcē. Interneta savienojums un API atslēga nav vajadzīgi.

Modelis ir neliels. Tas labi apkopo un pārfrāzē tekstu un izceļ detaļas. Faktu jautājumiem, kuros atbilde jāzina pašam modelim, tas ir mazāk piemērots.

## Pārbaudi modeļa pieejamību

```python
import cove

print(cove.ai.local.get_status())
```

Ja modeli var izmantot, `available` vērtība ir true. Citādi iemeslu norāda `reason`, piemēram, `os` (sistēmas versija ir vecāka par 26) vai `device`. Papildu informācija ir laukā `detail`, piemēram, `appleIntelligenceNotEnabled` vai `modelNotReady` (modelis vēl tiek lejupielādēts). Laukā `message` ir teikums, ko vari parādīt lietotājam.

<a id="in-python"></a>

## Python skripts

Saglabā to kā `Scripts/summarize.py`.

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

- `cove.paste()` un `cove.copy()` ir saīsinājumi metodēm `cove.data.clipboard.read()` un `cove.data.clipboard.write()`.
- `ui.alert` atgriež nospiestās pogas indeksu. Pogai Kopēt tas ir 0. Ja dialogu aizver, neko neizvēloties, metode atgriež `None`.
- Skripts izmanto pirmās 12 000 rakstzīmes. Modelis vienā reizē spēj apstrādāt ierobežotu teksta apjomu, tāpēc ar ļoti gariem tekstiem izsaukums neizdodas.

<a id="in-node"></a>

## Node skripts

Saglabā to kā `Scripts/summarize.mjs`.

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

## Palaid skriptu

Nokopē tekstu un atver Cove. Pieskaries Palaist vai terminālī ievadi šo komandu.

```sh
python3 Scripts/summarize.py
```

Sistēma var jautāt, vai Cove drīkst ielīmēt saturu no citas lietotnes. Pieskaries Atļaut ielīmēšanu.

## Strukturētas atbildes

`ai.local.generate_object` (Node vidē `ai.local.generateObject`) atgriež strukturētus datus atbilstoši JSON shēmai. Piemēram, no ziņas var izgūt veicamos uzdevumus.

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

Atbilde vienmēr atbilst shēmai. Katra rekvizīta lauks `description` norāda modelim, kas tajā jāiekļauj.

## Iespējamās problēmas

- `capability-unavailable` nozīmē, ka modeli šeit nevar izmantot. Iemeslu norāda `ai.local.getStatus()`.
- `needs-foreground` nozīmē, ka starpliktuvei un dialogiem Cove jābūt atvērtai ekrānā. Tāpēc šo skriptu nevar palaist ar logrīka pogu vai fonā izpildītu saīsni. Vari padot tekstu kā saīsnes ievadi un nosūtīt kopsavilkumu paziņojumā.
- `invalid-input` nozīmē, ka uzvedne un atbilde pārsniedz modeļa apjoma ierobežojumu vai teksta valoda netiek atbalstīta. Atbalstītās valodas ir uzskaitītas laukā `status["languages"]`.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Nākamie soļi

- Cove piemēru mapē `cove-sdk` ir palaišanai gatavi skripti. `web_summary.mjs` apkopo tīmekļa lapu vai paskaidro, kāpēc modelis nav pieejams, un `clipboard.mjs` sakārto nokopēto tekstu.
- Tulko kopsavilkumu bezsaistē ar [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Nolasi kopsavilkumu balsī ar `cove.speak(text=summary)`.
- Apkopo tīmekļa lapas. [Saglabā tīmekļa lapu Markdown formātā](save-web-page.md).
