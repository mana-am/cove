# Kui midagi läheb valesti

Leia allpool nähtud teade. Iga osa selgitab lihtsas keeles, mida see tähendab ja mida sellega peale hakata.

## Vead lühidalt

Kui kutse ei õnnestu, peatub skript veaga, millel on lühike kood. Python ja Node näitavad viga `CoveError` ning terminal prindib `cove: <code>: <message>`.

| Kood | Mida see tähendab | Mida teha |
| --- | --- | --- |
| `permission-denied` | Sina (või skripti kasutaja) keelasid loa. | Lülita see sisse menüüs Seaded › Rakendused › Cove. [Lisateave](#permission-denied) |
| `needs-foreground` | Meetod kuvab midagi ekraanil, kuid Cove pole avatud. | Ava Cove ja käivita see seal. [Lisateave](#needs-foreground) |
| `capability-unavailable` | See seade või iOS-i versioon ei saa sellega hakkama. | Kontrolli käsuga `cove methods`. [Lisateave](#capability-unavailable) |
| `timeout` | See võttis liiga kaua aega, nii et Cove peatas selle. | Proovi uuesti või anna sellele rohkem aega. [Lisateave](#timeout) |
| `invalid-input` | Sinu antud väärtus puudub, on valesti kirjutatud või valet tüüpi. | Võrdle meetodi lehega viites. [Lisateave](#invalid-input) |
| `busy` | Midagi muud kasutab seda praegu. | Oota hetk ja proovi uuesti. |
| `cancelled` | Programm peatas kutse: Ctrl+C või see lõppes enne. | Kasuta Node'is iga kutse ees `await`. |
| `unknown-method` | Selles Cove'i versioonis seda meetodit pole. | Kontrolli õigekirja või uuenda Cove'i. |
| `native-error` | iOS teatas probleemist. | Loe teadet: seal on kirjas, mida iOS ütles. |
| `needs-app` | Skript töötab väljaspool Cove'i. | Käivita see Cove'is. [Lisateave](#needs-app) |

Dialoogis või valijas nupu Tühista puudutamine ei ole viga. Kutse tagastab Pythonis `None` ja Node'is `null`, seega kontrolli seda.

<a id="permission-denied"></a>

## `permission-denied`: sa keelasid selle

iOS küsib ühe korra enne, kui Cove saab kasutada privaatseid andmeid: sinu kalendreid, meeldetuletusi, kontakte, fotosid, asukohta, kaamerat, mikrofoni ja nii edasi. Kui puudutasid valikut Ära luba, nurjub iga järgmine kutse veaga `permission-denied` ja iOS ei küsi enam uuesti.

Selle parandamiseks ava rakendus Seaded, mine jaotisse **Rakendused › Cove** ja lülita luba sisse. Seejärel käivita skript uuesti.

> Luba küsitakse ainult siis, kui Cove on ekraanil avatud. Käivita uus skript üks kord Cove'is ja vasta küsimustele enne, kui käivitad selle vidinast või otseteest.

<a id="terminal-approval"></a>

## Terminal küsib "Allow terminal programs to use …?"

Cove'i terminalis saab käivitada mis tahes Linux-i programmi, sealhulgas sinu installitud programme. Seetõttu küsib Cove sinult ühe korra, kui terminaliprogramm loeb käsuga `cove call` esimest korda üht tüüpi privaatseid andmeid, näiteks sinu kalendrit. Sinu vastus salvestatakse selle andmetüübi jaoks.

- Python-i ja Node'i skriptid Cove'is (`python3`, `node`, nupp Käivita) ei küsi. Küsivad ainult teised terminaliprogrammid.
- Vaata oma vastuseid: `cove call app.terminalAccess.list`.
- Muuda meelt: `cove call app.terminalAccess.reset` unustab kõik vastused, nii et järgmisel korral küsitakse uuesti. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` unustab ainult ühe.

Kui vastasid eitavalt, nurjub kutse veaga `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove pole ekraanil

Mõned meetodid kuvavad midagi: hoiatusi, loendeid, valijaid, kaamerat, jagamislehte. Mõned vajavad Cove'i ekraanil muudel põhjustel, näiteks sinu praeguse asukoha jaoks või lõikelaua lugemiseks. Need töötavad ainult siis, kui Cove on avatud.

Vidina nupust, vidina värskendusskriptist või rakenduse Otseteed toimingust, mis Cove'i ei ava, käivitatud skriptid töötavad ilma aknata. Seal nurjuvad need meetodid veaga `needs-foreground`.

- Käivita skript hoopis Cove'is, nupuga ▶ või terminalis.
- Kasuta rakenduses Otseteed toimingut **Run Command in Cove**: see avab esmalt Cove'i.
- Või kontrolli esmalt ja tee midagi vaiksemat, näiteks teavitus. `app.capabilities.get` ütleb sulle, mis praegu töötab. Vaata [Esiplaan ja taust](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: see seade ei saa sellega hakkama

Meetod on olemas, kuid see seade või see iOS-i versioon ei saa seda teha. Levinud põhjused:

- Seadmel puudub riistvara: iPad ei saa lugeda NFC-silte ega esitada haptilisi mustreid ning simulaatoril pole kaamerat.
- iOS on liiga vana: seadmesisene AI (`ai.local`), tõlkimine (`ai.translate`) ja äratused (`pim.alarm`) vajavad versiooni iOS 26 või uuemat.
- Seade on välja lülitatud: seadmesisene AI vajab, et Apple Intelligence oleks seadetes sisse lülitatud.
- Internetti pole: ilm ja kaardid vajavad seda.

Sisesta terminalis `cove methods`, et näha kõiki meetodeid ja seda, kas need selles seadmes praegu töötavad. Skriptis annab `app.capabilities.get` sama loendi koos põhjusega. [Näited](examples.md) jätavad puuduva funktsiooni lühikese teatega vahele, nii et saad nende eeskuju kopeerida.

<a id="timeout"></a>

## `timeout`: see võttis liiga kaua aega

Igal meetodil on ajapiirang, nii et skript ei jää kunagi igaveseks ootama. Hoiatused ja valijad ootavad sind kuni kümme minutit; enamik teisi kutseid 30 sekundit. Iga meetodi leht viites ütleb selle piirangu.

- Proovi uuesti: põhjuseks on sageli aeglane võrk või hõivatud seade.
- Veebilehed (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` ja iCloud-i allalaadimised võtavad parameetri `timeout`: anna neile rohkem sekundeid.

<a id="invalid-input"></a>

## `invalid-input`: väärtus on vale

Parameeter puudub, on valesti kirjutatud või valet tüüpi (tekst seal, kus peaks olema arv). Kontrolli esmalt neid:

- Nimed: Python kasutab allkriipse (`start_date`), Node kasutab ühes objektis camelCase'i (`{ startDate }`) ja terminal kasutab samu nimesid nagu Node, JSON-is.
- Kuupäevad on tekst, näiteks `2026-12-15` või `2026-12-15T09:30`.
- Pane terminalis JSON ülakomadesse: `cove call ui.toast '{"text":"Hi"}'`.

Veateade nimetab parameetri. Iga meetodi leht [viites](reference/index.md) loetleb selle parameetrid.

## Teavitusi ei kuvata

- Teavitused võivad olla Cove'i jaoks välja lülitatud. Kontrolli menüüd Seaded › Rakendused › Cove › Teavitused või käivita `cove call extension.notification.getStatus`.
- Keskendumine, näiteks Mitte segada või Uni, võib need peita.
- Parameetriga `delay` või `date` teavitus saabub hiljem. `extension.notification.getPending` loetleb need, mis veel ootavad.
- Uuesti saatmine sama `id`-ga asendab varasema teavituse uue lisamise asemel.

<a id="files"></a>

## Kus mu failid on?

Failid, mille SDK sinu jaoks loob, näiteks valitud fotod, skannid, salvestised ja veebilehtede kuvatõmmised, lähevad terminali kodukaustas olevasse kausta `Cove SDK`: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` ja nii edasi. Meetodid tagastavad iga faili täistee ning see tee töötab Pythonis, Node'is ja terminalis.

Rakendus Failid seda kausta ei kuva. Faili alles hoidmiseks teisalda see Cove'i kausta või projekti või lase kasutajal see salvestada meetodiga `data.fileExport.save`. Kustuta failid, mida sa enam ei vaja.

Kui annad meetodile failitee, on täistee kõige kindlam. Suhtelisi teid selgitatakse jaotises [Failid ja teed](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app` või "No module named cove"

Moodul `cove` töötab ainult Cove'i sees iPhone'is ja iPadis.

- Arvutis see töötada ei saa: pole seadet, millega suhelda. Kirjuta skript arvutis ja käivita see seejärel Cove'is.
- Ära tee `pip install cove` ega `npm install cove`. Need on teiste inimeste samanimelised paketid. Cove'i enda moodul on juba olemas.
- Cove'i terminalis pole seda Linux-i programmil `node-linux` (`python3-linux` omab seda). Kasuta Cove'i programmi `python3` või `node` või käsku `cove call` mis tahes muust Linux-i programmist.

## Kas oled ikka ummikus?

- Käivita `cove methods` ja `cove call app.capabilities.get` ning vaata, mida need meetodi kohta ütlevad.
- Proovi vastavat [näidet](examples.md). Kui see töötab, võrdle seda oma skriptiga.
- Küsi meilt: [Tugi](https://coveide.app/support/).
