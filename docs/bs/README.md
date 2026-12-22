# Cove SDK

Neka vaš iPhone ili iPad rade stvari uz samo nekoliko linija koda: podsjetnik svako jutro, widget s dugmetom, tekst sa fotografije. Cove SDK je ugrađen u Cove. Ništa ne treba instalirati, radi van mreže i potpuno je isti u Pythonu, Nodeu i terminalu.

## Šta možete napraviti

Svaki od ovih primjera je kratak recept s kompletnim kodom, spreman za kopiranje.

- **[Widget s dugmetom](guides/water-widget.md)**: Brojite čaše vode direktno s Početnog ekrana, bez otvaranja Covea.
- **[Vaš dan u jednoj obavijesti](guides/morning-agenda.md)**: Današnji događaji iz vašeg kalendara, svako jutro.
- **[Tekst sa fotografije](guides/photo-ocr.md)**: Odaberite fotografiju i kopirajte tekst s nje.
- **[Sažmite ono što ste kopirali](guides/summarize-clipboard.md)**: Appleova AI na uređaju, besplatna i privatna.
- **[Sačuvajte web stranicu](guides/save-web-page.md)**: Sačuvajte bilo koji članak kao čist Markdown.
- **[Safari i meni za dijeljenje](guides/safari-and-share.md)**: Pokrećite korisničke skripte u Safariju i šaljite stranice, tekst ili fotografije u Cove.
- **[Pokrenite iz Prečica ili putem Siri](guides/shortcuts.md)**: Proslijedite ulaz i dobijte rezultat nazad.
- **[Gdje sam i kakvo je vrijeme](guides/location-weather.md)**: Vaša adresa, prognoza i kafa u blizini.
- **[Gotovi primjeri](examples.md)**: Već su na vašem uređaju. Otvorite jedan i pritisnite Pokreni.

## Vaša prva skripta

Ovo traje manje od minute. Otvorite Cove, napravite novu datoteku pod nazivom `hello.py` (ili `hello.mjs` za Node) i zalijepite ovo:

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

Pritisnite ▶ (Pokreni) u gornjem desnom uglu uređivača. Prvi put će vas iOS pitati smije li Cove slati obavijesti: dodirnite Dozvoli. Pojavit će se obavijest, a vaš uređaj će vas pozdraviti.

To je sve što jedan SDK poziv jeste: naziv, kao što je `notify`, i nekoliko vrijednosti, poput naslova. [Početak rada](getting-started.md) ide korak dalje, s pitanjem i odgovorom.

## Šta sve može

- Obavijesti, widgeti na Početnom ekranu, Aktivnosti uživo i Spotlight pretraga.
- Vaši kalendari, podsjetnici i kontakti, vaša lokacija, mape, alarmi i tajmeri, vrijeme i Zdravlje.
- Fotografije i kamera, čitanje teksta i QR kodova, govor i slušanje, reprodukcija i snimanje zvuka.
- Međumemorija, Privjesak za ključeve za lozinke i ključeve, birač datoteka i iCloud Drive.
- Upozorenja, liste, birači datuma, pregledi datoteka i web stranice na ekranu.
- Prečice i Siri, linkovi koji pokreću vaše skripte, te Appleova AI na uređaju i prevođenje.

Sve se izvršava na vašem uređaju. Cove nema nikakav server između: vaš kalendar, fotografije i lokacija nikada ne napuštaju vaš iPhone ili iPad osim ako ih vaša vlastita skripta nekuda ne pošalje.

## Pojmovi koje ćete sretati

- **Metoda**: jedna stvar koju SDK može uraditi, kao što je `pim.calendar.getEvents` (čitanje događaja iz kalendara). Dio prije zadnje tačke je njena grupa: `pim` za lične podatke, `media` za fotografije i zvuk, i tako dalje.
- **Parametar**: vrijednost koju prosljeđujete metodi, kao što je `title` obavijesti.
- **Dozvola**: iOS vas pita jednom prije nego što Cove može koristiti vaš kalendar, fotografije, lokaciju i druge privatne podatke. Svoj odgovor možete promijeniti kasnije u Postavke › Aplikacije › Cove.
- **JSON**: jednostavan način zapisivanja podataka kao teksta, kao što je `{"title": "Hi"}`. Terminal ga koristi za parametre i rezultate.
- **Promise i await**: u Nodeu, poziv vraća Promise, što znači "odgovor stiže malo kasnije". Napišite `await` ispred poziva da ga sačekate.

## Kuda dalje

- [Početak rada](getting-started.md): vaše prve skripte u Pythonu, Nodeu i terminalu, korak po korak.
- [Primjeri](examples.md): gotove skripte, šta svaka radi i kako je otvoriti.
- [Kada nešto pođe po zlu](troubleshooting.md): svaka greška jednostavnim riječima i šta uraditi.
- [Korištenje s AI asistentima](ai-assistants.md): pustite da ChatGPT, Claude, Codex ili Cursor pišu Cove skripte za vas.
- [Koncepti](concepts.md): kako rade pozivi, dozvole, pozadinski rad i datoteke.
- [Dolazak sa Scriptablea](from-scriptable.md): svaki Scriptable API i šta koristiti u Coveu umjesto njega.
- [Dolazak s Pythoniste](from-pythonista.md): Pythonistini moduli u Coveu, šta radi a šta ne.
- [Appleov Python paket (apple_fm_sdk)](apple-foundation-models.md): Appleov zvanični paket za model na uređaju, ugrađen u Cove: razgovori, strimovanje i alati, s istim kodom kao na Macu.
- [Referenca](reference/index.md): svaka metoda, s upotrebom u Pythonu, Nodeu i terminalu te primjerom.

Da biste otvorili ovu dokumentaciju iz Covea, pokrenite **Cove SDK: Open Documentation** iz menija Pomoć ili iz Palete naredbi (pretraživa lista svih Coveovih naredbi; ⇧⌘P na tastaturi). Otvara ih na ovoj web stranici na vašem jeziku. Engleska kopija je ugrađena u Cove za slučajeve kada ste van mreže.
