# Sažmite tekst iz međuspremnika modelom na uređaju

`ai.local.generate` odgovara na upit Appleovim modelom na uređaju. Skripta tako može pročitati kopirani tekst, sažeti ga i staviti sažetak u međuspremnik, sve na uređaju i bez interneta.

## Što ćete izraditi

Kopirajte članak ili dugu poruku i pokrenite skriptu. U dijalogu će se prikazati sažetak u tri rečenice. Dodirnite Kopiraj da biste sažetkom zamijenili sadržaj međuspremnika.

## Što vam treba

- iOS ili iPadOS 26 ili noviji, uređaj koji podržava Apple Intelligence i uključena značajka Apple Intelligence u Postavkama.
- Cove otvoren na zaslonu kako bi skripta mogla čitati međuspremnik i prikazati dijalog.
- Sve radi bez mreže i API ključa. Podaci ostaju na uređaju.

Model je malen i dobro sažima, preoblikuje tekst i izdvaja pojedinosti iz njega. Slabije odgovara na pitanja za koja mora znati činjenice.

## Provjerite je li model dostupan

```python
import cove

print(cove.ai.local.get_status())
```

Vrijednost polja `available` je true kad je model dostupan. U suprotnom `reason` navodi razlog, `os` (verzija sustava starija je od 26) ili `device`. Polje `detail` daje više pojedinosti, primjerice `appleIntelligenceNotEnabled` ili `modelNotReady` (preuzimanje još traje). U polju `message` nalazi se rečenica koju možete prikazati korisniku.

<a id="in-python"></a>

## Skripta za Python

Spremite je kao `Scripts/summarize.py`.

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

- `cove.paste()` i `cove.copy()` skraćeni su nazivi za `cove.data.clipboard.read()` i `cove.data.clipboard.write()`.
- `ui.alert` vraća indeks dodirnute tipke, pa 0 označava Kopiraj. Ako se dijalog zatvori bez odabira, vraća `None`.
- Tekst se skraćuje na 12 000 znakova. Model može obraditi samo ograničenu količinu teksta odjednom. Predugi tekstovi izazivaju pogrešku.

<a id="in-node"></a>

## Skripta za Node

Spremite je kao `Scripts/summarize.mjs`.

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

## Pokrenite skriptu

Kopirajte tekst, prijeđite u Cove i dodirnite Pokreni ili u terminal upišite:

```sh
python3 Scripts/summarize.py
```

Sustav može pitati smije li Cove zalijepiti sadržaj iz druge aplikacije. Dodirnite Dopusti lijepljenje.

## Strukturirani odgovori

`ai.local.generate_object` (u okruženju Node `ai.local.generateObject`) vraća podatke prema shemi JSON Schema, primjerice popis zadataka iz poruke:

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

Odgovor uvijek slijedi oblik sheme. Polje `description` svakog svojstva daje modelu upute.

## Moguće poteškoće

- `capability-unavailable`: model ovdje nije dostupan. Metoda `ai.local.getStatus()` navodi razlog.
- `needs-foreground`: međuspremnik i dijalozi zahtijevaju da Cove bude na zaslonu. Za pokretanje iz widgeta ili prečaca u pozadini proslijedite tekst kao ulaz prečaca i pošaljite sažetak kao obavijest.
- `invalid-input`: upit i odgovor predugi su za model ili je tekst na jeziku koji model ne podržava (`status["languages"]` navodi podržane jezike).

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Što dalje

- Gotovi primjeri u mapi `cove-sdk` među primjerima aplikacije Cove: `web_summary.mjs` (sažima web-stranicu ili objašnjava zašto model nije dostupan) i `clipboard.mjs` (uređuje kopirani tekst).
- Prevedite sažetak bez interneta metodom [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Pročitajte ga naglas pozivom `cove.speak(text=summary)`.
- Za sažimanje web-stranica pogledajte [Spremite web-stranicu kao Markdown](save-web-page.md).
