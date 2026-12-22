# Cove SDK

Laat jou iPhone of iPad dinge doen met 'n paar reëls kode: elke oggend 'n herinnering, 'n legstuk met 'n knoppie, die teks in 'n foto. Die Cove SDK is in Cove ingebou. Daar is niks om te installeer nie, dit werk vanlyn, en dit werk dieselfde in Python, Node en die terminaal.

## Wat jy kan maak

Elkeen hiervan is 'n kort resep met die volledige skrif, gereed om te kopieer.

- **['n Legstuk met 'n knoppie](guides/water-widget.md)**: Tel glase water vanaf jou Tuisskerm, sonder om Cove oop te maak.
- **[Jou dag in een kennisgewing](guides/morning-agenda.md)**: Vandag se gebeure uit jou kalender, elke oggend.
- **[Teks uit 'n foto](guides/photo-ocr.md)**: Kies 'n foto en kopieer die teks daarin.
- **[Som op wat jy gekopieer het](guides/summarize-clipboard.md)**: Apple se KI op die toestel, gratis en privaat.
- **[Stoor 'n webblad](guides/save-web-page.md)**: Bewaar enige artikel as skoon Markdown.
- **[Safari en die Deelblad](guides/safari-and-share.md)**: Laat gebruikersskrifte in Safari loop en stuur bladsye, teks of foto's na Cove.
- **[Laat dit uit Kortpaaie of Siri loop](guides/shortcuts.md)**: Gee invoer deur en kry 'n resultaat terug.
- **[Waar is ek, en die weer](guides/location-weather.md)**: Jou adres, die weervoorspelling en koffie naby jou.
- **[Gereedgemaakte voorbeelde](examples.md)**: Reeds op jou toestel. Maak een oop en druk Loop.

## Jou eerste skrif

Dit neem minder as 'n minuut. Maak Cove oop, skep 'n nuwe lêer genaamd `hello.py` (of `hello.mjs` vir Node), en plak dit hier:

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

Druk ▶ (Loop) regs bo in die redigeerder. Die eerste keer vra iOS of Cove kennisgewings mag stuur: tik Laat toe. 'n Kennisgewing verskyn, en jou toestel sê hallo.

Dit is al wat 'n SDK-oproep is: 'n naam, soos `notify`, en 'n paar waardes, soos die titel. [Aan die slag](getting-started.md) gaan een stap verder, met 'n vraag en 'n antwoord.

## Wat dit kan doen

- Kennisgewings, Tuisskerm-legstukke, Regstreekse Aktiwiteite en Spotlight-soektog.
- Jou kalenders, herinneringe en kontakte, jou ligging, kaarte, wekkers en tydhouers, die weer en Gesondheid.
- Foto's en die kamera, lees van teks en QR-kodes, praat en luister, speel en opneem van klank.
- Die knipbord, die Sleutelhanger vir wagwoorde en sleutels, die lêerkieser en iCloud Drive.
- Waarskuwings, lyste, datumkiesers, lêervoorskoue en webblaaie, op die skerm.
- Kortpaaie en Siri, skakels wat jou skrifte laat loop, en Apple se KI en vertaling op die toestel.

Alles loop op jou toestel. Cove het geen bediener tussenin nie: jou kalender, foto's en ligging verlaat nooit jou iPhone of iPad nie, tensy jou eie skrif dit iewers heen stuur.

## Woorde wat jy sal sien

- **Metode**: een ding wat die SDK kan doen, soos `pim.calendar.getEvents` (lees kalendergebeure). Die deel voor die laaste punt is sy groep: `pim` vir persoonlike data, `media` vir foto's en klank, ensovoorts.
- **Parameter**: 'n waarde wat jy aan 'n metode gee, soos die `title` van 'n kennisgewing.
- **Toestemming**: iOS vra jou een keer voordat Cove jou kalender, foto's, ligging en ander privaat dinge mag gebruik. Jy kan jou antwoord later verander in Instellings › Apps › Cove.
- **JSON**: 'n eenvoudige manier om data as teks te skryf, soos `{"title": "Hi"}`. Die terminaal gebruik dit vir parameters en resultate.
- **Promise en await**: in Node gee 'n oproep 'n Promise terug, wat beteken "die antwoord kom 'n bietjie later". Skryf `await` voor die oproep om daarvoor te wag.

## Waarheen volgende

- [Aan die slag](getting-started.md): jou eerste skrifte in Python, Node en die terminaal, stap vir stap.
- [Voorbeelde](examples.md): die gereedgemaakte skrifte, wat elkeen doen en hoe om dit oop te maak.
- [Wanneer iets verkeerd loop](troubleshooting.md): elke fout in gewone taal, en wat om te doen.
- [Gebruik met KI-assistente](ai-assistants.md): laat ChatGPT, Claude, Codex of Cursor Cove-skrifte vir jou skryf.
- [Konsepte](concepts.md): hoe oproepe, toestemmings, die agtergrond en lêers werk.
- [Van Scriptable af](from-scriptable.md): elke Scriptable-API en wat om eerder in Cove te gebruik.
- [Van Pythonista af](from-pythonista.md): Pythonista se modules in Cove, wat werk en wat nie.
- [Apple se Python-pakket (apple_fm_sdk)](apple-foundation-models.md): Apple se amptelike pakket vir sy model op die toestel, ingebou in Cove: gesprekke, stroming en gereedskap, met dieselfde kode as op 'n Mac.
- [Verwysing](reference/index.md): elke metode, met Python-, Node- en terminaalgebruik en 'n voorbeeld.

Om hierdie dokumentasie uit Cove oop te maak, loop **Cove SDK: Open Documentation** vanuit die Help-kieslys, of vanuit die Opdragpalet (die deursoekbare lys van al Cove se opdragte; ⇧⌘P op 'n sleutelbord). Dit maak hulle op hierdie webwerf in jou taal oop. 'n Engelse kopie is in Cove ingebou vir wanneer jy vanlyn is.
