# Cove SDK

Vezéreld az iPhone-odat vagy iPadedet néhány sornyi kóddal: egy emlékeztető minden reggel, egy gombos widget, vagy a szöveg kinyerése egy fotóból. A Cove SDK be van építve a Cove-ba. Semmit sem kell telepíteni, offline is működik, és ugyanúgy használható Pythonban, Node-ban és a terminálban is.

## Mit készíthetsz vele?

Mindegyik egy rövid recept a teljes, azonnal másolható szkripttel.

- **[Gombos widget](guides/water-widget.md)**: Számold a megivott pohár vizeket a Főképernyőről, a Cove megnyitása nélkül.
- **[A napod egyetlen értesítésben](guides/morning-agenda.md)**: A mai naptári eseményeid minden reggel.
- **[Szöveg egy fotóból](guides/photo-ocr.md)**: Válassz ki egy fotót, és másold ki belőle a szöveget.
- **[A vágólap tartalmának összegzése](guides/summarize-clipboard.md)**: Az Apple eszközön futó MI-je, ingyenesen és privát módon.
- **[Weboldal mentése](guides/save-web-page.md)**: Ments el bármilyen cikket tiszta Markdown formátumban.
- **[Safari és a Megosztási lap](guides/safari-and-share.md)**: Futtass felhasználói szkripteket a Safariban, és küldj oldalakat, szöveget vagy fotókat a Cove-ba.
- **[Futtatás a Parancsokból vagy Sirivel](guides/shortcuts.md)**: Adj át bemenetet, és kapj vissza eredményt.
- **[Hol vagyok, és milyen az idő](guides/location-weather.md)**: A címed, az előrejelzés és a közeli kávézók.
- **[Kész példák](examples.md)**: Már ott vannak az eszközödön. Nyiss meg egyet, és nyomd meg a Futtatás gombot.

## Az első szkripted

Ez kevesebb mint egy percig tart. Nyisd meg a Cove-ot, hozz létre egy új fájlt `hello.py` (vagy Node esetén `hello.mjs`) néven, és illeszd be ezt:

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

Nyomd meg a ▶ (Futtatás) gombot a szerkesztő jobb felső sarkában. Első alkalommal az iOS megkérdezi, hogy a Cove küldhet-e értesítéseket: koppints az Engedélyezés gombra. Megjelenik egy értesítés, és az eszközöd köszön neked.

Ennyi az egész egy SDK-hívás: egy név, például a `notify`, és néhány érték, például a cím. A [Kezdeti lépések](getting-started.md) egy lépéssel tovább megy, egy kérdéssel és egy válasszal.

## Mire képes?

- Értesítések, Főképernyő-widgetek, Élő tevékenységek és Spotlight-keresés.
- A naptáraid, emlékeztetőid és kontaktjaid, a helyzeted, térképek, ébresztők és időzítők, az időjárás és az Egészség adatok.
- Fotók és a kamera, szöveg és QR-kódok olvasása, beszéd és hallgatás, hang lejátszása és rögzítése.
- A vágólap, a Kulcskarika a jelszavakhoz és kulcsokhoz, a fájlválasztó és az iCloud Drive.
- Figyelmeztetések, listák, dátumválasztók, fájlelőnézetek és weboldalak a képernyőn.
- Parancsok és Siri, a szkriptjeidet futtató linkek, valamint az Apple eszközön futó MI-je és fordítója.

Minden az eszközödön fut. A Cove nem használ köztes szervert: a naptárad, a fotóid és a helyzeted soha nem hagyják el az iPhone-odat vagy iPadedet, hacsak a saját szkripted nem küldi el őket valahová.

## Gyakori kifejezések

- **Metódus**: egy művelet, amelyet az SDK el tud végezni, például a `pim.calendar.getEvents` (naptáresemények olvasása). Az utolsó pont előtti rész a csoportja: `pim` a személyes adatokhoz, `media` a fotókhoz és hanghoz, és így tovább.
- **Paraméter**: egy érték, amelyet átadsz egy metódusnak, például egy értesítés `title` (cím) paramétere.
- **Engedély**: az iOS egyszer megkérdez, mielőtt a Cove használhatná a naptáradat, a fotóidat, a helyzetedet vagy más privát adataidat. A válaszodat később módosíthatod a Beállítások › Appok › Cove menüpontban.
- **JSON**: egyszerű módja az adatok szövegként való leírásának, például `{"title": "Hi"}`. A terminál ezt használja a paraméterekhez és az eredményekhez.
- **Promise és await**: Node-ban egy hívás egy Promise-t ad vissza, ami azt jelenti, hogy „a válasz egy kicsit később érkezik”. Írj `await` kulcsszót a hívás elé, hogy megvárd.

## Merre tovább?

- [Kezdeti lépések](getting-started.md): az első szkriptjeid Pythonban, Node-ban és a terminálban, lépésről lépésre.
- [Példák](examples.md): a kész szkriptek, mit csinál mindegyik, és hogyan nyithatod meg őket.
- [Ha valami nem működik](troubleshooting.md): minden hiba érthető nyelven, és mit érdemes tenni.
- [Használat MI-asszisztensekkel](ai-assistants.md): hagyd, hogy a ChatGPT, a Claude, a Codex vagy a Cursor írjon helyetted Cove-szkripteket.
- [Alapfogalmak](concepts.md): hogyan működnek a hívások, az engedélyek, a háttérben való futás és a fájlok.
- [Áttérés a Scriptable-ről](from-scriptable.md): minden Scriptable API és az, hogy mit használj helyette a Cove-ban.
- [Áttérés a Pythonistáról](from-pythonista.md): a Pythonista moduljai a Cove-ban, mi működik és mi nem.
- [Az Apple Python-csomagja (apple_fm_sdk)](apple-foundation-models.md): az Apple hivatalos csomagja az eszközön futó modelljéhez, beépítve a Cove-ba: beszélgetések, streamelés és eszközök, ugyanazzal a kóddal, mint Macen.
- [Referencia](reference/index.md): minden metódus, Python, Node és terminál használattal és példával.

A dokumentáció Cove-ból való megnyitásához futtasd a **Cove SDK: Open Documentation** parancsot a Súgó menüből vagy a Parancspalettáról (a Cove összes parancsának kereshető listája; billentyűzeten ⇧⌘P). Ez megnyitja őket ezen a webhelyen a te nyelveden. Offline használathoz egy angol nyelvű másolat is be van építve a Cove-ba.
