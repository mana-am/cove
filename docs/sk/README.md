# Cove SDK

Rozhýbte svoj iPhone alebo iPad pomocou pár riadkov kódu: ranná pripomienka, widget s tlačidlom, text z fotky. Cove SDK je zabudované priamo v Cove. Nič netreba inštalovať, funguje offline a v Pythone, Node aj v termináli sa používa rovnako.

## Čo môžete vytvoriť

Každá z týchto ukážok je krátky návod s celým skriptom, pripraveným na skopírovanie.

- **[Widget s tlačidlom](guides/water-widget.md)**: Počítajte poháre vody priamo z Plochy, bez otvárania Cove.
- **[Váš deň v jednom hlásení](guides/morning-agenda.md)**: Dnešné udalosti z kalendára každé ráno.
- **[Text z fotky](guides/photo-ocr.md)**: Vyberte fotku a skopírujte text, ktorý na nej je.
- **[Zhrnutie toho, čo ste skopírovali](guides/summarize-clipboard.md)**: Vstavaná AI od Apple priamo v zariadení, zadarmo a súkromne.
- **[Uloženie webovej stránky](guides/save-web-page.md)**: Uložte si akýkoľvek článok ako čistý Markdown.
- **[Safari a Hárok zdieľania](guides/safari-and-share.md)**: Spúšťajte používateľské skripty v Safari a posielajte stránky, text alebo fotky do Cove.
- **[Spustenie zo Skratiek alebo cez Siri](guides/shortcuts.md)**: Pošlite vstup dnu a získajte výsledok späť.
- **[Kde som a aké je počasie](guides/location-weather.md)**: Vaša adresa, predpoveď a kaviareň nablízku.
- **[Hotové príklady](examples.md)**: Už ich máte v zariadení. Stačí jeden otvoriť a klepnúť na Spustiť.

## Váš prvý skript

Zaberie to menej než minútu. Otvorte Cove, vytvorte nový súbor s názvom `hello.py` (alebo `hello.mjs` pre Node) a vložte tento kód:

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

Klepnite na ▶ (Spustiť) v pravom hornom rohu editora. Prvýkrát sa iOS opýta, či vám Cove môže posielať hlásenia: klepnite na Povoliť. Zobrazí sa hlásenie a zariadenie vás pozdraví.

Takto jednoducho vyzerá každé volanie SDK: názov, napríklad `notify`, a niekoľko hodnôt, napríklad nadpis. V časti [Začíname](getting-started.md) pôjdeme o krok ďalej, s otázkou a odpoveďou.

## Čo všetko dokáže

- Hlásenia, widgety na Ploche, Aktivity naživo a vyhľadávanie cez Spotlight.
- Vaše kalendáre, pripomienky a kontakty, poloha, mapy, budíky a časovače, počasie a apka Zdravie.
- Fotky a kamera, čítanie textu a QR kódov, reč a počúvanie, prehrávanie a nahrávanie zvuku.
- Schránka, Kľúčenka na heslá a kľúče, výber súborov a iCloud Drive.
- Upozornenia, zoznamy, výber dátumu, náhľady súborov a webové stránky priamo na obrazovke.
- Skratky a Siri, odkazy, ktoré spúšťajú vaše skripty, a AI či preklad od Apple priamo v zariadení.

Všetko beží vo vašom zariadení. Cove nemá medzi sebou a vami žiadny server: váš kalendár, fotky ani poloha nikdy neopustia iPhone alebo iPad, pokiaľ ich váš vlastný skript niekam nepošle.

## Pojmy, s ktorými sa stretnete

- **Metóda**: jedna vec, ktorú SDK dokáže urobiť, napríklad `pim.calendar.getEvents` (načíta udalosti z kalendára). Časť pred poslednou bodkou je jej skupina: `pim` pre osobné údaje, `media` pre fotky a zvuk a podobne.
- **Parameter**: hodnota, ktorú metóde odovzdáte, napríklad `title` pri hlásení.
- **Povolenie**: iOS sa vás raz opýta, kým Cove získa prístup k vášmu kalendáru, fotkám, polohe a ďalším súkromným údajom. Svoju voľbu môžete kedykoľvek zmeniť v Nastavenia › Apky › Cove.
- **JSON**: jednoduchý spôsob zápisu dát ako textu, napríklad `{"title": "Hi"}`. Terminál ho používa pre parametre aj výsledky.
- **Promise a await**: v Node volanie vráti Promise, čo znamená „odpoveď príde o chvíľu“. Ak na ňu chcete počkať, napíšte pred volanie `await`.

## Kam ďalej

- [Začíname](getting-started.md): vaše prvé skripty v Pythone, Node a termináli, krok za krokom.
- [Príklady](examples.md): hotové skripty, čo ktorý robí a ako ho otvoriť.
- [Keď sa niečo pokazí](troubleshooting.md): každá chyba vysvetlená jednoducho a čo s ňou urobiť.
- [Použitie s AI asistentmi](ai-assistants.md): nechajte ChatGPT, Claude, Codex alebo Cursor písať skripty pre Cove za vás.
- [Základné princípy](concepts.md): ako fungujú volania, povolenia, beh na pozadí a súbory.
- [Prechod zo Scriptable](from-scriptable.md): každé API zo Scriptable a čo namiesto neho použiť v Cove.
- [Prechod z Pythonisty](from-pythonista.md): moduly z Pythonisty v Cove, čo funguje a čo nie.
- [Balík Python od Apple (apple_fm_sdk)](apple-foundation-models.md): oficiálny balík od Apple pre jeho model priamo v zariadení, zabudovaný v Cove: konverzácie, streamovanie aj nástroje, s rovnakým kódom ako na Macu.
- [Referenčná príručka](reference/index.md): každá metóda s použitím v Pythone, Node aj termináli a s príkladom.

Ak chcete túto dokumentáciu otvoriť priamo z Cove, spustite **Cove SDK: Open Documentation** z ponuky Help alebo z palety príkazov (vyhľadávateľného zoznamu všetkých príkazov Cove; na klávesnici ⇧⌘P). Otvorí sa na tomto webe vo vašom jazyku. Anglická kópia je zabudovaná priamo v Cove pre prípad, že ste offline.
