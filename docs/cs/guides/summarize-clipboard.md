# Shrňte text ze schránky pomocí modelu v zařízení

Metoda `ai.local.generate` odpovídá na zadání pomocí modelu Apple běžícího přímo v zařízení. Skript tak může přečíst zkopírovaný text, shrnout ho a vrátit shrnutí do schránky. Vše probíhá v zařízení a offline.

## Co vytvoříte

Zkopírujte článek nebo dlouhou zprávu a spusťte skript. V dialogu se zobrazí shrnutí ve třech větách. Klepnutím na Kopírovat jím nahradíte obsah schránky.

## Co potřebujete

- iOS nebo iPadOS 26 či novější, zařízení s podporou Apple Intelligence a zapnutou Apple Intelligence v Nastavení.
- Cove otevřenou na obrazovce, aby bylo možné přečíst schránku a zobrazit dialog.
- Skript funguje bez připojení k síti i bez klíče API. Všechna data zůstávají v zařízení.

Model je malý a dobře zvládá shrnutí, přeformulování textu a vyhledávání podrobností v něm. U otázek, které vyžadují znalosti nad rámec zadaného textu, je méně spolehlivý.

## Ověřte dostupnost modelu

```python
import cove

print(cove.ai.local.get_status())
```

Pokud je model dostupný, má `available` hodnotu true. Jinak důvod najdete v `reason`, například `os` (verze systému je nižší než 26) nebo `device`. Pole `detail` obsahuje upřesnění, například `appleIntelligenceNotEnabled` nebo `modelNotReady` (model se ještě stahuje). V `message` najdete větu, kterou můžete zobrazit uživateli.

<a id="in-python"></a>

## Skript v jazyce Python

Uložte ho jako `Scripts/summarize.py`.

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

- Volání `cove.paste()` a `cove.copy()` jsou zkrácené názvy pro `cove.data.clipboard.read()` a `cove.data.clipboard.write()`.
- Metoda `ui.alert` vrací pořadí tlačítka, na které jste klepli. Hodnota 0 tedy odpovídá tlačítku Kopírovat. Pokud dialog zavřete bez výběru, vrátí `None`.
- Skript zkrátí text na 12 000 znaků. Model dokáže najednou zpracovat omezené množství textu a příliš dlouhé vstupy končí chybou.

<a id="in-node"></a>

## Skript v Node

Uložte ho jako `Scripts/summarize.mjs`.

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

## Spuštění

Zkopírujte text, přepněte do Cove a klepněte na Spustit nebo zadejte v terminálu:

```sh
python3 Scripts/summarize.py
```

Systém se může zeptat, zda smí Cove vložit obsah z jiné aplikace. Klepněte na Povolit vložení.

## Strukturované odpovědi

Metoda `ai.local.generate_object` (v Node `ai.local.generateObject`) vrací strukturovaná data podle JSON Schema. Můžete tak třeba získat seznam úkolů ze zprávy:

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

Odpověď má vždy tuto strukturu. Pole `description` u každé vlastnosti modelu říká, co má do dané vlastnosti vložit.

## Co se může pokazit

- `capability-unavailable` znamená, že model nelze použít. Důvod zjistíte pomocí `ai.local.getStatus()`.
- `needs-foreground` znamená, že schránka a dialogy vyžadují Cove na obrazovce. Při spuštění z tlačítka widgetu nebo ze zkratky na pozadí předejte text jako vstup zkratky a pošlete shrnutí v oznámení.
- `invalid-input` znamená, že zadání a odpověď překračují limit modelu nebo je text v nepodporovaném jazyce. Seznam podporovaných jazyků vrací `status["languages"]`.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Co dál

- Mezi ukázkami Cove ve složce `cove-sdk` najdete `web_summary.mjs` (shrne webovou stránku nebo vysvětlí, proč model není dostupný) a `clipboard.mjs` (upraví zkopírovaný text).
- Přeložte shrnutí offline pomocí [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Přečtěte shrnutí nahlas pomocí `cove.speak(text=summary)`.
- Shrňte obsah webových stránek podle návodu [Uložení webové stránky jako Markdown](save-web-page.md).
