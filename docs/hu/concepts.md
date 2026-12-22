# Fogalmak

Ez az oldal bemutatja, hogyan működik a Cove SDK: hogyan jut el egy hívás a célba, mi romolhat el, milyen engedélyekre van szükség, mi működik a háttérben, és hová kerülnek a fájlok. Olvasd el egyszer; az útmutatók és a referencia erre épülnek.

## Hogyan működik egy hívás

Minden metódusnak egy teljes neve van, például `pim.calendar.getEvents`. A Cove egyetlen táblázatban tartja ezeket a metódusokat. A Python, a Node és a terminál is ugyanazt a táblázatot éri el, így ugyanaz a metódus mindenhol ugyanúgy viselkedik.

- **Python** (Cove Python: `python3` a Cove termináljában, a Futtatás gomb, jegyzetfüzetek, a Parancsok műveletei): `import cove`. A hívás megvárja, amíg befejeződik, és visszaadja az eredményt. A nevek aláhúzást használnak (`cove.pim.calendar.get_events`), és minden paraméter nevesített (`start_date="2026-12-15"`). Amíg egy hívás várakozik, a többi Python-szál tovább fut.
- **Node** (Cove Node: `node` a Cove termináljában és a Futtatás gomb): `import { pim } from 'cove'` vagy `const { pim } = require('cove')`. A hívás egy Promise-t ad vissza. A nevek camelCase formátumúak, a paraméterek pedig egyetlen objektumban vannak (`{ startDate: '2026-12-15' }`).
- **A terminál**: a `cove call <method> '<json>'` JSON-ként írja ki az eredményt, készen a `jq` számára; ha az eredmény null (Mégsem gomb, vagy nincs találat), nem ír ki semmit, így a `[ -z "$answer" ]` megmutatja. Bármilyen nyelvből és bármilyen Linux programból működik. 0-val lép ki, ha a hívás sikerült, 1-gyel, ha sikertelen volt, 2-vel, ha a metódus neve vagy a paraméterek hibásak, és 130-cal Ctrl+C után. Két rövid parancs: `cove notify "Title" "Text"` és `cove methods`.

A paraméterek és az eredmények JSON-formátumúak, ami egy egyszerű módja az adatok szövegként való leírásának: szöveg, számok, igaz és hamis, listák és objektumok. A dátumok ISO 8601 szövegek, például `2026-12-15` vagy `2026-12-15T09:30` (helyi idő, időzóna nélkül).

A leggyakrabban használt metódusoknak rövid nevük is van Pythonban és Node-ban: `cove.notify`, `cove.speak`, `cove.copy` és `cove.paste`.

A `cove` modul a Cove része, és mindig illeszkedik az alkalmazáshoz. Ne használj `pip install` vagy `npm install` parancsot egy `cove` nevű csomaghoz; a Cove sajátját úgyis előbb találja meg. Ha a Cove-od újabb, mint a modulban elérhető metódus, hívd meg név szerint: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` Pythonban, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` Node-ban.

A modul csak a Cove-on belül működik iPhone-on és iPaden (`python3`, `python3-linux` és Cove `node`). Számítógépen, vagy a Linux `node-linux` környezetben `needs-app` hibát dob. Más Linux programok használhatják a `cove call` parancsot.

<a id="errors"></a>

## Hibák

A sikertelen hívás Pythonban `cove.CoveError`, Node-ban `CoveError` kivételt dob. A terminálban a `cove call` a `cove: <code>: <message>` szöveget írja ki. A hibának van egy `code` kódja, egy üzenete és egy `retryable` mezője, amely megmondja, érdemes-e később újra próbálkozni.

| Kód | Mi történt | Újrapróbálható |
| --- | --- | --- |
| `permission-denied` | A felhasználó nem engedélyezte (rendszerengedély vagy terminál-hozzáférés). | nem |
| `needs-foreground` | A Cove-nak nyitva kell lennie a képernyőn, de nincs nyitva (widget gomb, háttérben futó Parancs). | igen |
| `capability-unavailable` | Ez az eszköz vagy rendszer nem képes rá: nincs kamera, régebbi iOS, kikapcsolt Apple Intelligence, nincs hálózat. | nem |
| `invalid-input` | Egy paraméter hiányzik, rossz típusú, vagy olyan értéke van, amelyet nem tud fogadni. | nem |
| `busy` | Valami más éppen használja. | igen |
| `timeout` | Tovább tartott, mint amennyit a metódus engedélyez. A Cove leállította. | igen |
| `cancelled` | A program állította le: Ctrl+C, vagy a program hamarabb véget ért. | nem |
| `unknown-method` | Nincs ilyen metódus ebben a Cove-ban. Frissítsd a Cove-ot, vagy ellenőrizd a nevet. | nem |
| `native-error` | Az iOS hibát jelzett. Az üzenet megmondja, mi volt az. | nem |
| `needs-app` | A modul a Cove-on kívül fut. | nem |

Mit tegyél az egyes esetekben, közérthetően: [Ha valami elromlik](troubleshooting.md).

