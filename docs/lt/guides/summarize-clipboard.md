# Apibendrinkite iškarpinės tekstą įrenginyje veikiančiu modeliu

`ai.local.generate` atsako į užklausą naudodamas įrenginyje veikiantį Apple modelį. Scenarijus gali perskaityti nukopijuotą tekstą, jį apibendrinti ir įrašyti santrauką į iškarpinę. Viskas vyksta įrenginyje, be interneto.

## Ką sukursite

Nukopijuokite straipsnį ar ilgą žinutę ir paleiskite scenarijų. Dialogo lange pamatysite trijų sakinių santrauką. Bakstelėjus „Copy“, santrauka pakeis iškarpinės turinį.

## Ko reikės

- iOS arba iPadOS 26 ar naujesnės versijos ir įrenginio, palaikančio Apple Intelligence. Nustatymuose įjunkite Apple Intelligence.
- Atidarytos Cove programos. Ji turi būti ekrane, kad scenarijus galėtų perskaityti iškarpinę ir parodyti dialogo langą.
- Interneto ir API rakto nereikia. Jokie duomenys neperduodami už įrenginio ribų.

Modelis nedidelis. Jam gerai sekasi apibendrinti, perrašyti tekstą ir išrinkti detales. Klausimams, kuriems reikia faktinių žinių, jis tinka prasčiau.

## Patikrinkite, ar modelis pasiekiamas

```python
import cove

print(cove.ai.local.get_status())
```

Kai modeliu galima naudotis, `available` yra true. Kitu atveju `reason` nurodo priežastį – `os` (sistemos versija senesnė nei 26) arba `device`. Laukas `detail` pateikia daugiau informacijos, pavyzdžiui, `appleIntelligenceNotEnabled` arba `modelNotReady` (modelis dar siunčiamas). Lauke `message` pateikiamas sakinys, kurį galite parodyti naudotojui.

<a id="in-python"></a>

## Python scenarijus

Išsaugokite kaip `Scripts/summarize.py`.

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

- `cove.paste()` ir `cove.copy()` yra trumpieji `cove.data.clipboard.read()` ir `cove.data.clipboard.write()` pavadinimai.
- `ui.alert` grąžina bakstelėto mygtuko indeksą. „Copy“ indeksas yra 0. Uždarius dialogo langą nieko nepasirinkus, grąžinama `None`.
- Paliekama iki 12 000 teksto simbolių. Modelis vienu metu gali apdoroti ribotą teksto kiekį, todėl pernelyg ilgas tekstas sukels klaidą.

<a id="in-node"></a>

## Node scenarijus

Išsaugokite kaip `Scripts/summarize.mjs`.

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

## Paleiskite scenarijų

Nukopijuokite teksto, atidarykite Cove ir bakstelėkite „Vykdyti“ arba įveskite šią komandą terminale:

```sh
python3 Scripts/summarize.py
```

Sistema gali paklausti, ar leisti Cove įklijuoti turinį iš kitos programos. Bakstelėkite „Leisti įklijuoti“.

## Struktūriniai atsakymai

`ai.local.generate_object` (Node versijoje – `ai.local.generateObject`) vietoj teksto grąžina JSON Schema apibrėžtos struktūros duomenis, pavyzdžiui, žinutėje nurodytus darbus:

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

Atsakymas visada atitinka šią struktūrą. Kiekvienos savybės `description` nurodo modeliui, ką pateikti.

## Galimos problemos

- `capability-unavailable` – modelio čia naudoti negalima. Priežastį nurodo `ai.local.getStatus()`.
- `needs-foreground` – iškarpinei ir dialogo langams reikia, kad Cove būtų ekrane, tad šio scenarijaus nepaleisite valdiklio mygtuku ar fone veikiančiu sparčiuoju klavišu. Perduokite tekstą kaip sparčiojo klavišo įvestį, o santrauką išsiųskite kaip pranešimą.
- `invalid-input` – užklausa ir atsakymas modeliui per ilgi arba teksto kalba nepalaikoma (palaikomos kalbos išvardytos `status["languages"]`).

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Ką išbandyti toliau

- Paleisti paruoštus pavyzdžius rasite Cove pavyzdžių aplanke `cove-sdk`. `web_summary.mjs` apibendrina tinklalapį arba paaiškina, kodėl modelis nepasiekiamas, o `clipboard.mjs` sutvarko nukopijuotą tekstą.
- Išverskite santrauką be interneto naudodami [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Perskaitykite ją garsiai naudodami `cove.speak(text=summary)`.
- Apibendrinkite tinklalapius. Žr. [Tinklalapio išsaugojimas Markdown formatu](save-web-page.md).
