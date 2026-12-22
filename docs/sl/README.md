# Cove SDK

Naj vaš iPhone ali iPad opravi stvari z nekaj vrsticami kode: jutranji opomnik, gradnik z gumbom, besedilo na fotografiji. Cove SDK je vgrajen v Cove. Ničesar ni treba nameščati, deluje brez povezave in je enak v Pythonu, Node in terminalu.

## Kaj lahko naredite

Vsak od teh primerov je kratek recept s celotno skripto, pripravljeno za kopiranje.

- **[Gradnik z gumbom](guides/water-widget.md)**: Štejte kozarce vode z začetnega zaslona, ne da bi odprli Cove.
- **[Vaš dan v enem obvestilu](guides/morning-agenda.md)**: Današnji dogodki iz vašega koledarja, vsako jutro.
- **[Besedilo s fotografije](guides/photo-ocr.md)**: Izberite fotografijo in kopirajte besedilo z nje.
- **[Povzemite, kar ste kopirali](guides/summarize-clipboard.md)**: Applova umetna inteligenca v napravi, brezplačna in zasebna.
- **[Shranite spletno stran](guides/save-web-page.md)**: Shranite kateri koli članek kot čist Markdown.
- **[Safari in list za deljenje](guides/safari-and-share.md)**: Zaženite uporabniške skripte v Safariju in pošljite strani, besedilo ali fotografije v Cove.
- **[Zaženite iz Bližnjic ali Siri](guides/shortcuts.md)**: Posredujte vhod in prejmite rezultat nazaj.
- **[Kje sem in kakšno je vreme](guides/location-weather.md)**: Vaš naslov, vremenska napoved in kava v bližini.
- **[Pripravljeni primeri](examples.md)**: Že v vaši napravi. Odprite enega in pritisnite Zaženi.

## Vaša prva skripta

To vzame manj kot minuto. Odprite Cove, ustvarite novo datoteko z imenom `hello.py` (ali `hello.mjs` za Node) in prilepite to:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
```

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
```

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
```

Pritisnite ▶ (Zaženi) zgoraj desno v urejevalniku. Prvič vas iOS vpraša, ali sme Cove pošiljati obvestila: tapnite Dovoli. Prikaže se obvestilo in vaša naprava vas pozdravi.

To je vse, kar je klic SDK-ja: ime, kot je `notify`, in nekaj vrednosti, kot je naslov. [Začetek dela](getting-started.md) gre korak dlje, z vprašanjem in odgovorom.

## Kaj zmore

- Obvestila, gradnike na začetnem zaslonu, Aktivnosti v živo in iskanje Spotlight.
- Vaše koledarje, opomnike in stike, vašo lokacijo, zemljevide, alarme in časovnike, vreme ter Zdravje.
- Fotografije in kamero, branje besedila in kod QR, govorjenje in poslušanje, predvajanje in snemanje zvoka.
- Odložišče, Verigo ključev za gesla in ključe, izbirnik datotek in iCloud Drive.
- Opozorila, sezname, izbirnike datumov, predoglede datotek in spletne strani na zaslonu.
- Bližnjice in Siri, povezave, ki zaženejo vaše skripte, ter Applovo umetno inteligenco in prevajanje v napravi.

Vse teče v vaši napravi. Cove nima vmesnega strežnika: vaš koledar, fotografije in lokacija nikoli ne zapustijo vašega iPhona ali iPada, razen če jih vaša lastna skripta nekam pošlje.

## Besede, ki jih boste videli

- **Metoda**: ena stvar, ki jo SDK zmore, kot je `pim.calendar.getEvents` (branje dogodkov v koledarju). Del pred zadnjo piko je njena skupina: `pim` za osebne podatke, `media` za fotografije in zvok itd.
- **Parameter**: vrednost, ki jo podate metodi, kot je `title` obvestila.
- **Dovoljenje**: iOS vas enkrat vpraša, preden lahko Cove uporabi vaš koledar, fotografije, lokacijo in druge zasebne stvari. Svoj odgovor lahko pozneje spremenite v Nastavitve › Aplikacije › Cove.
- **JSON**: preprost način za zapis podatkov kot besedilo, kot je `{"title": "Hi"}`. Terminal ga uporablja za parametre in rezultate.
- **Promise in await**: v Node klic vrne Promise, kar pomeni »odgovor pride malo pozneje«. Pred klic napišite `await`, da počakate nanj.

## Kam naprej

- [Začetek dela](getting-started.md): vaše prve skripte v Pythonu, Node in terminalu, korak za korakom.
- [Primeri](examples.md): pripravljene skripte, kaj vsaka naredi in kako jo odpreti.
- [Ko gre kaj narobe](troubleshooting.md): vsaka napaka z preprostimi besedami in kaj storiti.
- [Uporaba z AI pomočniki](ai-assistants.md): naj ChatGPT, Claude, Codex ali Cursor napišejo skripte za Cove namesto vas.
- [Koncepti](concepts.md): kako delujejo klici, dovoljenja, ozadje in datoteke.
- [Prihod iz Scriptable](from-scriptable.md): vsak API v Scriptable in kaj uporabiti v Cove namesto njega.
- [Prihod iz Pythonista](from-pythonista.md): moduli iz Pythonista v Cove, kaj deluje in kaj ne.
- [Applov paket za Python (apple_fm_sdk)](apple-foundation-models.md): Applov uradni paket za model v napravi, vgrajen v Cove: pogovori, pretakanje in orodja z enako kodo kot na Macu.
- [Referenca](reference/index.md): vsaka metoda z uporabo v Pythonu, Node in terminalu ter primerom.

Če želite to dokumentacijo odpreti iz Cove, zaženite **Cove SDK: Open Documentation** v meniju Pomoč ali iz palete ukazov (iskalni seznam vseh ukazov v Cove; ⇧⌘P na tipkovnici). Odpre jo na tej spletni strani v vašem jeziku. Angleška različica je vgrajena v Cove za primere, ko ste brez povezave.