Ha a felhasználó megszakítja a műveletet, az nem hiba. Amikor valaki a Mégsem gombra koppint egy párbeszédablakban, bezár egy választót vagy egy megosztási lapot, a hívás Pythonban `None`, Node-ban `null` értéket ad vissza. Mindig ellenőrizd ezt.

```python
import cove

try:
    photo = cove.media.photo_picker.pick_single()
    if photo is None:
        print("No photo chosen.")
except cove.CoveError as error:
    if error.code == "needs-foreground":
        print("Open Cove and run this again.")
    else:
        raise
```

## Megszakítás Ctrl+C-vel

Nyomd meg a Ctrl+C-t a terminálban, miközben egy hívás várakozik, és a hívás is megszakad: a nyitott párbeszédablak bezárul, a beszéd leáll, a weboldal betöltése megáll. Pythonban a szokásos `KeyboardInterrupt` kivételt kapod. A `cove call` 130-as kóddal lép ki. Amikor egy Node-program véget ér, a befejezetlen hívásai megszakadnak.

Minden metódusnak van időkorlátja is. Amikor lejár, a Cove megszakítja a hívást, és `timeout` hibával leáll. A párbeszédablakok és választók legfeljebb tíz percig várnak; a legtöbb más hívás 30 másodpercig. A referencia felsorolja az egyes metódusok korlátját.

## Engedélyek

A személyes adatokat olvasó vagy hardvert használó metódusok az első alkalommal rendszerengedélyt kérnek: Naptárak, Emlékeztetők, Kontaktok, Helyzet, Fotók, Kamera, Mikrofon, Beszédfelismerés, Értesítések, Mozgás és fitnesz, Bluetooth, Egészség és Ébresztők. A referencia megmondja, melyik metódushoz milyen engedély kell.

- Az első hívás megjeleníti a rendszerkérdést. Ezt az első hívást úgy végezd el, hogy a Cove nyitva van a képernyőn, például futtasd le egyszer a szkriptet a szerkesztőből.
- Ha a felhasználó nemet mond, a hívások `permission-denied` hibával sikertelenek lesznek. A felhasználó a Beállítások › Alkalmazások › Cove menüpontban módosíthatja ezt.
- Egyes területeken van olyan metódus, amely csak rákérdez, például a `pim.calendar.requestAccess`. Nincs szükséged rá: bármelyik hívás rákérdez, amikor kell.

A Cove-ban lévő szkriptek a tieid, így a Cove nem kérdez rá újra minden egyes szkriptnél. Az iOS egyszer dönt a teljes Cove nevében.

### A terminál egyszeri jóváhagyása

A Cove termináljában bármilyen Linux program futhat, beleértve az általad telepített csomagokat is. Ezért amikor egy terminálprogram (`cove call` vagy egy azt futtató program) először olvas egy bizonyos típusú személyes adatot, például a naptáradat vagy a helyzetedet, a Cove megkérdezi: „Engedélyezed a terminálprogramoknak a naptár használatát?”. A válaszodat az adott adattípusra megjegyzi.

- A Cove Pythonban és Cove Node-ban futó programoknak (`python3`, `node`, a Futtatás gomb) nincs erre szükségük; csak a többi terminálprogramnak.
- Nézd meg a válaszaidat a `cove call app.terminalAccess.list` paranccsal. Felejtsd el őket a `cove call app.terminalAccess.reset` paranccsal, hogy újra rákérdezzen.
- Ha nemet mondtál, a hívás `permission-denied` hibával sikertelen lesz. A kérdéshez a Cove-nak a képernyőn kell lennie; nélküle a hívás `needs-foreground` hibával leáll.

<a id="foreground-and-background"></a>

## Előtér és háttér

Egyes metódusok megjelenítenek valamit a képernyőn: párbeszédablakokat, listákat, választókat, a megosztási lapot, a kamerát, fájl-előnézeteket. Mások egyéb okokból igénylik, hogy a Cove a képernyőn legyen, például az aktuális helyzet lekéréséhez. Ezek csak akkor működnek, amikor a Cove nyitva van a képernyőn.

A szkriptek ablak nélkül is futhatnak: a Parancsok egy olyan műveletéből, amely nem nyitja meg a Cove-ot, egy főképernyő-widget gombjáról, vagy egy widget frissítő szkriptjéből. Ott ezek a metódusok `needs-foreground` hibával sikertelenek lesznek. Minden más működik: értesítések, a naptár (ha már engedélyezve van), a vágólapra írás, a Kulcskarika, fájlok, a háttérben lévő weboldalak, widgetek.

Ellenőrizd a hívás előtt. Az `app.capabilities.get` minden metódusról visszaadja, hogy használható-e itt és most, és ha nem, miért:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Az ok lehet `device` (ez az eszköz nem rendelkezik vele), `os` (újabb iOS-t igényel), `needs-foreground` (a Cove nincs a képernyőn) vagy `entry` (ez a futtatási mód nem használhatja). A terminálból a `cove methods` ugyanezt a listát mutatja.

<a id="files-and-paths"></a>

## Fájlok és elérési utak

