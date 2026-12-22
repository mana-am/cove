# Cove SDK

Fă-ți iPhone-ul sau iPad-ul să execute sarcini cu doar câteva linii de cod: un memento în fiecare dimineață, un widget cu un buton sau extragerea textului dintr-o poză. Cove SDK este integrat direct în Cove. Nu trebuie să instalezi nimic, funcționează offline și este identic în Python, Node și terminal.

## Ce poți crea

Fiecare dintre acestea este o rețetă scurtă cu întregul script, gata de copiat.

- **[Un widget cu un buton](guides/water-widget.md)**: Numără paharele de apă direct de pe ecranul principal, fără să deschizi Cove.
- **[Ziua ta într-o singură notificare](guides/morning-agenda.md)**: Evenimentele de astăzi din calendarul tău, în fiecare dimineață.
- **[Text dintr-o poză](guides/photo-ocr.md)**: Alege o poză și copiază textul din ea.
- **[Rezumă ce ai copiat](guides/summarize-clipboard.md)**: Inteligența artificială Apple pe dispozitiv, gratuită și privată.
- **[Salvează o pagină web](guides/save-web-page.md)**: Păstrează orice articol ca fișier Markdown curat.
- **[Safari și foaia de partajare](guides/safari-and-share.md)**: Rulează scripturi de utilizator în Safari și trimite pagini, text sau poze către Cove.
- **[Rulează din Scurtături sau Siri](guides/shortcuts.md)**: Transmite date de intrare și primește un rezultat înapoi.
- **[Unde sunt și cum e vremea](guides/location-weather.md)**: Adresa ta, prognoza meteo și cafenelele din apropiere.
- **[Exemple gata făcute](examples.md)**: Sunt deja pe dispozitivul tău. Deschide unul și apasă Run.

## Primul tău script

Durează mai puțin de un minut. Deschide Cove, creează un fișier nou numit `hello.py` (sau `hello.mjs` pentru Node) și lipește acest cod:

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

Apasă ▶ (Run) în colțul din dreapta sus al editorului. Prima dată, iOS te va întreba dacă Cove poate trimite notificări: atinge Permite. Va apărea o notificare, iar dispozitivul tău te va saluta vocal.

Atât de simplu este un apel SDK: un nume, cum ar fi `notify`, și câteva valori, precum titlul. Ghidul [Primii pași](getting-started.md) merge un pas mai departe, cu o întrebare și un răspuns.

## Ce poate face

- Notificări, widgeturi pe ecranul principal, Activități live și căutare Spotlight.
- Calendarele, mementourile și contactele tale, localizarea, hărțile, alarmele și temporizatoarele, vremea și aplicația Sănătate.
- Poze și cameră, citirea textului și a codurilor QR, vorbire și ascultare, redare și înregistrare audio.
- Clipboardul, Portchei pentru parole și chei, selectorul de fișiere și iCloud Drive.
- Alerte, liste, selectoare de dată, previzualizări de fișiere și pagini web, afișate pe ecran.
- Scurtături și Siri, linkuri care îți rulează scripturile, precum și AI-ul și traducerile Apple pe dispozitiv.

Totul rulează pe dispozitivul tău. Cove nu are niciun server intermediar: calendarul, pozele și localizarea ta nu părăsesc niciodată iPhone-ul sau iPad-ul, decât dacă propriul tău script le trimite undeva.

## Termeni pe care îi vei întâlni

- **Metodă**: o acțiune pe care o poate face SDK-ul, cum ar fi `pim.calendar.getEvents` (citește evenimentele din calendar). Partea de dinaintea ultimului punct este grupul ei: `pim` pentru date personale, `media` pentru poze și sunet și așa mai departe.
- **Parametru**: o valoare pe care o transmiți unei metode, cum ar fi `title` pentru o notificare.
- **Permisiune**: iOS te întreabă o singură dată înainte ca aplicația Cove să poată accesa calendarul, pozele, localizarea și alte date private. Îți poți schimba răspunsul mai târziu în Configurări › Aplicații › Cove.
- **JSON**: un mod simplu de a scrie date ca text, cum ar fi `{"title": "Hi"}`. Terminalul îl folosește pentru parametri și rezultate.
- **Promise și await**: în Node, un apel returnează un Promise, ceea ce înseamnă „răspunsul vine puțin mai târziu”. Scrie `await` înaintea apelului pentru a aștepta rezultatul.

## Unde să mergi mai departe

- [Primii pași](getting-started.md): primele tale scripturi în Python, Node și terminal, pas cu pas.
- [Exemple](examples.md): scripturile gata făcute, ce face fiecare și cum să le deschizi.
- [Când ceva nu merge](troubleshooting.md): fiecare eroare explicată pe înțelesul tuturor și ce să faci.
- [Utilizare cu asistenți AI](ai-assistants.md): lasă ChatGPT, Claude, Codex sau Cursor să scrie scripturi Cove pentru tine.
- [Concepte](concepts.md): cum funcționează apelurile, permisiunile, rularea în fundal și fișierele.
- [Vii de la Scriptable](from-scriptable.md): fiecare API din Scriptable și ce să folosești în schimb în Cove.
- [Vii de la Pythonista](from-pythonista.md): modulele din Pythonista în Cove, ce funcționează și ce nu.
- [Pachetul Python de la Apple (apple_fm_sdk)](apple-foundation-models.md): pachetul oficial Apple pentru modelul său pe dispozitiv, integrat în Cove: conversații, streaming și instrumente, cu același cod ca pe Mac.
- [Referință](reference/index.md): fiecare metodă, cu modul de utilizare în Python, Node și terminal, plus un exemplu.

Pentru a deschide această documentație din Cove, rulează **Cove SDK: Open Documentation** din meniul Help sau din Command Palette (lista cu căutare a tuturor comenzilor din Cove; ⇧⌘P pe tastatură). Aceasta se va deschide pe acest site în limba ta. O copie în limba engleză este integrată în Cove pentru momentele când ești offline.
