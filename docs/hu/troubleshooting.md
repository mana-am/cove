# Ha valami nem működik

Keresd meg alább a látott üzenetet. Minden rész közérthetően elmagyarázza, mit jelent a hiba, és mit tehetsz ellene.

## Hibák áttekintése

Ha egy hívás nem sikerül, a szkripted egy rövid kóddal ellátott hibával áll le. A Python és a Node egy `CoveError` hibát jelez, a terminál pedig a `cove: <code>: <message>` üzenetet írja ki.

| Kód | Mit jelent | Mit tegyél |
| --- | --- | --- |
| `permission-denied` | Te (vagy a szkriptet használó személy) nemet mondtál egy engedélyre. | Kapcsold be a Beállítások › Appok › Cove menüpontban. [Részletek](#permission-denied) |
| `needs-foreground` | A metódus megjelenít valamit a képernyőn, de a Cove nincs nyitva. | Nyisd meg a Cove-ot, és futtasd ott. [Részletek](#needs-foreground) |
| `capability-unavailable` | Ez az eszköz vagy iOS-verzió nem képes rá. | Ellenőrizd a `cove methods` paranccsal. [Részletek](#capability-unavailable) |
| `timeout` | Túl sokáig tartott, ezért a Cove leállította. | Próbáld újra, vagy adj neki több időt. [Részletek](#timeout) |
| `invalid-input` | Egy megadott érték hiányzik, el van írva, vagy rossz típusú. | Vesd össze a metódus oldalával a referenciában. [Részletek](#invalid-input) |
| `busy` | Valami más használja éppen. | Várj egy pillanatot, és próbáld újra. |
| `cancelled` | A program leállította a hívást: Ctrl+C, vagy hamarabb véget ért. | Node-ban minden hívás előtt használj `await`-et. |
| `unknown-method` | Ebben a Cove-ban nincs ilyen metódus. | Ellenőrizd a helyesírást, vagy frissítsd a Cove-ot. |
| `native-error` | Az iOS problémát jelzett. | Olvasd el az üzenetet: leírja, mit mondott az iOS. |
| `needs-app` | A szkript a Cove-on kívül fut. | Futtasd a Cove-ban. [Részletek](#needs-app) |

A Mégse gombra koppintás egy párbeszédablakban vagy választóban nem hiba. A hívás Pythonban `None`, Node-ban `null` értéket ad vissza, ezért ellenőrizd ezt.

<a id="permission-denied"></a>

## `permission-denied`: nemet mondtál

Az iOS egyszer megkérdezi, mielőtt a Cove hozzáférhetne a személyes adataidhoz: a naptáraidhoz, emlékeztetőidhez, kontaktjaidhoz, fotóidhoz, helyzetedhez, kamerádhoz, mikrofonodhoz és hasonlókhoz. Ha a Ne engedélyezze lehetőségre koppintottál, minden későbbi hívás `permission-denied` hibával fog meghiúsulni, és az iOS nem kérdez rá újra.

A javításhoz nyisd meg a Beállítások appot, lépj az **Appok › Cove** menüpontra, és kapcsold be az engedélyt. Ezután futtasd újra a szkriptet.

> Az engedélyt csak akkor kéri a rendszer, amikor a Cove nyitva van a képernyőn. Futtass egy új szkriptet egyszer a Cove-ban, és válaszolj a kérdésekre, mielőtt widgetből vagy parancsból indítanád el.

<a id="terminal-approval"></a>

## A terminál megkérdezi: „Allow terminal programs to use …?”

A Cove termináljában bármilyen Linux program futhat, beleértve az általad telepített programokat is. Ezért amikor egy terminálprogram először olvas valamilyen személyes adatot a `cove call` segítségével – például a naptáradat –, a Cove egyszer megkérdez téged. A válaszodat az adott adattípusra vonatkozóan megjegyzi.

- A Cove-ban futó Python és Node szkriptek (`python3`, `node`, a Futtatás gomb) nem kérdeznek rá. Csak más terminálprogramok teszik ezt.
- Válaszaid megtekintése: `cove call app.terminalAccess.list`.
- Ha meggondoltad magad: a `cove call app.terminalAccess.reset` elfelejti az összes választ, így legközelebb újra megkérdez. A `cove call app.terminalAccess.reset '{"kind":"calendar"}'` csak egyet felejt el.

Ha nemet mondtál, a hívás `permission-denied` hibával hiúsul meg.

<a id="needs-foreground"></a>

## `needs-foreground`: a Cove nincs a képernyőn

Egyes metódusok megjelenítenek valamit: figyelmeztetéseket, listákat, választókat, a kamerát vagy a megosztási lapot. Mások más okból igénylik, hogy a Cove a képernyőn legyen, például az aktuális helyzeted lekéréséhez vagy a vágólap olvasásához. Ezek csak akkor működnek, ha a Cove nyitva van.

A widget gombjából, a widget frissítő szkriptjéből vagy egy olyan Parancsok-műveletből indított szkriptek, amelyek nem nyitják meg a Cove-ot, ablak nélkül futnak. Ott ezek a metódusok `needs-foreground` hibával állnak le.

- Futtasd inkább a szkriptet a Cove-ban, a ▶ gombbal vagy a terminálban.
- A Parancsok appban használd a **Parancs futtatása a Cove-ban** műveletet: ez először megnyitja a Cove-ot.
- Vagy ellenőrizd előre, és csinálj valami csendesebbet, például küldj értesítést. Az `app.capabilities.get` megmondja, mi működik éppen. Lásd: [Előtér és háttér](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: ez az eszköz nem képes rá

A metódus létezik, de ez az eszköz vagy ez az iOS-verzió nem tudja végrehajtani. Gyakori okok:

- Az eszközből hiányzik a hardver: egy iPad nem tud NFC-címkéket olvasni vagy haptikus mintákat lejátszani, a szimulátorban pedig nincs kamera.
- Az iOS túl régi: az eszközön futó AI (`ai.local`), a fordítás (`ai.translate`) és az ébresztők (`pim.alarm`) iOS 26 vagy újabb rendszert igényelnek.
- Egy beállítás ki van kapcsolva: az eszközön futó AI-hoz be kell kapcsolni az Apple Intelligence-t a Beállításokban.
- Nincs internet: az időjáráshoz és a térképekhez szükség van rá.

Írd be a `cove methods` parancsot a terminálba, hogy lásd az összes metódust, és hogy működnek-e ezen az eszközön éppen. Szkriptben az `app.capabilities.get` ugyanezt a listát adja vissza az indokkal együtt. A [példák](examples.md) egy rövid üzenettel átugorják a hiányzó funkciót, így átveheted, hogyan csinálják.

<a id="timeout"></a>

## `timeout`: túl sokáig tartott

Minden metódusnak van időkorlátja, így egy szkript sosem várakozik a végtelenségig. A figyelmeztetések és választók legfeljebb tíz percig várnak rád; a legtöbb más hívás 30 másodpercig. A referencia minden metódusnál feltünteti a saját korlátját.

- Próbáld újra: gyakran a lassú hálózat vagy egy leterhelt eszköz az oka.
- A weboldalak (`web.getHTML`, `web.evaluate`, `web.screenshot`), a `shortcuts.run` és az iCloud-letöltések elfogadnak egy `timeout` paramétert: adj meg nekik több másodpercet.

<a id="invalid-input"></a>

## `invalid-input`: egy érték hibás

Egy paraméter hiányzik, el van írva, vagy rossz típusú (szöveg van ott, ahová szám kellene). Először ezeket ellenőrizd:

- Nevek: a Python aláhúzást használ (`start_date`), a Node camelCase-t egy objektumon belül (`{ startDate }`), a terminál pedig ugyanazokat a neveket használja, mint a Node, JSON formátumban.
- A dátumok olyan szövegek, mint a `2026-12-15` vagy a `2026-12-15T09:30`.
- A terminálban tedd a JSON-t szimpla idézőjelek közé: `cove call ui.toast '{"text":"Hi"}'`.

A hibaüzenet megnevezi a paramétert. A [referenciában](reference/index.md) minden metódus oldala felsorolja a paramétereit.

## Nem jelennek meg az értesítések

- Lehet, hogy az értesítések ki vannak kapcsolva a Cove-hoz. Ellenőrizd a Beállítások › Appok › Cove › Értesítések menüpontot, vagy futtasd a `cove call extension.notification.getStatus` parancsot.
- Egy Fókusz, például a Ne zavarjanak vagy az Alvás, elrejtheti őket.
- A `delay` vagy `date` paraméterrel küldött értesítés később érkezik meg. Az `extension.notification.getPending` kilistázza a még várakozókat.
- Ha ugyanazzal az `id`-vel küldesz újra értesítést, az felülírja a korábbit, ahelyett hogy újat adna hozzá.

<a id="files"></a>

## Hol vannak a fájljaim?

Az SDK által készített fájlok – például a kiválasztott fotók, szkennelések, hangfelvételek és weboldal-képernyőképek – a terminál saját mappájában lévő `Cove SDK` nevű mappába kerülnek: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` és így tovább. A metódusok minden fájl teljes elérési útját visszaadják, és ez az útvonal működik Pythonban, Node-ban és a terminálban is.

A Fájlok app nem mutatja ezt a mappát. Ha meg szeretnél tartani egy fájlt, helyezd át a Cove mappájába vagy egy projektbe, vagy engedd, hogy a felhasználó elmentse a `data.fileExport.save` segítségével. Töröld a fájlokat, amelyekre már nincs szükséged.

Amikor egy metódusnak fájlútvonalat adsz meg, a teljes útvonal a legbiztonságosabb. A relatív útvonalakat a [Fájlok és útvonalak](concepts.md#files-and-paths) rész magyarázza el.

<a id="needs-app"></a>

## `needs-app`, vagy „No module named cove”

A `cove` modul csak a Cove-on belül működik iPhone-on és iPaden.

- Számítógépen nem tud működni: nincs eszköz, amivel beszélhetne. Írd meg a szkriptet a számítógépen, majd futtasd a Cove-ban.
- Ne használd a `pip install cove` vagy `npm install cove` parancsokat. Azok mások azonos nevű csomagjai. A Cove saját modulja már eleve ott van.
- A Cove termináljában a Linuxos `node-linux` nem rendelkezik vele (a `python3-linux` igen). Használd a Cove `python3` vagy `node` parancsát, vagy a `cove call`-t bármely más Linux programból.

## Még mindig elakadtál?

- Futtasd a `cove methods` és `cove call app.capabilities.get` parancsokat, és nézd meg, mit mondanak a metódusról.
- Próbáld ki a megfelelő [példát](examples.md). Ha működik, hasonlítsd össze a saját szkripteddel.
- Kérdezz minket: [Támogatás](https://coveide.app/support/).
