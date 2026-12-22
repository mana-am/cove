# Jēdzieni

Šajā lapā paskaidrots, kā darbojas Cove SDK: kā notiek izsaukums, kas var noiet greizi, kādas atļaujas nepieciešamas, kas darbojas fonā un kur nonāk datnes. Izlasi to vienreiz; ceļveži un uzziņas balstās uz šo pamatu.

## Kā darbojas izsaukums

Katrai metodei ir viens pilns nosaukums, piemēram, `pim.calendar.getEvents`. Cove uztur vienu šo metožu tabulu. Python, Node un terminālis visi piekļūst tai pašai tabulai, tāpēc viena un tā pati metode visur darbojas vienādi.

- **Python** (Cove Python: `python3` lietotnes Cove terminālī, poga Run, piezīmjdatori, lietotnes Saīsnes darbības): `import cove`. Izsaukums gaida, līdz tas ir pabeigts, un atgriež rezultātu. Nosaukumos tiek izmantotas apakšsvītras (`cove.pim.calendar.get_events`), un katrs parametrs ir nosaukts (`start_date="2026-12-15"`). Kamēr izsaukums gaida, citi Python pavedieni turpina darboties.
- **Node** (Cove Node: `node` lietotnes Cove terminālī un poga Run): `import { pim } from 'cove'` vai `const { pim } = require('cove')`. Izsaukums atgriež Promise. Nosaukumos tiek izmantots camelCase, un parametri ir viens objekts (`{ startDate: '2026-12-15' }`).
- **Terminālis**: `cove call <method> '<json>'` izdrukā rezultātu JSON formātā, gatavu apstrādei ar `jq`; ja rezultāts ir null (atcelšana, nekas nav atrasts), tas neizdrukā neko, tāpēc `[ -z "$answer" ]` to parādīs. Tas darbojas no jebkuras valodas un jebkuras Linux programmas. Tas beidzas ar 0, ja izsaukums izdevās, 1, ja tas neizdevās, 2, ja metodes nosaukums vai parametri ir nepareizi, un 130 pēc Ctrl+C. Divas īsas komandas: `cove notify "Title" "Text"` un `cove methods`.

Parametri un rezultāti ir JSON — vienkāršs veids, kā pierakstīt datus kā tekstu: teksts, skaitļi, true un false, saraksti un objekti. Datumi ir ISO 8601 teksts, piemēram, `2026-12-15` vai `2026-12-15T09:30` (vietējais laiks bez laika joslas).

Visbiežāk izmantotajām metodēm Python un Node vidē ir īsie nosaukumi: `cove.notify`, `cove.speak`, `cove.copy` un `cove.paste`.

Modulis `cove` nāk komplektā ar Cove un vienmēr atbilst lietotnei. Neinstalē ar `pip install` vai `npm install` pakotni ar nosaukumu `cove`; tik un tā vispirms tiks atrasts paša Cove modulis. Ja tava Cove versija ir jaunāka par metodēm modulī, izsauc vajadzīgo metodi pēc nosaukuma: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` Python vidē, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` Node vidē.

Modulis darbojas tikai lietotnē Cove uz iPhone un iPad (`python3`, `python3-linux` un Cove `node`). Datorā vai Linux `node-linux` vidē tas izsauc kļūdu `needs-app`. Citas Linux programmas var izmantot `cove call`.

<a id="errors"></a>

## Kļūdas

Izsaukums, kas neizdodas, Python vidē izsauc `cove.CoveError`, bet Node vidē — `CoveError`. Terminālī `cove call` izdrukā `cove: <code>: <message>`. Kļūdai ir `code`, ziņojums un `retryable`, kas norāda, vai mēģinājums vēlāk var izdoties.

| Kods | Kas notika | Atkārtojams |
| --- | --- | --- |
| `permission-denied` | Lietotājs to neatļāva (sistēmas atļauja vai piekļuve terminālim). | nē |
| `needs-foreground` | Nepieciešams, lai Cove būtu atvērts ekrānā, bet tā nav (logrīka poga, Saīsnes palaišana fonā). | jā |
| `capability-unavailable` | Šī ierīce vai sistēma to nevar izdarīt: nav kameras, vecāka iOS versija, izslēgts Apple Intelligence, nav tīkla. | nē |
| `invalid-input` | Trūkst parametra, tam ir nepareizs tips vai vērtība, kuru tas nevar pieņemt. | nē |
| `busy` | Kaut kas cits to pašlaik izmanto. | jā |
| `timeout` | Tas aizņēma vairāk laika, nekā metode atļauj. Cove to apturēja. | jā |
| `cancelled` | Programma to apturēja: Ctrl+C vai programma beidzās pirmā. | nē |
| `unknown-method` | Šajā Cove versijā šādas metodes nav. Atjaunini Cove vai pārbaudi nosaukumu. | nē |
| `native-error` | iOS ziņoja par kļūdu. Ziņojumā norādīts, kas notika. | nē |
| `needs-app` | Modulis darbojas ārpus Cove. | nē |

