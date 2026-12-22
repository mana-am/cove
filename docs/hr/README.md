# Cove SDK

Neka vaš iPhone ili iPad radi stvari uz nekoliko redaka koda: podsjetnik svako jutro, widget s gumbom, tekst s fotografije. Cove SDK ugrađen je u Cove. Ništa ne treba instalirati, radi izvan mreže i jednak je u Pythonu, Nodeu i terminalu.

## Što možete izraditi

Svaki od ovih primjera kratak je recept s cijelom skriptom, spreman za kopiranje.

- **[Widget s gumbom](guides/water-widget.md)**: Brojite čaše vode s Početnog zaslona, bez otvaranja aplikacije Cove.
- **[Vaš dan u jednoj obavijesti](guides/morning-agenda.md)**: Današnji događaji iz vašeg kalendara, svako jutro.
- **[Tekst s fotografije](guides/photo-ocr.md)**: Odaberite fotografiju i kopirajte tekst s nje.
- **[Sažmite ono što ste kopirali](guides/summarize-clipboard.md)**: Appleova AI na uređaju, besplatna i privatna.
- **[Spremite web-stranicu](guides/save-web-page.md)**: Spremite bilo koji članak kao čisti Markdown.
- **[Safari i izbornik za dijeljenje](guides/safari-and-share.md)**: Pokrećite korisničke skripte u Safariju i šaljite stranice, tekst ili fotografije u Cove.
- **[Pokretanje iz Prečaca ili putem Siri](guides/shortcuts.md)**: Proslijedite ulazne podatke i dobijte rezultat natrag.
- **[Gdje sam i kakvo je vrijeme](guides/location-weather.md)**: Vaša adresa, prognoza i kava u blizini.
- **[Gotovi primjeri](examples.md)**: Već su na vašem uređaju. Otvorite jedan i pritisnite Pokreni.

## Vaša prva skripta

Ovo traje manje od minute. Otvorite Cove, izradite novu datoteku pod nazivom `hello.py` (ili `hello.mjs` za Node) i zalijepite ovo:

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

Pritisnite ▶ (Pokreni) u gornjem desnom kutu uređivača. Prvi put iOS pita smije li Cove slati obavijesti: dodirnite Dopusti. Pojavit će se obavijest, a vaš uređaj će izgovoriti pozdrav.

To je sve što poziv SDK-a jest: naziv, kao što je `notify`, i nekoliko vrijednosti, kao što je naslov. [Početak rada](getting-started.md) ide korak dalje, s pitanjem i odgovorom.

## Što sve može

- Obavijesti, widgete na Početnom zaslonu, Aktivnosti uživo i Spotlight pretraživanje.
- Vaše kalendare, podsjetnike i kontakte, vašu lokaciju, karte, alarme i brojače, vrijeme i Zdravlje.
- Fotografije i kameru, čitanje teksta i QR kodova, govor i slušanje, reprodukciju i snimanje zvuka.
- Međuspremnik, Privjesak ključeva za lozinke i ključeve, birač datoteka i iCloud Drive.
- Upozorenja, popise, birače datuma, preglede datoteka i web-stranice na zaslonu.
- Prečace i Siri, poveznice koje pokreću vaše skripte te Appleovu AI na uređaju i prevođenje.

Sve se izvršava na vašem uređaju. Cove nema poslužitelj između: vaš kalendar, fotografije i lokacija nikada ne napuštaju vaš iPhone ili iPad osim ako ih vaša vlastita skripta nekamo ne pošalje.

## Pojmovi koje ćete susretati

- **Metoda**: jedna radnja koju SDK može izvršiti, kao što je `pim.calendar.getEvents` (čitanje događaja u kalendaru). Dio prije zadnje točke njezina je skupina: `pim` za osobne podatke, `media` za fotografije i zvuk i tako dalje.
- **Parametar**: vrijednost koju dajete metodi, kao što je `title` obavijesti.
- **Dopuštenje**: iOS vas pita jednom prije nego što Cove može koristiti vaš kalendar, fotografije, lokaciju i druge privatne podatke. Svoj odgovor možete promijeniti kasnije u Postavke › Aplikacije › Cove.
- **JSON**: jednostavan način zapisivanja podataka kao teksta, kao što je `{"title": "Hi"}`. Terminal ga koristi za parametre i rezultate.
- **Promise i await**: u Nodeu poziv vraća Promise, što znači „odgovor stiže malo kasnije”. Napišite `await` ispred poziva da biste ga pričekali.

## Kamo dalje

- [Početak rada](getting-started.md): vaše prve skripte u Pythonu, Nodeu i terminalu, korak po korak.
- [Primjeri](examples.md): gotove skripte, što svaka radi i kako je otvoriti.
- [Kad nešto pođe po zlu](troubleshooting.md): svaka pogreška jednostavnim riječima i što učiniti.
- [Korištenje s AI pomoćnicima](ai-assistants.md): neka ChatGPT, Claude, Codex ili Cursor pišu Cove skripte za vas.
- [Koncepti](concepts.md): kako rade pozivi, dopuštenja, pozadinski rad i datoteke.
- [Dolazak iz Scriptablea](from-scriptable.md): svaki Scriptable API i što umjesto njega koristiti u aplikaciji Cove.
- [Dolazak iz Pythoniste](from-pythonista.md): moduli Pythoniste u aplikaciji Cove, što radi, a što ne.
- [Appleov Python paket (apple_fm_sdk)](apple-foundation-models.md): Appleov službeni paket za njegov model na uređaju, ugrađen u Cove: razgovori, strujanje i alati, s istim kodom kao na Macu.
- [Referenca](reference/index.md): svaka metoda, s upotrebom u Pythonu, Nodeu i terminalu te primjerom.

Da biste otvorili ovu dokumentaciju iz aplikacije Cove, pokrenite **Cove SDK: Open Documentation** iz izbornika Pomoć ili iz Palete naredbi (pretraživog popisa svih naredbi aplikacije Cove; ⇧⌘P na tipkovnici). Otvara se na ovoj web-stranici na vašem jeziku. Engleski primjerak ugrađen je u Cove za slučaj da ste izvan mreže.
