# Uma kukhona okungahambi kahle

Thola umlayezo owubonile ngezansi. Ingxenye ngayinye ichaza ukuthi usho ukuthini ngamagama alula nokuthi yini okufanele uyenze ngawo.

## Amaphutha ngokubuka nje

Uma ikholi ingasebenzi, iskripthi sakho siyama ngephutha elinekhodi elifushane. I-Python ne-Node zibonisa i-`CoveError`, kanti i-terminal iprinta `cove: <code>: <message>`.

| Ikhodi | Okushoyo | Okumele ukwenze |
| --- | --- | --- |
| `permission-denied` | Wena (noma umuntu osebenzisa iskripthi) wenqabile imvume. | Yivule ku-Settings › Apps › Cove. [Okuningi](#permission-denied) |
| `needs-foreground` | Le ndlela ibonisa okuthile eskrinini, kodwa i-Cove ayivuliwe. | Vula i-Cove bese uyisebenzisa lapho. [Okuningi](#needs-foreground) |
| `capability-unavailable` | Le divayisi noma inguqulo ye-iOS ayikwazi ukukwenza. | Hlola nge-`cove methods`. [Okuningi](#capability-unavailable) |
| `timeout` | Kuthathe isikhathi eside kakhulu, ngakho i-Cove ikumisile. | Zama futhi, noma uyinike isikhathi esengeziwe. [Okuningi](#timeout) |
| `invalid-input` | Inani olinikezile alikho, lipelwe kabi noma liwuhlobo olungalungile. | Qhathanisa nekhasi lale ndlela kureferensi. [Okuningi](#invalid-input) |
| `busy` | Kukhona okunye okukusebenzisayo njengamanje. | Linda isikhashana bese uzama futhi. |
| `cancelled` | Uhlelo lumise ikholi: i-Ctrl+C, noma luqale lwaphela. | Ku-Node, `await` ikholi ngayinye. |
| `unknown-method` | Le Cove ayinayo leyo ndlela. | Hlola isipelingi, noma ubuyekeze i-Cove. |
| `native-error` | I-iOS ibike inkinga. | Funda umlayezo: usho lokho okushiwo yi-iOS. |
| `needs-app` | Iskripthi sisebenza ngaphandle kwe-Cove. | Sisebenzise ku-Cove. [Okuningi](#needs-app) |

Ukuthepha u-Cancel ebhokisini lomlayezo noma esikhethini akulona iphutha. Ikholi ibuyisela u-`None` ku-Python kanye no-`null` ku-Node, ngakho-ke kuhlole lokho.

<a id="permission-denied"></a>

## `permission-denied`: uthe cha

I-iOS ibuza kanye ngaphambi kokuba i-Cove isebenzise izinto eziyimfihlo: amakhalenda akho, izikhumbuzo, oxhumana nabo, izithombe, indawo, ikhamera, imakrofoni nokunye. Uma uthephe u-Don't Allow, zonke izikholi ezilandelayo zihluleka nge-`permission-denied`, futhi i-iOS ayiphinde ibuze.

Ukuze ukulungise, vula uhlelo lokusebenza lwe-Settings, uye ku-**Apps › Cove**, bese uvula imvume. Bese uphinda usebenzisa iskripthi.

> Imvume ibuzwa kuphela uma i-Cove ivuliwe eskrinini. Sebenzisa iskripthi esisha kanye ku-Cove bese uphendula imibuzo ngaphambi kokuba usiqale kusuka ku-widget noma ku-Shortcuts.

<a id="terminal-approval"></a>

## I-terminal ibuza ukuthi "Allow terminal programs to use …?"

Noma yiluphi uhlelo lwe-Linux lungasebenza ku-terminal ye-Cove, kuhlanganise nezinhlelo ozifakile. Ngakho-ke okokuqala lapho uhlelo lwe-terminal lufunda uhlobo olulodwa lwedatha eyimfihlo nge-`cove call`, njengekhalenda lakho, i-Cove ikubuza kanye. Impendulo yakho igcinwa kulolo hlobo lwedatha.

- Izikripthi ze-Python ne-Node ku-Cove (`python3`, `node`, inkinobho ethi Run) azibuzi. Ezinye izinhlelo ze-terminal kuphela ezibuzayo.
- Bona izimpendulo zakho: `cove call app.terminalAccess.list`.
- Shintsha umqondo wakho: `cove call app.terminalAccess.reset` kukhohlwa yonke impendulo, ukuze uphinde ubuzwe ngokuzayo. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` kukhohlwa eyodwa kuphela.

Uma uthe cha, ikholi ihluleka nge-`permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: i-Cove ayikho eskrinini

Ezinye izindlela zibonisa okuthile: izexwayiso, izinhlu, izikhethi, ikhamera, ishidi lokwabelana. Ezinye zidinga i-Cove eskrinini ngenxa yezinye izizathu, njengendawo yakho yamanje noma ukufunda i-clipboard. Zisebenza kuphela uma i-Cove ivuliwe.

Izikripthi eziqaliswe kusuka enkinobhweni ye-widget, iskripthi sokuvuselela se-widget noma isenzo se-Shortcuts esingayivuli i-Cove zisebenza ngaphandle kwewindi. Lapho lezi zindlela zihluleka nge-`needs-foreground`.

- Sebenzisa iskripthi ku-Cove esikhundleni salokho, nge-▶ noma ku-terminal.
- Ku-Shortcuts, sebenzisa u-**Run Command in Cove**: ivula i-Cove kuqala.
- Noma hlola kuqala bese wenza okuthile okuthule, njengesaziso. I-`app.capabilities.get` ikutshela ukuthi yini esebenzayo njengamanje. Bona [Okwangaphambili nokwangemuva](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: le divayisi ayikwazi ukukwenza

Indlela ikhona, kodwa le divayisi noma le nguqulo ye-iOS ayikwazi ukuyenza. Izizathu ezivamile:

- Idivayisi ayinayo i-hardware: i-iPad ayikwazi ukufunda ama-tag e-NFC noma ukudlala amaphethini e-haptic, futhi i-simulator ayinayo ikhamera.
- I-iOS indala kakhulu: i-AI ekudivayisi (`ai.local`), ukuhumusha (`ai.translate`) kanye nama-alamu (`pim.alarm`) kudinga i-iOS 26 noma eyakamuva.
- Ukulungiselelwa kuvaliwe: i-AI ekudivayisi idinga ukuthi i-Apple Intelligence ivulwe ku-Settings.
- Ayikho i-inthanethi: isimo sezulu namamephu kuyayidinga.

Thayipha `cove methods` ku-terminal ukuze ubone yonke indlela nokuthi iyasebenza yini kule divayisi njengamanje. Kuskripthi, i-`app.capabilities.get` inikeza uhlu olufanayo, nesizathu. [Izibonelo](examples.md) zeqa isici esingekho ngomlayezo omfushane, ukuze ukwazi ukukopisha indlela ezikwenza ngayo.

<a id="timeout"></a>

## `timeout`: kuthathe isikhathi eside kakhulu

Yonke indlela inomkhawulo wesikhathi, ukuze iskripthi singalindi unomphela. Izexwayiso nezikhethi zilinda kuze kube yimizuzu eyishumi; ezinye izikholi eziningi zilinda imizuzwana engu-30. Ikhasi lendlela ngayinye kureferensi lisho umkhawulo wayo.

- Zama futhi: inethiwekhi ehamba kancane noma idivayisi ematasa kuvame ukuba yisizathu.
- Amakhasi ewebhu (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` kanye nokudawuniloda kwe-iCloud kuthatha ipharamitha ye-`timeout`: zinike imizuzwana eyengeziwe.

<a id="invalid-input"></a>

## `invalid-input`: inani alilungile

Ipharamitha ayikho, ipelwe kabi, noma iwuhlobo olungalungile (umbhalo lapho kufanele kube nenombolo). Hlola lokhu kuqala:

- Amagama: i-Python isebenzisa ama-underscore (`start_date`), i-Node isebenzisa i-camelCase ku-object eyodwa (`{ startDate }`), kanti i-terminal isebenzisa amagama afanayo nawe-Node, ku-JSON.
- Izinsuku ziwumbhalo ofana no-`2026-12-15` noma u-`2026-12-15T09:30`.
- Ku-terminal, faka i-JSON phakathi kwabacaphuni ababodwa: `cove call ui.toast '{"text":"Hi"}'`.

Umlayezo wephutha uqamba ipharamitha. Ikhasi lendlela ngayinye ku-[referensi](reference/index.md) libala amapharamitha alo.

## Izaziso azibonakali

- Izaziso kungenzeka zivaliwe ku-Cove. Hlola u-Settings › Apps › Cove › Notifications, noma usebenzise `cove call extension.notification.getStatus`.
- I-Focus, njenge-Do Not Disturb noma i-Sleep, ingazifihla.
- Isaziso esine-`delay` noma i-`date` sifika kamuva. I-`extension.notification.getPending` ibala lezo ezisalindile.
- Ukuthumela futhi nge-`id` efanayo kungena esikhundleni sesandulela esikhundleni sokwengeza esinye.

<a id="files"></a>

## Aphi amafayela ami?

Amafayela akhiwa yi-SDK, njengezithombe ozikhethile, izikeni, okurekhodiwe nezithombe-skrini zamakhasi ewebhu, aya kufolda ebizwa ngokuthi `Cove SDK` kufolda yasekhaya ye-terminal: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` njalo njalo. Izindlela zibuyisela indlela egcwele yefayela ngalinye, futhi leyo ndlela isebenza ku-Python, ku-Node naku-terminal.

Uhlelo lokusebenza lwe-Files aluyibonisi le folda. Ukuze ugcine ifayela, liyise kufolda ye-Cove noma kuphrojekthi, noma uvumele umuntu aligcine nge-`data.fileExport.save`. Susa amafayela ongasawadingi.

Uma unikeza indlela indlela yefayela, indlela egcwele iphephe kakhulu. Izindlela ezihlobene zichazwe ku-[Amafayela nezindlela](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, noma "No module named cove"

Imojuli ye-`cove` isebenza kuphela ngaphakathi kwe-Cove ku-iPhone naku-iPad.

- Kukhompyutha, ayikwazi ukusebenza: ayikho idivayisi yokukhuluma nayo. Bhala iskripthi kukhompyutha, bese usisebenzisa ku-Cove.
- Ungenzi `pip install cove` noma `npm install cove`. Lawo amaphakheji abanye abantu anegama elifanayo. Imojuli ye-Cove isivele ikhona.
- Ku-terminal ye-Cove, i-`node-linux` ye-Linux ayinayo (`python3-linux` inayo). Sebenzisa i-`python3` noma i-`node` ye-Cove, noma i-`cove call` kusuka kunoma yiluphi olunye uhlelo lwe-Linux.

## Usabambekile?

- Sebenzisa i-`cove methods` ne-`cove call app.capabilities.get` bese ubheka ukuthi zithini ngale ndlela.
- Zama [isibonelo](examples.md) esihambisana nayo. Uma sisebenza, siqhathanise neskripthi sakho.
- Sibuze: [Ukwesekwa](https://coveide.app/support/).
