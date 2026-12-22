# Cove SDK

Priverskite savo iPhone ar iPad atlikti įvairius veiksmus vos keliomis kodo eilutėmis: kiekvieną rytą gauti priminimą, sukurti valdiklį su mygtuku ar nuskaityti tekstą iš nuotraukos. Cove SDK jau yra integruotas į Cove. Nereikia nieko papildomai diegti, viskas veikia neprisijungus prie interneto, o funkcijos yra vienodos tiek Python, tiek Node, tiek terminale.

## Ką galite sukurti

Kiekvienas iš šių pavyzdžių yra trumpas receptas su visu paruoštu kopijuoti scenarijumi.

- **[Valdiklis su mygtuku](guides/water-widget.md)**: skaičiuokite išgertas vandens stiklines tiesiai Pradžios ekrane, neatidarę Cove.
- **[Jūsų diena viename pranešime](guides/morning-agenda.md)**: šiandienos kalendoriaus įvykiai kiekvieną rytą.
- **[Tekstas iš nuotraukos](guides/photo-ocr.md)**: pasirinkite nuotrauką ir nukopijuokite joje esantį tekstą.
- **[Apibendrinkite tai, ką nukopijavote](guides/summarize-clipboard.md)**: įrenginyje veikiantis Apple dirbtinis intelektas – nemokamai ir privačiai.
- **[Išsaugokite tinklalapį](guides/save-web-page.md)**: išsaugokite bet kurį straipsnį tvarkingu Markdown formatu.
- **[Safari ir bendrinimo meniu](guides/safari-and-share.md)**: vykdykite naudotojo scenarijus Safari naršyklėje ir siųskite puslapius, tekstą ar nuotraukas į Cove.
- **[Paleiskite iš Sparčiųjų komandų arba Siri](guides/shortcuts.md)**: perduokite įvestį ir gaukite rezultatą atgal.
- **[Kur aš esu ir koks oras](guides/location-weather.md)**: jūsų adresas, orų prognozė ir artimiausios kavinės.
- **[Paruošti pavyzdžiai](examples.md)**: jau yra jūsų įrenginyje. Tiesiog atidarykite ir paspauskite Vykdyti.

## Jūsų pirmasis scenarijus

Tai užtruks mažiau nei minutę. Atidarykite Cove, sukurkite naują failą pavadinimu `hello.py` (arba `hello.mjs`, jei naudojate Node) ir įklijuokite šį kodą:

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

Paspauskite ▶ (Vykdyti) redaktoriaus viršutiniame dešiniajame kampe. Pirmą kartą iOS paklaus, ar Cove gali siųsti pranešimus: palieskite Leisti. Pasirodys pranešimas, o jūsų įrenginys ištars pasisveikinimą.

Tai ir yra visas SDK iškvietimas: pavadinimas, pavyzdžiui, `notify`, ir kelios reikšmės, pavyzdžiui, pavadinimas. Skyriuje [Darbo pradžia](getting-started.md) žengsime žingsnį toliau – su klausimu ir atsakymu.

## Ką jis gali padaryti

- Pranešimai, Pradžios ekrano valdikliai, Tiesioginė veikla ir Spotlight paieška.
- Jūsų kalendoriai, priminimai ir kontaktai, buvimo vieta, žemėlapiai, žadintuvai ir laikmačiai, orai bei Sveikata.
- Nuotraukos ir kamera, teksto bei QR kodų nuskaitymas, kalbėjimas ir klausymas, garso atkūrimas ir įrašymas.
- Iškarpinė, Raktinė slaptažodžiams ir raktams, failų parinkiklis ir iCloud Drive.
- Įspėjimai, sąrašai, datos parinkikliai, failų peržiūros ir tinklalapiai ekrane.
- Sparčiosios komandos ir Siri, nuorodos, paleidžiančios jūsų scenarijus, bei įrenginyje veikiantis Apple dirbtinis intelektas ir vertimas.

Viskas veikia jūsų įrenginyje. Cove neturi jokio tarpinio serverio: jūsų kalendorius, nuotraukos ir buvimo vieta niekada nepalieka jūsų iPhone ar iPad, nebent jūsų pačių scenarijus juos kur nors išsiunčia.

## Sąvokos, kurias sutiksite

- **Metodas**: vienas veiksmas, kurį gali atlikti SDK, pavyzdžiui, `pim.calendar.getEvents` (nuskaityti kalendoriaus įvykius). Dalis prieš paskutinį tašką nurodo grupę: `pim` – asmeniniams duomenims, `media` – nuotraukoms ir garsui ir t. t.
- **Parametras**: reikšmė, kurią perduodate metodui, pavyzdžiui, pranešimo `title`.
- **Leidimas**: iOS vieną kartą jūsų paklausia, ar Cove gali naudoti jūsų kalendorių, nuotraukas, buvimo vietą ir kitus privačius duomenis. Vėliau savo atsakymą galite pakeisti skiltyje Nustatymai › Programos › Cove.
- **JSON**: paprastas būdas užrašyti duomenis tekstu, pavyzdžiui, `{"title": "Hi"}`. Terminalas jį naudoja parametrams ir rezultatams.
- **Promise ir await**: Node aplinkoje iškvietimas grąžina Promise, o tai reiškia „atsakymas bus šiek tiek vėliau“. Prieš iškvietimą parašykite `await`, kad jo sulauktumėte.

## Kur keliauti toliau

- [Darbo pradžia](getting-started.md): pirmieji jūsų scenarijai Python, Node ir terminale, žingsnis po žingsnio.
- [Pavyzdžiai](examples.md): paruošti scenarijai, ką kiekvienas jų daro ir kaip juos atidaryti.
- [Kai kas nors nepavyksta](troubleshooting.md): kiekviena klaida paprastais žodžiais ir ką daryti.
- [Naudojimas su DI asistentais](ai-assistants.md): leiskite ChatGPT, Claude, Codex arba Cursor parašyti Cove scenarijus už jus.
- [Pagrindinės sąvokos](concepts.md): kaip veikia iškvietimai, leidimai, foninis darbas ir failai.
- [Perėjimas iš Scriptable](from-scriptable.md): visos Scriptable API ir ką vietoj jų naudoti Cove.
- [Perėjimas iš Pythonista](from-pythonista.md): Pythonista moduliai programoje Cove – kas veikia, o kas ne.
- [Apple Python paketas (apple_fm_sdk)](apple-foundation-models.md): oficialus Apple paketas jos įrenginyje veikiančiam modeliui, integruotas į Cove: pokalbiai, srautinis perdavimas ir įrankiai, naudojant tą patį kodą kaip ir Mac kompiuteryje.
- [Nuorodos](reference/index.md): kiekvienas metodas su Python, Node ir terminalo naudojimo būdu bei pavyzdžiu.

Norėdami atidaryti šią dokumentaciją iš Cove, paleiskite **Cove SDK: Open Documentation** iš meniu Help arba iš Command Palette (visų Cove komandų sąrašo su paieška; ⇧⌘P klaviatūroje). Ji atidarys dokumentaciją šioje svetainėje jūsų kalba. Angliška kopija yra integruota į Cove tam atvejui, jei būtumėte neprisijungę.
