# Povzemite vsebino odložišča z modelom v napravi

`ai.local.generate` z Applovim modelom v napravi odgovori na poziv. Skript lahko prebere kopirano besedilo, ga povzame in povzetek vrne v odložišče. Vse poteka v napravi in brez povezave.

## Kaj boste izdelali

Kopirajte članek ali daljše sporočilo in zaženite skript. V pogovornem oknu se prikaže povzetek v treh povedih. Tapnite Kopiraj in povzetek nadomesti vsebino odložišča.

## Kaj potrebujete

- iOS ali iPadOS 26 ali novejši in napravo, ki podpira Apple Intelligence. Apple Intelligence mora biti vklopljen v Nastavitvah.
- Cove mora biti odprt na zaslonu, da lahko skript prebere odložišče in prikaže pogovorno okno.
- Omrežja in ključa API ne potrebujete. Vsi podatki ostanejo v napravi.

Model je majhen. Dobro povzema, preoblikuje besedilo in iz njega izlušči podrobnosti. Manj primeren je za vprašanja, pri katerih bi moral poznati dejstva iz drugih virov.

## Preverite, ali je model na voljo

```python
import cove

print(cove.ai.local.get_status())
```

Če je model na voljo, je `available` nastavljen na true. Sicer `reason` navede razlog, na primer `os` (sistem je starejši od različice 26) ali `device`. Več podrobnosti poda `detail`, na primer `appleIntelligenceNotEnabled` ali `modelNotReady` (prenos še poteka). V `message` je poved, ki jo lahko prikažete.

<a id="in-python"></a>

## Skript v jeziku Python

Shranite ga kot `Scripts/summarize.py`.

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

- `cove.paste()` in `cove.copy()` sta krajši imeni za `cove.data.clipboard.read()` in `cove.data.clipboard.write()`.
- `ui.alert` vrne indeks gumba, ki ste ga tapnili. Gumb Kopiraj ima indeks 0. Če zaprete okno brez izbire, vrne `None`.
- Skript skrajša besedilo na 12.000 znakov. Model lahko naenkrat prebere omejeno količino besedila, zato pri zelo dolgih besedilih obdelava spodleti.

<a id="in-node"></a>

## Skript v okolju Node

Shranite ga kot `Scripts/summarize.mjs`.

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

## Zagon

Kopirajte besedilo, preklopite v Cove in tapnite Zaženi ali v terminal vnesite ta ukaz.

```sh
python3 Scripts/summarize.py
```

Sistem vas bo morda vprašal, ali sme Cove prilepiti vsebino iz druge aplikacije. Tapnite Dovoli lepljenje.

## Strukturirani odgovori

`ai.local.generate_object` (v okolju Node `ai.local.generateObject`) vrne podatke v obliki, ki jo določa shema JSON. Tako lahko iz sporočila na primer izluščite opravila.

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

Odgovor ima vedno predpisano obliko. Model se ravna po opisu `description` vsake lastnosti.

## Možne težave

- `capability-unavailable` pomeni, da model ni na voljo. Razlog izveste z `ai.local.getStatus()`.
- `needs-foreground` pomeni, da mora biti Cove na zaslonu za dostop do odložišča in prikaz pogovornega okna. Zato tega skripta ne morete zagnati z gumbom pripomočka ali bližnjico v ozadju. Besedilo lahko podate kot vhod bližnjice in povzetek pošljete kot obvestilo.
- `invalid-input` pomeni, da sta poziv in odgovor za model predolga ali da besedilo ni v podprtem jeziku. Podprti jeziki so navedeni v `status["languages"]`.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Naslednji koraki

- V mapi `cove-sdk` med primeri v Cove sta pripravljena skripta `web_summary.mjs`, ki povzame spletno stran ali pojasni, zakaj model ni na voljo, in `clipboard.mjs`, ki uredi kopirano besedilo.
- Prevedite povzetek brez povezave z metodo [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Preberite povzetek na glas z `cove.speak(text=summary)`.
- Povzemite spletne strani po navodilih v vodniku [Shranite spletno stran kot Markdown](save-web-page.md).