Ko darīt katrā gadījumā, vienkāršiem vārdiem: [Kad kaut kas noiet greizi](troubleshooting.md).

Ja lietotājs atceļ darbību, tā nav kļūda. Kad kāds dialoglodziņā pieskaras Atcelt, aizver atlasītāju vai kopīgošanas lapu, izsaukums Python vidē atgriež `None`, bet Node vidē — `null`. Vienmēr pārbaudi šo vērtību.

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

## Atcelšana ar Ctrl+C

Nospied Ctrl+C terminālī, kamēr izsaukums gaida, un arī izsaukums tiks atcelts: atvērts dialoglodziņš aizvērsies, runa apstāsies, tīmekļa lapas ielāde tiks pārtraukta. Python vidē tu saņemsi parasto `KeyboardInterrupt`. `cove call` beidzas ar 130. Kad Node programma beidzas, tās nepabeigtie izsaukumi tiek atcelti.

Katrai metodei ir arī laika ierobežojums. Kad tas beidzas, Cove atceļ izsaukumu, un tas neizdodas ar `timeout`. Dialoglodziņi un atlasītāji gaida līdz desmit minūtēm; vairums citu izsaukumu — 30 sekundes. Uzziņās ir norādīts katras metodes ierobežojums.

## Atļaujas

Metodēm, kas lasa personas datus vai izmanto aparatūru, pirmajā reizē ir nepieciešama sistēmas atļauja: Kalendāri, Atgādinājumi, Kontakti, Atrašanās vieta, Fotoattēli, Kamera, Mikrofons, Runas atpazīšana, Paziņojumi, Kustība un fitness, Bluetooth, Veselība un Modinātāji. Uzziņās ir norādīts, kāda atļauja nepieciešama katrai metodei.

- Pirmais izsaukums parāda sistēmas uzvedni. Veic šo pirmo izsaukumu, kad Cove ir atvērts ekrānā, piemēram, vienreiz palaižot skriptu no redaktora.
- Ja lietotājs atsaka, izsaukumi neizdodas ar `permission-denied`. Lietotājs to var mainīt sadaļā Iestatījumi › Lietotnes › Cove.
- Dažās jomās ir metode, kas tikai jautā, piemēram, `pim.calendar.requestAccess`. Tev tā nav jāizmanto: jebkurš izsaukums pajautās, kad tas būs nepieciešams.

Skripti lietotnē Cove ir tavi, tāpēc Cove nejautā vēlreiz katram skriptam. iOS izlemj vienreiz visai lietotnei Cove.

### Termināļa vienreizējā apstiprināšana

Lietotnes Cove terminālī var darboties jebkura Linux programma, tostarp tavas instalētās pakotnes. Tāpēc pirmajā reizē, kad termināļa programma (`cove call` vai programma, kas to palaiž) lasa kāda veida personas datus, piemēram, tavu kalendāru vai atrašanās vietu, Cove tev pajautās: "Allow terminal programs to use calendar?". Tava atbilde tiek saglabāta šim datu veidam.

- Programmām Cove Python un Cove Node (`python3`, `node`, poga Run) tas nav nepieciešams; tas attiecas tikai uz citām termināļa programmām.
- Apskati savas atbildes ar `cove call app.terminalAccess.list`. Aizmirsti tās ar `cove call app.terminalAccess.reset`, lai tev tiktu jautāts vēlreiz.
- Ja tu atteici, izsaukums neizdodas ar `permission-denied`. Jautājumam nepieciešams, lai Cove būtu ekrānā; bez tā izsaukums neizdodas ar `needs-foreground`.

<a id="foreground-and-background"></a>

## Priekšplāns un fons

Dažas metodes kaut ko parāda ekrānā: dialoglodziņus, sarakstus, atlasītājus, kopīgošanas lapu, kameru, datņu priekšskatījumus. Dažām Cove ir nepieciešams ekrānā citu iemeslu dēļ, piemēram, pašreizējai atrašanās vietai. Tās darbojas tikai tad, kad Cove ir atvērts ekrānā.

Skripti var darboties arī bez loga: no Saīsnes darbības, kas neatver Cove, no pogas sākuma ekrāna logrīkā vai no logrīka atsvaidzināšanas skripta. Tur šīs metodes neizdodas ar `needs-foreground`. Viss pārējais darbojas: paziņojumi, kalendārs (kad atļauts), starpliktuves ieraksti, Keychain, datnes, tīmekļa lapas fonā, logrīki.

Pārbaudi pirms izsaukuma. `app.capabilities.get` katrai metodei atgriež, vai to var izmantot šeit un tagad un kāpēc nē:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Iemesls ir `device` (šai ierīcei tā nav), `os` (nepieciešama jaunāka iOS versija), `needs-foreground` (Cove nav ekrānā) vai `entry` (šis palaišanas veids to nevar izmantot). Terminālī `cove methods` parāda to pašu sarakstu.

<a id="files-and-paths"></a>

