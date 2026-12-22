# Cove SDK

Egin gauzak zure iPhone edo iPad-arekin kode-lerro gutxi batzuekin: goizero abisu bat, botoi bat duen widget bat, argazki bateko testua. Cove SDK Cove-n bertan dator integratuta. Ez duzu ezer instalatu behar, lineaz kanpo funtzionatzen du, eta berdina da Python, Node eta terminalean.

## Zer sor dezakezu

Horietako bakoitza errezeta labur bat da, script osoarekin, kopiatzeko prest.

- **[Botoi bat duen widget bat](guides/water-widget.md)**: zenbatu ur-edalontziak Hasierako pantailatik, Cove ireki gabe.
- **[Zure eguna jakinarazpen bakar batean](guides/morning-agenda.md)**: gaurko gertaerak zure egutegitik, goizero.
- **[Argazki bateko testua](guides/photo-ocr.md)**: aukeratu argazki bat eta kopiatu bertako testua.
- **[Laburbildu kopiatutakoa](guides/summarize-clipboard.md)**: Apple-ren gailuko adimen artifiziala, doakoa eta pribatua.
- **[Gorde webgune bat](guides/save-web-page.md)**: gorde edozein artikulu Markdown garbian.
- **[Safari eta Partekatzeko orria](guides/safari-and-share.md)**: exekutatu erabiltzaile-scriptak Safari-n eta bidali orriak, testua edo argazkiak Cove-ra.
- **[Exekutatu Lasterbideetatik edo Siri-tik](guides/shortcuts.md)**: pasatu sarrera bat eta jaso emaitza bueltan.
- **[Non nago, eta eguraldia](guides/location-weather.md)**: zure helbidea, iragarpena eta inguruko kafetegiak.
- **[Prest dauden adibideak](examples.md)**: dagoeneko zure gailuan daude. Ireki bat eta sakatu Exekutatu.

## Zure lehen scripta

Minutu bat baino gutxiago behar da. Ireki Cove, sortu `hello.py` izeneko fitxategi berri bat (edo `hello.mjs` Node-rako), eta itsatsi hau:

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

Sakatu ▶ (Exekutatu) editorearen goiko eskuinaldean. Lehenengo aldian, iOS-ek galdetuko dizu ea Cove-k jakinarazpenak bidal ditzakeen: sakatu Baimendu. Jakinarazpen bat agertuko da, eta zure gailuak agur esango dizu.

Hori da SDK dei bat: izen bat, hala nola `notify`, eta balio batzuk, hala nola izenburua. [Hasteko gida](getting-started.md) urrats bat harago doa, galdera eta erantzun batekin.

## Zer egin dezake

- Jakinarazpenak, Hasierako pantailako widgetak, Zuzeneko jarduerak eta Spotlight bilaketa.
- Zure egutegiak, abisuak eta kontaktuak, zure kokapena, mapak, alarmak eta tenporizadoreak, eguraldia eta Osasuna.
- Argazkiak eta kamera, testua eta QR kodeak irakurtzea, hitz egitea eta entzutea, soinua erreproduzitzea eta grabatzea.
- Arbela, Giltzatakoa pasahitzetarako eta gakoetarako, fitxategi-hautatzailea eta iCloud Drive.
- Alertak, zerrendak, data-hautatzaileak, fitxategien aurrebistak eta webguneak, pantailan.
- Lasterbideak eta Siri, zure scriptak exekutatzen dituzten estekak, eta Apple-ren gailuko adimen artifiziala eta itzulpena.

Dena zure gailuan exekutatzen da. Cove-k ez du zerbitzaririk tartean: zure egutegia, argazkiak eta kokapena ez dira inoiz zure iPhone edo iPad-etik ateratzen, zure scriptak berak norabait bidaltzen ez baditu behintzat.

## Ikusiko dituzun hitzak

- **Metodoa**: SDK-k egin dezakeen gauza bat, hala nola `pim.calendar.getEvents` (egutegiko gertaerak irakurri). Azken puntuaren aurreko zatia bere taldea da: `pim` datu pertsonaletarako, `media` argazki eta soinurako, eta abar.
- **Parametroa**: metodo bati ematen diozun balio bat, hala nola jakinarazpen baten `title`.
- **Baimena**: iOS-ek behin galdetzen dizu Cove-k zure egutegia, argazkiak, kokapena eta bestelako datu pribatuak erabili aurretik. Geroago alda dezakezu erantzuna hemen: Ezarpenak › Aplikazioak › Cove.
- **JSON**: datuak testu gisa idazteko modu sinple bat, hala nola `{"title": "Hi"}`. Terminalak parametroetarako eta emaitzetarako erabiltzen du.
- **Promise eta await**: Node-n, dei batek Promise bat itzultzen du, eta horrek esan nahi du "erantzuna geroago iritsiko dela". Idatzi `await` deiaren aurrean hari itxaroteko.

## Nora joan jarraian

- [Hasteko gida](getting-started.md): zure lehen scriptak Python, Node eta terminalean, urratsez urrats.
- [Adibideak](examples.md): prest dauden scriptak, bakoitzak zer egiten duen eta nola ireki.
- [Zerbait gaizki doanean](troubleshooting.md): errore guztiak hitz arruntetan, eta zer egin.
- [Erabili AA laguntzaileekin](ai-assistants.md): utzi ChatGPT, Claude, Codex edo Cursor-i zuretzako Cove scriptak idazten.
- [Kontzeptuak](concepts.md): nola funtzionatzen duten deiek, baimenek, atzeko planoak eta fitxategiek.
- [Scriptable-tik bazatoz](from-scriptable.md): Scriptable-ren API guztiak eta zer erabili horien ordez Cove-n.
- [Pythonista-tik bazatoz](from-pythonista.md): Pythonista-ren moduluak Cove-n, zerk funtzionatzen duen eta zerk ez.
- [Apple-ren Python paketea (apple_fm_sdk)](apple-foundation-models.md): Apple-ren pakete ofiziala bere gailuko eredurako, Cove-n integratuta: elkarrizketak, streaming-a eta tresnak, Mac batean bezalako kode berarekin.
- [Erreferentzia](reference/index.md): metodo guztiak, Python, Node eta terminaleko erabilerarekin eta adibide batekin.

Dokumentazio hau Cove-tik irekitzeko, exekutatu **Cove SDK: Open Documentation** Laguntza menutik, edo Komando Paletatik (Cove-ren komando guztien zerrenda bilagarria; ⇧⌘P teklatuan). Webgune honetan irekiko ditu zure hizkuntzan. Ingelesezko kopia bat dago Cove-n integratuta lineaz kanpo zaudenerako.
