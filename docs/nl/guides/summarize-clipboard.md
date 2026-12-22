# Vat je klembord samen met het lokale model

`ai.local.generate` beantwoordt een prompt met het AI-model van Apple op je apparaat. Zo kan een script gekopieerde tekst lezen, samenvatten en de samenvatting op het klembord zetten, volledig offline op je apparaat.

## Wat je maakt

Kopieer een artikel of lang bericht en voer het script uit. Je ziet een melding met een samenvatting van drie zinnen. Tik op 'Copy' om de inhoud van het klembord te vervangen door de samenvatting.

## Wat je nodig hebt

- iOS of iPadOS 26 of nieuwer, een apparaat dat Apple Intelligence ondersteunt en Apple Intelligence ingeschakeld in Instellingen.
- Cove moet zichtbaar zijn op het scherm om het klembord te lezen en een melding te tonen.
- Je hebt geen internetverbinding of API-sleutel nodig. Alles blijft op je apparaat.

Het kleine model is vooral geschikt om samen te vatten, tekst te herschrijven en details uit tekst te halen. Voor vragen die feitenkennis vereisen, is het minder geschikt.

## Controleer of het model beschikbaar is

```python
import cove

print(cove.ai.local.get_status())
```

`available` is waar als je het model kunt gebruiken. Anders geeft `reason` de reden: `os` (het systeem is ouder dan versie 26) of `device`. `detail` geeft meer informatie, zoals `appleIntelligenceNotEnabled` of `modelNotReady` (de download loopt nog). `message` bevat een zin die je kunt tonen.

<a id="in-python"></a>

## Het script in Python

Sla het op als `Scripts/summarize.py`.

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

- `cove.paste()` en `cove.copy()` zijn korte namen voor `cove.data.clipboard.read()` en `cove.data.clipboard.write()`.
- `ui.alert` geeft de index van de gekozen knop terug. Bij 'Copy' is dat 0. Als je de melding sluit zonder een keuze te maken, krijg je `None` terug.
- Het script kapt de tekst af op 12.000 tekens. Het model kan maar een beperkte hoeveelheid tekst tegelijk verwerken. Bij zeer lange teksten mislukt de aanroep.

<a id="in-node"></a>

## Het script in Node

Sla het op als `Scripts/summarize.mjs`.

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

## Voer het script uit

Kopieer tekst en ga naar Cove. Tik op 'Uitvoeren' of voer deze opdracht in de terminal uit:

```sh
python3 Scripts/summarize.py
```

Het systeem kan vragen of Cove tekst uit een andere app mag plakken. Tik op 'Sta plakken toe'.

## Gestructureerde antwoorden

`ai.local.generate_object` (in Node: `ai.local.generateObject`) geeft gestructureerde gegevens terug volgens een JSON Schema. Zo kun je bijvoorbeeld de actiepunten uit een bericht halen:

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

Het antwoord volgt altijd die structuur. De `description` van elke eigenschap geeft het model aanwijzingen.

## Wat er mis kan gaan

- `capability-unavailable`: het model is hier niet beschikbaar. Met `ai.local.getStatus()` zie je waarom.
- `needs-foreground`: Cove moet op het scherm staan om het klembord te lezen en meldingen te tonen. Dit script werkt daardoor niet via een widgetknop of een opdracht op de achtergrond. Geef de tekst mee als invoer voor de opdracht en verstuur de samenvatting als melding.
- `invalid-input`: de prompt en het antwoord zijn samen te lang voor het model, of het model ondersteunt de taal van de tekst niet. In `status["languages"]` staan de ondersteunde talen.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Volgende stappen

- Direct uitvoerbare voorbeelden in de map `cove-sdk` bij de voorbeelden van Cove: `web_summary.mjs` (vat een webpagina samen of legt uit waarom het model niet beschikbaar is) en `clipboard.mjs` (schoont gekopieerde tekst op).
- Vertaal de samenvatting offline met [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Laat de samenvatting voorlezen met `cove.speak(text=summary)`.
- Vat webpagina’s samen. Zie [Een webpagina opslaan als Markdown](save-web-page.md).