## Datnes un ceļi

Datnes, ko SDK izveido tavā vietā, nonāk mapē `~/Cove SDK/<kind>`: mapē Cove SDK termināļa mājas mapē (`~`), kas Linux vidē ir vienmēr neatkarīgi no tā, kāda mape ir atvērta redaktorā. Tā atrodas lietotnes iekšpusē, tāpēc lietotne Datnes to nerāda: lai saglabātu datni, pārvieto to uz Cove mapi vai projektu, vai ļauj lietotājam to saglabāt ar `data.fileExport.save`. Piemēram:

- `Photos`: fotoattēli, kurus izvēlējies, vai jaunākie no tavas bibliotēkas.
- `Camera`: uzņemtie fotoattēli un video.
- `Scans`: ieskenētās dokumentu lapas.
- `Imports`: datnes, kuras izvēlējies ar sistēmas datņu atlasītāju.
- `Clipboard`: attēli no starpliktuves.
- `Recordings`: ierakstītā skaņa.

Arī tīmekļa lapu ekrānuzņēmumi (`web.screenshot`) tur iegūst savu mapi. Metodes atgriež katras datnes pilno ceļu. Tas pats ceļš darbojas Cove Python, Cove Node un terminālī neatkarīgi no tā, kāda mape tev ir atvērta. Pārvieto vai dzēs šīs datnes, kad tās vairs nav vajadzīgas.

Kad tu metodei norādi datnes ceļu:

- Pilnie ceļi ir visdrošākie: `os.path.abspath("notes.txt")` Python vidē, `path.resolve('notes.txt')` Node vidē.
- Parametri, kuru tips uzziņās ir `path`, relatīvo ceļu uztver kā relatīvu pret programmas pašreizējo mapi (termināļa pašreizējo mapi komandai `cove call`).
- Citi datņu parametri lasa relatīvo ceļu kā relatīvu pret Cove mapi (Documents), piemēram, `Scripts/water.py`. Skripti, kurus norāda logrīka poga, paziņojums vai `cove://run` saite, darbojas tāpat.
- No termināļa datnei jāatrodas mapē, kuru Cove ir atvēris (piemēram, paša Cove mapē vai atvērtā projektā), nevis tikai Linux iekšpusē (piemēram, `/tmp`). Darbojas arī mājas mape `~`, kur atrodas iepriekš minētās datnes.

## No kurienes palaists skripts

Tavi skripti var startēt arī ārpus redaktora: no saites, sākuma ekrāna logrīka pogas, pieskāriena paziņojumam vai no Saīsnes. Skripts uzzina, kā tas startēja, no `cove.context` (Python) vai `context` (Node). Tas tiek nolasīts no vides mainīgā `COVE_CONTEXT`, tāpēc to var nolasīt arī programmas citās valodās. Kad tu palaiž skriptu manuāli, tas ir tukšs.

| `source` | Palaida | Citi lauki |
| --- | --- | --- |
| `link` | `cove://run?script=...` saite | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run?script=...` saite no citas lietotnes | `url`, `input` |
| `notification` | pieskāriens paziņojumam, kas nosūtīts ar `run` | `notification`: `{ id, action }` |
| `widget` | logrīka poga vai tā atsvaidzināšanas skripts | `widget`, `action` (`button` vai `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Saites:

- `cove://run?script=Scripts/report.py&arg=today` palaiž skriptu jaunā terminālī, lai tu redzētu tā izvadi. Atkārto `arg`, lai pievienotu vairāk argumentu; tie nonāk kā `sys.argv[1:]` vai `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` palaiž to bez loga un atver `x-success` ar `result=<output>` (`x-error` ar `errorMessage=`, ja tas neizdodas). Lietotnes, kas atbalsta x-callback-url, var to izmantot.
- Pirmajā reizē, kad saite norāda uz skriptu, Cove pajautā, vai to palaist. "Always Allow" iegaumē šo skriptu.

No lietotnes Saīsnes Cove darbības Run Shell Command, Run Python Code un Run Python Script palaiž tavu skriptu, neatverot Cove. Skripts nolasa saīsnes ievadi ar `shortcuts.getInput` un iestata darbības rezultātu ar `shortcuts.setOutput`. Skatīt [Saīsnes ceļvedi](guides/shortcuts.md).

## Pārbaude, kas darbojas

- `cove methods` terminālī parāda katru metodi un to, vai to pašlaik var izmantot.
- `app.capabilities.get` sniedz to pašu skriptā kopā ar SDK versiju un sistēmas versiju.
- Katras metodes uzziņu ierakstā norādīts, kur tā darbojas, kāda atļauja tai nepieciešama, tās laika ierobežojums un Cove versija, kas to pievienoja.

Tiem, kas strādā pie paša Cove: SDK ir pašpārbaude Cove pirmkoda mapē `sdk/tests`. Tā palaiž visas iespējamās metodes Python, Node un terminālī simulatorā un uzskaita pārbaudes, kuras var veikt tikai cilvēks.
