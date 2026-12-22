# Käivita skripte Shortcutsist ja linkide kaudu

Cove toimingud rakenduses Shortcuts käivitavad Pythoni, Node’i või shelliskripte Cove avamata. `shortcuts.getInput` ja `shortcuts.setOutput` edastavad sisend- ja väljundteksti, `shortcuts.run` käivitab skriptist otsetee ja `cove://run` lingid käivitavad skripti kõikjalt.

## Cove toimingud rakenduses Shortcuts

| Toiming | Mida see teeb |
| --- | --- |
| **Käivita Pythoni kood** | Käivitab sisestatud koodi Cove Pythonis Cove avamata. Argumendid jõuavad loendisse `sys.argv[1:]`. Tagastab koodi väljundi. |
| **Käivita Pythoni skript** | Käivitab Cove kaustast `.py`-faili, näiteks `Scripts/report.py`, Cove avamata. Argumendid jõuavad loendisse `sys.argv[1:]`. |
| **Käivita shellikäsk** | Käivitab käsu Cove Linuxis Cove kaustas rakendust avamata. Sisend edastatakse standardsisendisse. Sobib Node’i (`node Scripts/tool.mjs`), Bashi ja muude keelte jaoks. |
| **Käivita käsk Coves** | Avab Cove ja käivitab käsu uues terminalis, kus näed selle väljundit. |

Kõiki toiminguid saab kasutada isiklikes automaatikates ja Siriga. Esimese kolme puhul saad lubada tõrke korral peatamise, et otsetee katkeks, kui skript lõpetab veaga.

## Sisend ja väljund

`shortcuts.getInput()` tagastab teksti, mille otsetee sellele käivitusele andis ehk toimingu **Käivita shellikäsk** sisendi. Kui käivitus toimus väljaspool rakendust Shortcuts, tagastab see `None` (Node’is `null`). Pythoni toimingutele anna tekst argumentidena ja loe seda loendist `sys.argv`.

`shortcuts.setOutput` määrab toimingu tagastusväärtuse, mis asendab skripti kogu väljundi. Tekst tagastatakse muutmata kujul ning loendid ja objektid JSON-tekstina. Kui käivitus toimus väljaspool rakendust Shortcuts, on tagastusväärtus väär.

Siin on Pythoni skript toimingule **Käivita shellikäsk**. Kasuta käsku `python3 Scripts/words.py` ja anna sisendiks veidi teksti:

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Otsetee saab tulemuseks `{"words": 12, "characters": 64}`. Väärtuste lugemiseks kasuta toimingut Get Dictionary from Input.

Sama näide Node’is käsuga `node Scripts/words.mjs`:

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bashis saad sama teha terminalikäsuga:

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Mis töötab aknata

Ülaltoodud toimingud, vidinanupud ja x-callback-url-lingid saavad skripti käivitada Cove avamata. Sel juhul kehtib järgmine:

- Töötavad taustal kasutatavad meetodid, nagu teavitused, kalender, meeldetuletused, kontaktid, failid, Keychain, iCloud, `web.evaluate`, seadmes töötav mudel ja vidinad.
- Meetodid, mis kuvavad midagi või vajavad ekraanil avatud Covet, annavad vea `needs-foreground`. Siia kuuluvad `ui.*`, valijad, kaamera, jagamismenüü, lõikelaua lugemine, praegune asukoht, haptiline tagasiside ja `shortcuts.run`.
- Luba küsitakse ainult siis, kui Cove on avatud. Enne automatiseerimist käivita skript üks kord Coves ja vasta küsimustele.
- Taustal töötavatele rakendustele eraldatakse vähem mälu. Süsteem võib mälumahukad skriptid (näiteks suurte NumPy massiivide või Pandas tabelitega) peatada. Nende jaoks kasuta toimingut **Käivita käsk Coves**.

Saad saadavust enne käivitamist kontrollida. Kui akent pole, annab `cove.app.capabilities.get()["methods"]["ui.alert"]` tulemuseks `{"available": false, "reason": "needs-foreground"}`.

## Otsetee käivitamine skriptist

