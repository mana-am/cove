# Kur diçka shkon keq

Gjeni mesazhin që patë më poshtë. Çdo pjesë shpjegon me fjalë të thjeshta se çfarë do të thotë dhe çfarë të bëni për të.

## Gabimet me një shikim

Kur një thirrje nuk funksionon, skripti juaj ndalet me një gabim që ka një kod të shkurtër. Python dhe Node shfaqin një `CoveError`, ndërsa terminali printon `cove: <code>: <message>`.

| Kodi | Çfarë do të thotë | Çfarë të bëni |
| --- | --- | --- |
| `permission-denied` | Ju (ose personi që përdor skriptin) refuzuat një leje. | Aktivizojeni te Cilësimet › Aplikacionet › Cove. [Më shumë](#permission-denied) |
| `needs-foreground` | Metoda shfaq diçka në ekran, por Cove nuk është hapur. | Hapni Cove dhe ekzekutojeni aty. [Më shumë](#needs-foreground) |
| `capability-unavailable` | Kjo pajisje ose ky version i iOS nuk mund ta bëjë. | Kontrolloni me `cove methods`. [Më shumë](#capability-unavailable) |
| `timeout` | Mori shumë kohë, kështu që Cove e ndaloi. | Provoni përsëri ose jepini më shumë kohë. [Më shumë](#timeout) |
| `invalid-input` | Një vlerë që dhatë mungon, është shkruar gabim ose është e llojit të gabuar. | Krahasoni me faqen e metodës në referencë. [Më shumë](#invalid-input) |
| `busy` | Diçka tjetër po e përdor tani. | Prisni një moment dhe provoni përsëri. |
| `cancelled` | Programi ndaloi thirrjen: Ctrl+C, ose përfundoi i pari. | Në Node, përdorni `await` për çdo thirrje. |
| `unknown-method` | Ky version i Cove nuk e ka atë metodë. | Kontrolloni drejtshkrimin ose përditësoni Cove. |
| `native-error` | iOS raportoi një problem. | Lexoni mesazhin: ai tregon çfarë tha iOS. |
| `needs-app` | Skripti ekzekutohet jashtë Cove. | Ekzekutojeni në Cove. [Më shumë](#needs-app) |

Prekja e Anulo në një dialog ose zgjedhës nuk është gabim. Thirrja kthen `None` në Python dhe `null` në Node, prandaj kontrolloni për këtë.

<a id="permission-denied"></a>

## `permission-denied`: ju refuzuat

iOS pyet një herë përpara se Cove të përdorë gjëra private: kalendarët, rikujtuesit, kontaktet, fotot, vendndodhjen, kamerën, mikrofonin e kështu me radhë. Nëse keni prekur Mos lejo, çdo thirrje e mëvonshme dështon me `permission-denied` dhe iOS nuk pyet më.

Për ta rregulluar, hapni aplikacionin Cilësimet, shkoni te **Aplikacionet › Cove** dhe aktivizoni lejen. Pastaj ekzekutoni skriptin përsëri.

> Një leje kërkohet vetëm kur Cove është hapur në ekran. Ekzekutoni një skript të ri një herë në Cove dhe përgjigjuni pyetjeve përpara se ta nisni nga një vegël ose nga Shkurtoret.

<a id="terminal-approval"></a>

## Terminali pyet "Allow terminal programs to use …?"

Çdo program Linux mund të ekzekutohet në terminalin e Cove, përfshirë programet që keni instaluar. Prandaj, herën e parë që një program terminali lexon një lloj të dhënash private me `cove call`, si kalendarin tuaj, Cove ju pyet një herë. Përgjigjja juaj ruhet për atë lloj të dhënash.

- Skriptet Python dhe Node në Cove (`python3`, `node`, butoni Run) nuk pyesin. Vetëm programet e tjera të terminalit pyesin.
- Shihni përgjigjet tuaja: `cove call app.terminalAccess.list`.
- Ndërroni mendje: `cove call app.terminalAccess.reset` harron çdo përgjigje, kështu që do të pyeteni përsëri herën tjetër. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` harron vetëm njërën.

Nëse keni thënë jo, thirrja dështon me `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove nuk është në ekran

Disa metoda shfaqin diçka: sinjalizime, lista, zgjedhës, kamerën, fletën e ndarjes. Disa kanë nevojë për Cove në ekran për arsye të tjera, si vendndodhja juaj aktuale ose leximi i kujtesës së fragmenteve. Ato funksionojnë vetëm kur Cove është hapur.

Skriptet e nisura nga një buton vegle, një skript rifreskimi i veglës ose një veprim i Shkurtoreve që nuk hap Cove ekzekutohen pa dritare. Aty këto metoda dështojnë me `needs-foreground`.

- Ekzekutoni skriptin në Cove, me ▶ ose në terminal.
- Në Shkurtoret, përdorni **Run Command in Cove**: ai hap Cove fillimisht.
- Ose kontrolloni fillimisht dhe bëni diçka më të qetë, si një njoftim. `app.capabilities.get` ju tregon çfarë funksionon tani. Shihni [Foreground and background](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: kjo pajisje nuk mund ta bëjë

Metoda ekziston, por kjo pajisje ose ky version i iOS nuk mund ta bëjë. Arsyet e zakonshme:

- Pajisjes i mungon hardueri: një iPad nuk mund të lexojë etiketa NFC ose të luajë modele haptike, dhe simulatori nuk ka kamerë.
- iOS është shumë i vjetër: AI në pajisje (`ai.local`), përkthimi (`ai.translate`) dhe alarmet (`pim.alarm`) kërkojnë iOS 26 ose më të ri.
- Një cilësim është i çaktivizuar: AI në pajisje kërkon që Apple Intelligence të jetë i aktivizuar te Cilësimet.
- Nuk ka internet: moti dhe hartat kanë nevojë për të.

Shkruani `cove methods` në terminal për të parë çdo metodë dhe nëse funksionon në këtë pajisje tani. Në një skript, `app.capabilities.get` jep të njëjtën listë, me arsyen. [Shembujt](examples.md) anashkalojnë një veçori që mungon me një mesazh të shkurtër, kështu që mund të kopjoni mënyrën se si e bëjnë ata.

<a id="timeout"></a>

## `timeout`: mori shumë kohë

Çdo metodë ka një afat kohor, kështu që një skript nuk pret kurrë përgjithmonë. Sinjalizimet dhe zgjedhësit presin deri në dhjetë minuta për ju; shumica e thirrjeve të tjera 30 sekonda. Faqja e secilës metodë në referencë tregon afatin e saj.

- Provoni përsëri: një rrjet i ngadaltë ose një pajisje e zënë është shpesh arsyeja.
- Faqet e internetit (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` dhe shkarkimet nga iCloud marrin një parametër `timeout`: jepini më shumë sekonda.

<a id="invalid-input"></a>

## `invalid-input`: një vlerë është e gabuar

Një parametër mungon, është shkruar gabim ose është i llojit të gabuar (tekst aty ku duhet një numër). Kontrolloni këto fillimisht:

- Emrat: Python përdor nënvizime (`start_date`), Node përdor camelCase në një objekt (`{ startDate }`), dhe terminali përdor të njëjtët emra si Node, në JSON.
- Datat janë tekst si `2026-12-15` ose `2026-12-15T09:30`.
- Në terminal, vendoseni JSON në thonjëza teke: `cove call ui.toast '{"text":"Hi"}'`.

Mesazhi i gabimit përmend parametrin. Faqja e secilës metodë në [referencë](reference/index.md) liston parametrat e saj.

## Njoftimet nuk shfaqen

- Njoftimet mund të jenë të çaktivizuara për Cove. Kontrolloni Cilësimet › Aplikacionet › Cove › Njoftimet, ose ekzekutoni `cove call extension.notification.getStatus`.
- Një Fokus, si Mos më shqetëso ose Gjumi, mund t'i fshehë ato.
- Një njoftim me `delay` ose `date` vjen më vonë. `extension.notification.getPending` liston ato që janë ende në pritje.
- Dërgimi përsëri me të njëjtin `id` zëvendëson atë të mëparshmin në vend që të shtojë një tjetër.

<a id="files"></a>

## Ku janë skedarët e mi?

Skedarët që SDK krijon për ju, si fotot që keni zgjedhur, skanimet, regjistrimet dhe pamjet e faqeve të internetit, shkojnë në një dosje të quajtur `Cove SDK` në dosjen kryesore të terminalit: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` e kështu me radhë. Metodat kthejnë shtegun e plotë të çdo skedari, dhe ai shteg funksionon në Python, Node dhe terminal.

Aplikacioni Skedarët nuk e shfaq këtë dosje. Për të ruajtur një skedar, zhvendoseni në dosjen e Cove ose në një projekt, ose lëreni personin ta ruajë me `data.fileExport.save`. Fshini skedarët që nuk ju duhen më.

Kur i jepni një metode një shteg skedari, një shteg i plotë është më i sigurt. Shtigjet relative shpjegohen te [Files and paths](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, ose "No module named cove"

Moduli `cove` funksionon vetëm brenda Cove në iPhone dhe iPad.

- Në kompjuter, nuk mund të funksionojë: nuk ka pajisje me të cilën të flasë. Shkruajeni skriptin në kompjuter, pastaj ekzekutojeni në Cove.
- Mos bëni `pip install cove` ose `npm install cove`. Ato janë paketa të njerëzve të tjerë me të njëjtin emër. Moduli i vetë Cove është tashmë aty.
- Në terminalin e Cove, `node-linux` i Linux nuk e ka atë (`python3-linux` e ka). Përdorni `python3` ose `node` të Cove, ose `cove call` nga çdo program tjetër Linux.

## Ende të bllokuar?

- Ekzekutoni `cove methods` dhe `cove call app.capabilities.get` dhe shikoni çfarë thonë për metodën.
- Provoni [shembullin](examples.md) përkatës. Nëse funksionon, krahasoni me skriptin tuaj.
- Na pyesni: [Mbështetja](https://coveide.app/support/).
