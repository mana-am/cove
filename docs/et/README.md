# Cove SDK

Pane oma iPhone või iPad tegutsema vaid mõne koodireaga: igahommikune meeldetuletus, nupuga vidin või fotol olev tekst. Cove SDK on Cove'i sisse ehitatud. Midagi pole vaja installida, see töötab võrguühenduseta ning on ühesugune nii Pythonis, Node'is kui ka terminalis.

## Mida saad luua

Igaüks neist on lühike juhend koos tervikliku skriptiga, mis on valmis kopeerimiseks.

- **[Nupuga vidin](guides/water-widget.md)**: loe avakuval veeklaase ilma Cove'i avamata.
- **[Sinu päev ühes teates](guides/morning-agenda.md)**: tänased sündmused kalendrist igal hommikul.
- **[Tekst fotolt](guides/photo-ocr.md)**: vali foto ja kopeeri sellel olev tekst.
- **[Tee kopeeritust kokkuvõte](guides/summarize-clipboard.md)**: Apple'i seadmesisene tehisintellekt, tasuta ja privaatne.
- **[Salvesta veebileht](guides/save-web-page.md)**: salvesta mis tahes artikkel puhta Markdownina.
- **[Safari ja jagamisleht](guides/safari-and-share.md)**: käivita Safaris kasutajaskripte ning saada lehti, teksti või fotosid Cove'i.
- **[Käivita Otseteede või Siri kaudu](guides/shortcuts.md)**: edasta sisend ja saa tulemus tagasi.
- **[Kus ma olen ja milline on ilm](guides/location-weather.md)**: sinu aadress, ilmaprognoos ja lähedal asuv kohvik.
- **[Valmis näited](examples.md)**: juba sinu seadmes olemas. Ava üks ja vajuta Käivita.

## Sinu esimene skript

See võtab vähem kui minuti. Ava Cove, loo uus fail nimega `hello.py` (või Node'i jaoks `hello.mjs`) ja kleebi sinna järgnev:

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

Vajuta redaktori paremas ülanurgas ▶ (Käivita). Esimesel korral küsib iOS, kas Cove võib saata teateid: puuduta Luba. Ilmub teade ja sinu seade ütleb tere.

Ongi kogu SDK kutse: nimi, näiteks `notify`, ja mõned väärtused, näiteks pealkiri. [Alustamine](getting-started.md) läheb sammu võrra kaugemale, koos küsimuse ja vastusega.

## Mida see teha oskab

- Teated, avakuva vidinad, reaalajas tegevused ja Spotlighti otsing.
- Sinu kalendrid, meeldetuletused ja kontaktid, asukoht, kaardid, äratused ja taimerid, ilm ja Tervis.
- Fotod ja kaamera, teksti ja QR-koodide lugemine, kõnelemine ja kuulamine, heli esitamine ja salvestamine.
- Lõikelaud, Võtmehoidja paroolide ja võtmete jaoks, failivalija ja iCloud Drive.
- Ekraanil kuvatavad hoiatused, loendid, kuupäevavalijad, failide eelvaated ja veebilehed.
- Otseteed ja Siri, lingid, mis käivitavad sinu skripte, ning Apple'i seadmesisene tehisintellekt ja tõlkimine.

Kõik töötab sinu seadmes. Cove'il pole vahepealset serverit: sinu kalender, fotod ja asukoht ei lahku kunagi sinu iPhone'ist või iPadist, kui sinu enda skript neid just kuhugi ei saada.

## Sõnad, mida kohtad

- **Meetod**: üks tegevus, mida SDK oskab teha, näiteks `pim.calendar.getEvents` (loe kalendrisündmusi). Viimase punkti ees olev osa on selle rühm: `pim` isiklike andmete jaoks, `media` fotode ja heli jaoks jne.
- **Parameeter**: väärtus, mille annad meetodile, näiteks teate `title`.
- **Luba**: iOS küsib sinult ühe korra enne, kui Cove saab kasutada sinu kalendrit, fotosid, asukohta ja muid privaatseid andmeid. Saad oma vastust hiljem muuta jaotises Seaded › Rakendused › Cove.
- **JSON**: lihtne viis andmete tekstina kirjutamiseks, näiteks `{"title": "Hi"}`. Terminal kasutab seda parameetrite ja tulemuste jaoks.
- **Promise ja await**: Node'is tagastab kutse Promise'i, mis tähendab, et „vastus tuleb veidi hiljem“. Kirjuta kutse ette `await`, et seda oodata.

## Kuhu edasi minna

- [Alustamine](getting-started.md): sinu esimesed skriptid Pythonis, Node'is ja terminalis, samm-sammult.
- [Näited](examples.md): valmis skriptid, mida igaüks neist teeb ja kuidas seda avada.
- [Kui midagi läheb valesti](troubleshooting.md): iga viga lihtsate sõnadega ja mida teha.
- [Kasutamine AI-assistentidega](ai-assistants.md): lase ChatGPT-l, Claude'il, Codexil või Cursoril endale Cove'i skripte kirjutada.
- [Põhimõtted](concepts.md): kuidas kutsed, load, taustatöö ja failid töötavad.
- [Üleminek Scriptable'ist](from-scriptable.md): iga Scriptable'i API ja mida selle asemel Cove'is kasutada.
- [Üleminek Pythonistast](from-pythonista.md): Pythonista moodulid Cove'is – mis töötab ja mis mitte.
- [Apple'i Pythoni pakett (apple_fm_sdk)](apple-foundation-models.md): Apple'i ametlik pakett seadmesisese mudeli jaoks, mis on Cove'i sisse ehitatud: vestlused, voogedastus ja tööriistad, sama koodiga nagu Macis.
- [Teatmik](reference/index.md): iga meetod koos Pythoni, Node'i ja terminali kasutuse ning näitega.

Nende dokumentide avamiseks Cove'ist käivita **Cove SDK: Open Documentation** menüüst Help või käsupaletist (otsitav loend kõigist Cove'i käskudest; klaviatuuril ⇧⌘P). See avab need sellel veebisaidil sinu keeles. Võrguühenduseta oleku jaoks on Cove'i sisse ehitatud ingliskeelne koopia.