`shortcuts.run` avab rakenduse Shortcuts, käivitab täpse nime järgi valitud otsetee, naaseb Cove rakendusse ja tagastab otsetee väljundi tekstina. Cove peab olema ekraanil avatud.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Kui otsetee ei andnud väljundit või peatasid selle, tagastatakse `None` (`null`). Kui Shortcuts ei anna juhtimist Covele tagasi, tekib pärast `timeout` sekundit (vaikimisi 300) viga `timeout`. `shortcuts.open(name="Log Water")` kuvab üksnes otsetee.

## Skripti käivitamine lingiga

Mis tahes rakendus, veebileht või otsetee (toiming Open URLs) saab käivitada Cove kaustas oleva skripti:

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` on absoluutne failitee või tee Cove kausta suhtes. Toetatud on Pythoni, Node’i (`.js`, `.mjs`, `.ts`), PHP, Ruby ja shelliskriptid.
- Igast parameetrist `arg` saab üks argument (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` lisab teksti, mille skript leiab avaldisega `cove.context["input"]`.
- Cove avaneb ja käivitab skripti uues terminalis. Esimesel korral pakub Cove valikuid Käivita, Luba alati ja Tühista. Sellise lingi võib avada iga veebileht, seega luba sel viisil käivitada ainult skripte, mida usaldad.

Kui soovid käivitada skripti terminali avamata ja saada selle väljundi tagasi, kasuta x-callback-url-vormingut:

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Kui skript lõpetab olekukoodiga 0, avab Cove aadressi `x-success` parameetriga `result=<what it printed>`. Muul juhul avab Cove aadressi `x-error` parameetritega `errorMessage` ja `errorCode`.

## Kust skript käivitati

`cove.context` (Python) ja `context` (Node) annavad skriptile teada, kuidas see käivitati. Kui käivitasid skripti ise või see käivitati mõne Shortcutsi toiminguga, on väärtus `{}`. Shortcutsi puhul kasuta `shortcuts.getInput()`.

| `source` | Käivitaja | Veel kontekstis |
| --- | --- | --- |
| `link` | Link `cove://run` | `url`, `input` |
| `x-callback-url` | Link `cove://x-callback-url/run` | `url`, `input` |
| `notification` | Parameetriga `run` saadetud teavituse puudutus | `notification`: `{id, action}` (`open` või nupu tunnus) |
| `widget` | Vidina nupp või värskendusskript | `widget` (vidina tunnus), `action` (`button` või `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

Kontekst on JSON-vormingus keskkonnamuutujas `COVE_CONTEXT`, nii et seda saavad lugeda ka shelliskriptid ja muudes keeltes kirjutatud programmid.

## Kui midagi läheb valesti

- Kui toiming ei tagasta midagi, ei väljastanud skript midagi ega kutsunud välja meetodit `setOutput`. Vaata Coves viimaste käivituste loendit, mis on saadaval ka vidinana.
- `needs-foreground` tähendab, et skript kasutas meetodit, mis vajab ekraanil avatud Covet. Vaata ülaltoodud loendit.
- `permission-denied` tähendab, et luba jäeti andmata. Anna luba menüüs Seaded › Rakendused › Cove.
- Kui lingi avamisel midagi ei juhtu, ei pruugi failiteed `script` Cove kaustas olemas olla või puudutasid nuppu Tühista.

## Järgmised sammud

- Cove näidete kaustas `cove-sdk` on käivitusvalmis failid `shortcuts_io.sh` (shellikäsu sisend ja väljund) ning `run_from_link.py` (käivitamine lingiga `cove://run` või Spotlighti kirje kaudu ning väärtuse `cove.context` sisu).
- Juhendis [Sinu päev ühes hommikuses teavituses](morning-agenda.md) lood skripti, mille automaatika käivitab igal hommikul.
- Juhendis [Veebilehe salvestamine Markdownina](save-web-page.md) käivitad skripti otsetee abil Safari jagamismenüüst.
- Lube, taustal töötamist ja vigu käsitleb põhjalikumalt leht [Põhimõisted](../concepts.md).