Az SDK által neked készített fájlok a `~/Cove SDK/<kind>` mappába kerülnek: a terminál saját mappájában (`~`) található Cove SDK mappába, amely a Linuxban mindig létezik, bármelyik mappa is van nyitva a szerkesztőben. Az alkalmazáson belül van, így a Fájlok alkalmazás nem mutatja: ha meg akarsz tartani egy fájlt, helyezd át a Cove mappájába vagy egy projektbe, vagy engedd a felhasználónak elmenteni a `data.fileExport.save` segítségével. Például:

- `Photos`: a kiválasztott fotók, vagy a legújabbak a könyvtáradból.
- `Camera`: az általad készített fotók és videók.
- `Scans`: beolvasott dokumentumoldalak.
- `Imports`: a rendszer fájlválasztójával kiválasztott fájlok.
- `Clipboard`: a vágólapról származó képek.
- `Recordings`: az általad rögzített hang.

A weboldalak képernyőképei (`web.screenshot`) szintén kapnak ott egy mappát. A metódusok minden fájl teljes elérési útját visszaadják. Ugyanaz az elérési út működik Cove Pythonban, Cove Node-ban és a terminálban is, bármelyik mappa van nyitva. Helyezd át vagy töröld ezeket a fájlokat, amikor már nincs szükséged rájuk.

Amikor egy metódusnak fájl elérési utat adsz meg:

- A teljes elérési utak a legbiztonságosabbak: `os.path.abspath("notes.txt")` Pythonban, `path.resolve('notes.txt')` Node-ban.
- Azok a paraméterek, amelyek típusa `path` a referenciában, a relatív elérési utat a program aktuális mappájához képest értelmezik (a `cove call` esetében a terminál aktuális mappájához képest).
- Más fájlparaméterek a relatív elérési utat a Cove mappájához (Dokumentumok) képest olvassák, például `Scripts/water.py`. A widget gombja, az értesítés vagy a `cove://run` link által megnevezett szkriptek ugyanúgy működnek.
- A terminálból a fájlnak egy olyan mappában kell lennie, amelyet a Cove nyitott meg (például a Cove saját mappájában vagy egy általad megnyitott projektben), nem csak a Linuxon belül (például a `/tmp` mappában). A saját mappa (`~`) is működik, ahol a fenti fájlok is találhatók.

## Honnan indult a futtatás

A szkriptjeid a szerkesztőn kívülről is elindulhatnak: egy linkről, egy főképernyő-widget gombjáról, egy megérintett értesítésből vagy a Parancsokból. A szkript a `cove.context` (Python) vagy `context` (Node) segítségével tudja meg, hogyan indult. Ez a `COVE_CONTEXT` környezeti változóból olvasódik ki, így más nyelveken írt programok is kiolvashatják. Ha kézzel futtatsz egy szkriptet, ez üres.

| `source` | Indította | Egyéb mezők |
| --- | --- | --- |
| `link` | egy `cove://run?script=...` link | `url`, `input` |
| `x-callback-url` | egy `cove://x-callback-url/run?script=...` link egy másik alkalmazásból | `url`, `input` |
| `notification` | egy `run` paraméterrel küldött értesítésre koppintás | `notification`: `{ id, action }` |
| `widget` | egy widget gombja, vagy annak frissítő szkriptje | `widget`, `action` (`button` vagy `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Linkek:

- A `cove://run?script=Scripts/report.py&arg=today` egy új terminálban futtatja a szkriptet, így látod a kimenetét. Ismételd meg az `arg` paramétert további argumentumokhoz; ezek `sys.argv[1:]` vagy `process.argv.slice(2)` néven érkeznek meg.
- A `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` ablak nélkül futtatja, és megnyitja az `x-success` URL-t a `result=<output>` paraméterrel (`x-error` és `errorMessage=`, ha sikertelen). Az x-callback-url-t ismerő alkalmazások használhatják.
- Amikor egy link először nevez meg egy szkriptet, a Cove megkérdezi, hogy futtassa-e. A „Mindig engedélyezem” megjegyzi azt a szkriptet.

A Parancsokból a Cove Parancssor futtatása, Python-kód futtatása és Python-szkript futtatása műveletei a Cove megnyitása nélkül indítják el a szkriptedet. A szkript a `shortcuts.getInput` segítségével olvassa ki a parancs bemenetét, és a `shortcuts.setOutput` segítségével állítja be a művelet eredményét. Lásd a [Parancsok útmutatót](guides/shortcuts.md).

## Annak ellenőrzése, hogy mi működik

- A `cove methods` a terminálban felsorolja az összes metódust, és hogy használható-e most.
- Az `app.capabilities.get` ugyanezt adja meg egy szkriptben, az SDK-verzióval és a rendszerverzióval együtt.
- Minden metódus referencia-bejegyzése megmondja, hol működik, milyen engedélyre van szüksége, mi az időkorlátja, és melyik Cove-verzió adta hozzá.

Azoknak, akik magán a Cove-on dolgoznak: az SDK-nak van egy öntesztje a Cove forráskódjának `sdk/tests` mappájában. Lefuttat minden lehetséges metódust Pythonban, Node-ban és a terminálban, egy szimulátorban, és felsorolja azokat az ellenőrzéseket, amelyeket csak ember végezhet el.
