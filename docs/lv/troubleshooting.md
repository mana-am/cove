# Kad kaut kas noiet greizi

Atrodiet tālāk redzēto ziņojumu. Katrā sadaļā vienkāršiem vārdiem ir izskaidrots, ko tas nozīmē un ko darīt tālāk.

## Kļūdu pārskats

Kad izsaukums neizdodas, jūsu skripts apstājas ar kļūdu, kurai ir īss kods. Python un Node parāda `CoveError`, bet terminālis izdrukā `cove: <code>: <message>`.

| Kods | Ko tas nozīmē | Ko darīt |
| --- | --- | --- |
| `permission-denied` | Jūs (vai persona, kas lieto skriptu) atteicāt atļauju. | Ieslēdziet to sadaļā Iestatījumi › Lietotnes › Cove. [Vairāk](#permission-denied) |
| `needs-foreground` | Metode kaut ko parāda ekrānā, bet Cove nav atvērts. | Atveriet Cove un palaidiet to tur. [Vairāk](#needs-foreground) |
| `capability-unavailable` | Šī ierīce vai iOS versija to nevar izdarīt. | Pārbaudiet ar `cove methods`. [Vairāk](#capability-unavailable) |
| `timeout` | Tas aizņēma pārāk daudz laika, tāpēc Cove to apturēja. | Mēģiniet vēlreiz vai dodiet vairāk laika. [Vairāk](#timeout) |
| `invalid-input` | Norādītā vērtība trūkst, ir uzrakstīta nepareizi vai ir nepareiza veida. | Salīdziniet ar metodes lapu uzziņā. [Vairāk](#invalid-input) |
| `busy` | Kaut kas cits to pašlaik izmanto. | Uzgaidiet brīdi un mēģiniet vēlreiz. |
| `cancelled` | Programma apturēja izsaukumu: Ctrl+C, vai tā beidzās pirmā. | Node vidē izmantojiet `await` katram izsaukumam. |
| `unknown-method` | Šajā Cove versijā šādas metodes nav. | Pārbaudiet pareizrakstību vai atjauniniet Cove. |
| `native-error` | iOS ziņoja par problēmu. | Izlasiet ziņojumu: tajā ir teikts, ko paziņoja iOS. |
| `needs-app` | Skripts darbojas ārpus Cove. | Palaidiet to lietotnē Cove. [Vairāk](#needs-app) |

Pogas Atcelt pieskaršanās dialoglodziņā vai atlasītājā nav kļūda. Izsaukums atgriež `None` Python vidē un `null` Node vidē, tāpēc pārbaudiet to.

<a id="permission-denied"></a>

## `permission-denied`: jūs atteicāt atļauju

iOS jautā vienu reizi, pirms Cove drīkst izmantot privātus datus: jūsu kalendārus, atgādinājumus, kontaktus, fotoattēlus, atrašanās vietu, kameru, mikrofonu un tā tālāk. Ja pieskārāties Neatļaut, katrs nākamais izsaukums neizdodas ar `permission-denied`, un iOS vairs nejautā.

Lai to labotu, atveriet lietotni Iestatījumi, dodieties uz **Lietotnes › Cove** un ieslēdziet atļauju. Pēc tam palaidiet skriptu vēlreiz.

> Atļauja tiek prasīta tikai tad, kad Cove ir atvērts ekrānā. Palaidiet jaunu skriptu vienu reizi lietotnē Cove un atbildiet uz jautājumiem, pirms palaižat to no logrīka vai saīsnes.

<a id="terminal-approval"></a>

## Terminālis jautā "Allow terminal programs to use …?"

Cove terminālī var darboties jebkura Linux programma, ieskaitot jūsu instalētās programmas. Tāpēc pirmajā reizē, kad termināļa programma nolasa kāda veida privātos datus ar `cove call`, piemēram, jūsu kalendāru, Cove jums pajautā vienu reizi. Jūsu atbilde tiek saglabāta šim datu veidam.

- Python un Node skripti lietotnē Cove (`python3`, `node`, poga Palaist) nejautā. To dara tikai citas termināļa programmas.
- Skatiet savas atbildes: `cove call app.terminalAccess.list`.
- Pārdomājāt: `cove call app.terminalAccess.reset` aizmirst visas atbildes, tāpēc nākamreiz jums pajautās vēlreiz. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` aizmirst tikai vienu.

Ja atbildējāt ar nē, izsaukums neizdodas ar `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove nav ekrānā

Dažas metodes kaut ko parāda: brīdinājumus, sarakstus, atlasītājus, kameru, kopīgošanas lapu. Citām Cove ir nepieciešams ekrānā citu iemeslu dēļ, piemēram, lai iegūtu jūsu pašreizējo atrašanās vietu vai nolasītu starpliktuvi. Tās darbojas tikai tad, kad Cove ir atvērts.

Skripti, kas palaisti no logrīka pogas, logrīka atsvaidzināšanas skripta vai Saīsņu darbības, kas neatver Cove, darbojas bez loga. Tur šīs metodes neizdodas ar `needs-foreground`.

- Tā vietā palaidiet skriptu lietotnē Cove ar ▶ vai terminālī.
- Lietotnē Saīsnes izmantojiet **Run Command in Cove**: tā vispirms atver Cove.
- Vai vispirms pārbaudiet un dariet kaut ko klusāku, piemēram, nosūtiet paziņojumu. `app.capabilities.get` pasaka, kas pašlaik darbojas. Skatiet [Priekšplāns un fons](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: šī ierīce to nevar izdarīt

Metode pastāv, bet šī ierīce vai šī iOS versija to nevar izdarīt. Biežākie iemesli:

- Ierīcei trūkst aparatūras: iPad nevar nolasīt NFC tagus vai atskaņot haptiskos rakstus, un simulatoram nav kameras.
- iOS ir pārāk vecs: ierīcē esošajam mākslīgajam intelektam (`ai.local`), tulkošanai (`ai.translate`) un modinātājiem (`pim.alarm`) ir nepieciešama iOS 26 vai jaunāka versija.
- Iestatījums ir izslēgts: ierīcē esošajam mākslīgajam intelektam iestatījumos ir jābūt ieslēgtam Apple Intelligence.
- Nav interneta: laikapstākļiem un kartēm tas ir nepieciešams.

Ierakstiet `cove methods` terminālī, lai redzētu katru metodi un to, vai tā pašlaik darbojas šajā ierīcē. Skriptā `app.capabilities.get` sniedz to pašu sarakstu ar iemeslu. [Piemēri](examples.md) izlaiž trūkstošo funkciju ar īsu ziņojumu, tāpēc varat nokopēt, kā tie to dara.

<a id="timeout"></a>

## `timeout`: tas aizņēma pārāk daudz laika

Katrai metodei ir laika limits, lai skripts nekad negaidītu mūžīgi. Brīdinājumi un atlasītāji gaida uz jums līdz desmit minūtēm; vairums citu izsaukumu — 30 sekundes. Katras metodes lapā uzziņā ir norādīts tās limits.

- Mēģiniet vēlreiz: iemesls bieži ir lēns tīkls vai aizņemta ierīce.
- Tīmekļa lapām (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` un iCloud lejupielādēm var norādīt parametru `timeout`: dodiet tām vairāk sekunžu.

<a id="invalid-input"></a>

## `invalid-input`: vērtība ir nepareiza

Parametrs trūkst, ir uzrakstīts nepareizi vai ir nepareiza veida (teksts tur, kur jābūt skaitlim). Vispirms pārbaudiet šo:

- Nosaukumi: Python izmanto pasvītras (`start_date`), Node izmanto camelCase vienā objektā (`{ startDate }`), bet terminālis izmanto tos pašus nosaukumus kā Node, JSON formātā.
- Datumi ir teksts, piemēram, `2026-12-15` vai `2026-12-15T09:30`.
- Terminālī lieciet JSON vienpēdiņās: `cove call ui.toast '{"text":"Hi"}'`.

Kļūdas ziņojumā ir nosaukts parametrs. Katras metodes lapā [uzziņā](reference/index.md) ir uzskaitīti tās parametri.

## Paziņojumi neparādās

- Paziņojumi lietotnei Cove var būt izslēgti. Pārbaudiet Iestatījumi › Lietotnes › Cove › Paziņojumi vai palaidiet `cove call extension.notification.getStatus`.
- Fokuss, piemēram, Netraucēt vai Miegs, var tos paslēpt.
- Paziņojums ar `delay` vai `date` pienāk vēlāk. `extension.notification.getPending` parāda tos, kuri vēl gaida.
- Atkārtota nosūtīšana ar to pašu `id` aizstāj iepriekšējo paziņojumu, nevis pievieno jaunu.

<a id="files"></a>

## Kur ir mani faili?

Faili, kurus jums izveido SDK, piemēram, jūsu izvēlētie fotoattēli, skenējumi, ieraksti un tīmekļa lapu ekrānuzņēmumi, nonāk mapē ar nosaukumu `Cove SDK` termināļa mājas mapē: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` un tā tālāk. Metodes atgriež katra faila pilno ceļu, un šis ceļš darbojas Python, Node un terminālī.

Lietotne Faili šo mapi nerāda. Lai saglabātu failu, pārvietojiet to uz Cove mapi vai projektu, vai ļaujiet personai to saglabāt ar `data.fileExport.save`. Izdzēsiet failus, kas jums vairs nav vajadzīgi.

Kad norādāt metodei faila ceļu, visdrošākais ir pilns ceļš. Relatīvie ceļi ir izskaidroti sadaļā [Faili un ceļi](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app` vai "No module named cove"

Modulis `cove` darbojas tikai lietotnē Cove ierīcēs iPhone un iPad.

- Datorā tas nevar darboties: nav ierīces, ar kuru sazināties. Uzrakstiet skriptu datorā, pēc tam palaidiet to lietotnē Cove.
- Neizmantojiet `pip install cove` vai `npm install cove`. Tās ir citu cilvēku pakotnes ar tādu pašu nosaukumu. Paša Cove modulis jau ir tur.
- Cove terminālī Linux `node-linux` tā nav (`python3-linux` ir). Izmantojiet Cove `python3` vai `node`, vai `cove call` no jebkuras citas Linux programmas.

## Joprojām esat iestrēdzis?

- Palaidiet `cove methods` un `cove call app.capabilities.get` un paskatieties, ko tie saka par šo metodi.
- Izmēģiniet atbilstošo [piemēru](examples.md). Ja tas darbojas, salīdziniet to ar savu skriptu.
- Jautājiet mums: [Atbalsts](https://coveide.app/support/).
