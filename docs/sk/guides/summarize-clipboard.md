# Zhrňte text zo schránky pomocou modelu v zariadení

Metóda `ai.local.generate` odpovie na zadanie pomocou modelu Apple priamo v zariadení. Skript tak môže načítať skopírovaný text, zhrnúť ho a vložiť zhrnutie späť do schránky. Všetko prebehne offline priamo v zariadení.

## Čo vytvoríte

Skopírujte článok alebo dlhú správu a spustite skript. V okne sa zobrazí zhrnutie v troch vetách. Keď klepnete na Kopírovať, zhrnutie nahradí pôvodný obsah schránky.

## Čo potrebujete

- iOS alebo iPadOS 26 či novší a zariadenie, ktoré podporuje Apple Intelligence. Apple Intelligence musí byť zapnutá v Nastaveniach.
- Cove otvorené na obrazovke, aby skript mohol čítať schránku a zobraziť okno.
- Skript funguje bez internetu aj bez kľúča API. Všetky údaje zostanú v zariadení.

Model je malý. Dobre zvláda zhrnutia, preformulovanie textu a vyhľadávanie podrobností v ňom. Pri otázkach, ktoré vyžadujú znalosti mimo zadaného textu, má obmedzené možnosti.

## Overte dostupnosť modelu

```python
import cove

print(cove.ai.local.get_status())
```

Ak sa model dá použiť, `available` má hodnotu true. V opačnom prípade príčinu uvádza `reason`: `os` označuje systém starší než verzia 26 a `device` označuje zariadenie. Pole `detail` obsahuje podrobnosti, napríklad `appleIntelligenceNotEnabled` alebo `modelNotReady` (model sa ešte sťahuje). Pole `message` obsahuje vetu, ktorú môžete zobraziť používateľovi.

<a id="in-python"></a>

## Skript v jazyku Python

Uložte ho ako `Scripts/summarize.py`.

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

- `cove.paste()` a `cove.copy()` sú skrátené názvy pre `cove.data.clipboard.read()` a `cove.data.clipboard.write()`.
- Metóda `ui.alert` vráti index tlačidla, na ktoré klepnete. Tlačidlo Kopírovať má index 0. Ak okno zavriete bez výberu, vráti `None`.
- Skript skráti text na 12 000 znakov. Model dokáže naraz spracovať len obmedzené množstvo textu a pri príliš dlhom vstupe volanie zlyhá.

<a id="in-node"></a>

## Skript v prostredí Node

Uložte ho ako `Scripts/summarize.mjs`.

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

## Spustenie skriptu

Skopírujte text, prepnite do Cove a klepnite na Spustiť alebo zadajte príkaz v termináli.

```sh
python3 Scripts/summarize.py
```

Systém sa môže opýtať, či Cove smie vložiť obsah z inej apky. Klepnite na Povoliť vloženie.

## Štruktúrované odpovede

Metóda `ai.local.generate_object` (v prostredí Node `ai.local.generateObject`) vráti štruktúrované údaje podľa schémy JSON Schema. Môže napríklad vybrať úlohy uvedené v správe.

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

Odpoveď má vždy štruktúru podľa schémy. Položka `description` pri každej vlastnosti usmerňuje model.

## Čo sa môže pokaziť

- `capability-unavailable` znamená, že model tu nie je dostupný. Príčinu zistíte pomocou `ai.local.getStatus()`.
- `needs-foreground` znamená, že schránka aj dialógové okno potrebujú Cove na obrazovke. Preto tento skript nefunguje z tlačidla widgetu ani zo skratky na pozadí. Text môžete odovzdať ako vstup skratky a zhrnutie poslať ako hlásenie.
- `invalid-input` znamená, že zadanie spolu s odpoveďou prekračujú limit modelu alebo je text v nepodporovanom jazyku. Podporované jazyky uvádza `status["languages"]`.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Ďalšie kroky

- V príkladoch Cove v priečinku `cove-sdk` nájdete `web_summary.mjs` (zhrnie webovú stránku alebo vysvetlí, prečo model nie je dostupný) a `clipboard.mjs` (upraví skopírovaný text).
- Preložte zhrnutie offline pomocou [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Prečítajte zhrnutie nahlas pomocou `cove.speak(text=summary)`.
- Zhrňte webovú stránku podľa návodu [Uložte webovú stránku ako Markdown](save-web-page.md).
