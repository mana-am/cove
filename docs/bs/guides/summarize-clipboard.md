# Sažmite tekst iz međuspremnika pomoću modela na uređaju

`ai.local.generate` odgovara na upit pomoću Appleovog modela na uređaju. Skripta tako može pročitati kopirani tekst, sažeti ga i spremiti sažetak u međuspremnik. Sve se odvija na uređaju i bez interneta.

## Šta ćete napraviti

Kopirajte članak ili dužu poruku pa pokrenite skriptu. Dijalog prikazuje sažetak u tri rečenice. Dodirnite Kopiraj da sažetak zamijeni prethodni sadržaj međuspremnika.

## Šta vam treba

- iOS ili iPadOS 26 ili noviji te uređaj na kojem je Apple Intelligence podržan i uključen u Postavkama.
- Cove otvoren na ekranu radi čitanja međuspremnika i prikaza dijaloga.
- Sve radi bez mreže i API ključa. Podaci ostaju na uređaju.

Model je mali. Dobro sažima, preoblikuje i izdvaja pojedinosti iz teksta, a slabije odgovara na pitanja koja traže poznavanje činjenica.

## Provjerite je li model dostupan

```python
import cove

print(cove.ai.local.get_status())
```

Polje `available` ima vrijednost true ako možete koristiti model. U suprotnom `reason` navodi razlog, `os` (sistem je stariji od verzije 26) ili `device`. Polje `detail` daje više informacija, npr. `appleIntelligenceNotEnabled` ili `modelNotReady` (model se još preuzima). Polje `message` sadrži poruku koju možete prikazati.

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

- `cove.paste()` i `cove.copy()` kratki su nazivi za `cove.data.clipboard.read()` i `cove.data.clipboard.write()`.
- `ui.alert` vraća indeks dodirnutog dugmeta, pa 0 označava Kopiraj. Ako se dijalog zatvori bez odabira, vraća `None`.
- Skripta skraćuje tekst na 12.000 znakova. Model može odjednom pročitati ograničenu količinu teksta, pa poziv s predugim tekstom ne uspijeva.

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

Kopirajte tekst, pređite u Cove i dodirnite Pokreni ili u terminal unesite sljedeću naredbu.

```sh
python3 Scripts/summarize.py
```

Sistem može pitati smije li Cove zalijepiti sadržaj iz druge aplikacije. Dodirnite Dozvoli lijepljenje.

## Strukturirani odgovori

`ai.local.generate_object` (u okruženju Node `ai.local.generateObject`) vraća podatke u formatu koji određuje JSON Schema. Tako iz poruke možete izdvojiti, recimo, zadatke koje treba obaviti.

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

Odgovor uvijek prati format sheme. Polje `description` svakog svojstva služi kao uputa modelu.

## Šta može poći po zlu

- `capability-unavailable` znači da model ovdje nije dostupan. Razlog možete provjeriti pomoću `ai.local.getStatus()`.
- `needs-foreground` znači da međuspremnik i dijalozi zahtijevaju da Cove bude na ekranu. Za pokretanje iz dugmeta widgeta ili prečice u pozadini, proslijedite tekst kao ulaz prečice i pošaljite sažetak kao obavijest.
- `invalid-input` znači da su upit i odgovor predugi za model ili je tekst na nepodržanom jeziku. U `status["languages"]` navedeni su podržani jezici.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Sljedeći koraci

- U mapi `cove-sdk` u primjerima aplikacije Cove možete odmah pokrenuti `web_summary.mjs`, koji sažima web-stranicu ili objašnjava zašto model nije dostupan, i `clipboard.mjs`, koji sređuje kopirani tekst.
- Prevedite sažetak bez interneta pomoću [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Pročitajte ga naglas pomoću `cove.speak(text=summary)`.
- Sažmite web-stranice uz vodič [Spremite web-stranicu kao Markdown](save-web-page.md).
