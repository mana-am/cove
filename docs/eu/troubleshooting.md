# Zerbait gaizki doanean

Bilatu ikusi duzun mezua behean. Atal bakoitzak hitz argitan azaltzen du zer esan nahi duen eta zer egin behar duzun.

## Erroreak begirada batean

Dei batek huts egiten duenean, zure scripta kode labur bat duen errore batekin gelditzen da. Python-ek eta Node-k `CoveError` bat erakusten dute, eta terminalak `cove: <code>: <message>` inprimatzen du.

| Kodea | Zer esan nahi duen | Zer egin |
| --- | --- | --- |
| `permission-denied` | Zuk (edo scripta erabiltzen duen pertsonak) ezezkoa eman diozu baimen bati. | Aktibatu Ezarpenak › Aplikazioak › Cove atalean. [Gehiago](#permission-denied) |
| `needs-foreground` | Metodoak zerbait erakusten du pantailan, baina Cove ez dago irekita. | Ireki Cove eta exekutatu bertan. [Gehiago](#needs-foreground) |
| `capability-unavailable` | Gailu honek edo iOS bertsio honek ezin du egin. | Egiaztatu `cove methods` komandoarekin. [Gehiago](#capability-unavailable) |
| `timeout` | Denbora gehiegi behar izan du, eta Cove-k gelditu egin du. | Saiatu berriro, edo eman denbora gehiago. [Gehiago](#timeout) |
| `invalid-input` | Emandako balio bat falta da, gaizki idatzita dago edo mota okerra da. | Konparatu erreferentziako metodoaren orriarekin. [Gehiago](#invalid-input) |
| `busy` | Beste zerbait ari da erabiltzen une honetan. | Itxaron une bat eta saiatu berriro. |
| `cancelled` | Programak deia gelditu du: Ctrl+C, edo lehenago amaitu da. | Node-n, erabili `await` dei bakoitzean. |
| `unknown-method` | Cove honek ez du metodo hori. | Egiaztatu ortografia, edo eguneratu Cove. |
| `native-error` | iOS-ek arazo baten berri eman du. | Irakurri mezua: iOS-ek esandakoa azaltzen du. |
| `needs-app` | Scripta Cove-tik kanpo exekutatzen ari da. | Exekutatu Cove barruan. [Gehiago](#needs-app) |

Elkarrizketa-koadro edo hautatzaile batean Utzi sakatzea ez da errorea. Deiak `None` itzultzen du Python-en eta `null` Node-n, beraz, egiaztatu hori.

<a id="permission-denied"></a>

## `permission-denied`: ezezkoa eman duzu

iOS-ek behin galdetzen du Cove-k datu pribatuak erabili aurretik: zure egutegiak, abisuak, kontaktuak, argazkiak, kokapena, kamera, mikrofonoa eta abar. Ez baimendu sakatu baduzu, ondorengo dei guztiek `permission-denied` errorearekin huts egiten dute, eta iOS-ek ez du berriro galdetzen.

Konpontzeko, ireki Ezarpenak aplikazioa, joan **Aplikazioak › Cove** atalera, eta aktibatu baimena. Ondoren, exekutatu scripta berriro.

> Baimena Cove pantailan irekita dagoenean bakarrik eskatzen da. Exekutatu script berri bat behin Cove barruan eta erantzun galderei widget edo lasterbide batetik abiarazi aurretik.

<a id="terminal-approval"></a>

## Terminalak galdetzen du: "Allow terminal programs to use …?"

Edozein Linux programa exekuta daiteke Cove-ren terminalean, zuk instalatutako programak barne. Horregatik, terminaleko programa batek `cove call` bidez datu pribatu mota bat lehen aldiz irakurtzen duenean, hala nola zure egutegia, Cove-k behin galdetzen dizu. Zure erantzuna datu mota horretarako gordetzen da.

- Cove barruko Python eta Node scriptek (`python3`, `node`, Exekutatu botoia) ez dute galdetzen. Terminaleko beste programek bakarrik egiten dute.
- Ikusi zure erantzunak: `cove call app.terminalAccess.list`.
- Iritziz aldatu: `cove call app.terminalAccess.reset` komandoak erantzun guztiak ahazten ditu, hurrengoan berriro galdetzeko. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` komandoak bakarra ahazten du.

Ezezkoa eman baduzu, deiak `permission-denied` errorearekin huts egiten du.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove ez dago pantailan

Metodo batzuek zerbait erakusten dute: alertak, zerrendak, hautatzaileak, kamera, partekatzeko orria. Beste batzuek Cove pantailan egotea behar dute beste arrazoi batzuengatik, hala nola zure uneko kokapena lortzeko edo arbela irakurtzeko. Cove irekita dagoenean bakarrik funtzionatzen dute.

Widget botoi batetik, widget baten freskatze-script batetik edo Cove irekitzen ez duen Lasterbideak ekintza batetik abiarazitako scriptak leihorik gabe exekutatzen dira. Horietan metodo hauek `needs-foreground` errorearekin huts egiten dute.

- Exekutatu scripta Cove barruan, ▶ botoiarekin edo terminalean.
- Lasterbideak aplikazioan, erabili **Run Command in Cove**: horrek Cove irekitzen du lehenik.
- Edo egiaztatu lehenik eta egin zerbait isilagoa, hala nola jakinarazpen bat. `app.capabilities.get` metodoak une honetan zerk funtzionatzen duen esaten dizu. Ikusi [Aurreko planoa eta atzeko planoa](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: gailu honek ezin du egin

Metodoa badago, baina gailu honek edo iOS bertsio honek ezin du egin. Arrazoi ohikoenak:

- Gailuak ez du hardwarea: iPad batek ezin ditu NFC etiketak irakurri edo eredu haptikoak erreproduzitu, eta simulagailuak ez du kamerarik.
- iOS zaharregia da: gailuko AAk (`ai.local`), itzulpenak (`ai.translate`) eta alarmek (`pim.alarm`) iOS 26 edo berriagoa behar dute.
- Ezarpen bat desaktibatuta dago: gailuko AAk Apple Intelligence aktibatuta egotea behar du Ezarpenak atalean.
- Ez dago internetik: eguraldiak eta mapek behar dute.

Idatzi `cove methods` terminalean metodo guztiak eta gailu honetan une honetan funtzionatzen duten ikusteko. Script batean, `app.capabilities.get` metodoak zerrenda bera ematen du, arrazoiarekin batera. [Adibideek](examples.md) falta den funtzio bat mezu labur batekin saltatzen dute, nola egiten duten kopiatu ahal izateko.

<a id="timeout"></a>

## `timeout`: denbora gehiegi behar izan du

Metodo bakoitzak denbora-muga bat du, script bat inoiz betiko zain gera ez dadin. Alertek eta hautatzaileek hamar minutu arte itxaroten dute; beste dei gehienek 30 segundo. Erreferentziako metodo bakoitzaren orriak bere muga zehazten du.

- Saiatu berriro: sare motel bat edo gailu lanpetu bat izaten da arrazoia askotan.
- Web orriek (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` metodoak eta iCloud deskargek `timeout` parametroa onartzen dute: eman segundo gehiago.

<a id="invalid-input"></a>

## `invalid-input`: balio bat okerra da

Parametro bat falta da, gaizki idatzita dago edo mota okerra da (zenbaki bat behar den lekuan testua). Egiaztatu hauek lehenik:

- Izenak: Python-ek azpiko marrak erabiltzen ditu (`start_date`), Node-k camelCase objektu bakarrean (`{ startDate }`), eta terminalak Node-ren izen berdinak erabiltzen ditu, JSON formatuan.
- Datak testu gisa idazten dira, adibidez `2026-12-15` edo `2026-12-15T09:30`.
- Terminalean, jarri JSONa komatxo bakunen artean: `cove call ui.toast '{"text":"Hi"}'`.

Errore-mezuak parametroa izendatzen du. [Erreferentziako](reference/index.md) metodo bakoitzaren orriak bere parametroak zerrendatzen ditu.

## Jakinarazpenak ez dira agertzen

- Baliteke jakinarazpenak desaktibatuta egotea Cove-rentzat. Egiaztatu Ezarpenak › Aplikazioak › Cove › Jakinarazpenak, edo exekutatu `cove call extension.notification.getStatus`.
- Fokatze batek, hala nola Ez molestatu edo Loa, ezkutatu egin ditzake.
- `delay` edo `date` duen jakinarazpen bat geroago iristen da. `extension.notification.getPending` metodoak zain daudenak zerrendatzen ditu.
- `id` berdinarekin berriro bidaltzeak aurrekoa ordezkatzen du, beste bat gehitu beharrean.

<a id="files"></a>

## Non daude nire fitxategiak?

SDK-ak zuretzat sortzen dituen fitxategiak, hala nola hautatutako argazkiak, eskaneatzeak, grabazioak eta web orrien pantaila-argazkiak, terminalaren hasierako karpetako `Cove SDK` izeneko karpeta batera doaz: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` eta abar. Metodoek fitxategi bakoitzaren bide osoa itzultzen dute, eta bide horrek Python-en, Node-n eta terminalean funtzionatzen du.

Fitxategiak aplikazioak ez du karpeta hau erakusten. Fitxategi bat gordetzeko, eraman Cove-ren karpetara edo proiektu batera, edo utzi erabiltzaileari `data.fileExport.save` bidez gordetzen. Ezabatu jada behar ez dituzun fitxategiak.

Metodo bati fitxategi-bide bat ematen diozunean, bide osoa da seguruena. Bide erlatiboak [Fitxategiak eta bideak](concepts.md#files-and-paths) atalean azaltzen dira.

<a id="needs-app"></a>

## `needs-app`, edo "No module named cove"

`cove` moduluak iPhone eta iPad-eko Cove barruan bakarrik funtzionatzen du.

- Ordenagailu batean ezin du funtzionatu: ez dago komunikatzeko gailurik. Idatzi scripta ordenagailuan, eta gero exekutatu Cove barruan.
- Ez exekutatu `pip install cove` edo `npm install cove`. Horiek izen bereko beste pertsona batzuen paketeak dira. Cove-ren modulua dagoeneko hor dago.
- Cove-ren terminalean, Linux-eko `node-linux`-ek ez du modulua (`python3-linux`-ek bai). Erabili Cove-ren `python3` edo `node`, edo `cove call` beste edozein Linux programatik.

## Oraindik trabatuta?

- Exekutatu `cove methods` eta `cove call app.capabilities.get` eta begiratu metodoari buruz zer dioten.
- Probatu dagokion [adibidea](examples.md). Funtzionatzen badu, konparatu zure scriptarekin.
- Galdetu iezaguzu: [Laguntza](https://coveide.app/support/).
