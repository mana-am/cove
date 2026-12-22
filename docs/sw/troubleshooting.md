# Kitu kinapoenda vibaya

Tafuta ujumbe uliouona hapa chini. Kila sehemu inaeleza maana yake kwa maneno rahisi na nini cha kufanya.

## Makosa kwa muhtasari

Mwito unaposhindikana, hati yako husimama na kosa lenye msimbo mfupi. Python na Node huonyesha `CoveError`, na terminal huchapisha `cove: <code>: <message>`.

| Msimbo | Maana yake | La kufanya |
| --- | --- | --- |
| `permission-denied` | Wewe (au mtu anayetumia hati) ulikataa ruhusa. | Iwashe katika Mipangilio › Programu › Cove. [Zaidi](#permission-denied) |
| `needs-foreground` | Njia hii huonyesha kitu kwenye skrini, lakini Cove haijafunguliwa. | Fungua Cove na uiendeshe humo. [Zaidi](#needs-foreground) |
| `capability-unavailable` | Kifaa hiki au toleo hili la iOS haliwezi kufanya hivyo. | Kagua kwa kutumia `cove methods`. [Zaidi](#capability-unavailable) |
| `timeout` | Ilichukua muda mrefu sana, kwa hivyo Cove iliisimamisha. | Jaribu tena, au ipe muda zaidi. [Zaidi](#timeout) |
| `invalid-input` | Thamani uliyotoa inakosekana, imeandikwa vibaya au ni ya aina isiyo sahihi. | Linganisha na ukurasa wa njia hiyo katika marejeleo. [Zaidi](#invalid-input) |
| `busy` | Kitu kingine kinakitumia sasa hivi. | Subiri kidogo kisha ujaribu tena. |
| `cancelled` | Programu ilisimamisha mwito: Ctrl+C, au iliisha kwanza. | Katika Node, tumia `await` kwa kila mwito. |
| `unknown-method` | Cove hii haina njia hiyo. | Kagua tahajia, au sasisha Cove. |
| `native-error` | iOS iliripoti tatizo. | Soma ujumbe: unaeleza kile ambacho iOS ilisema. |
| `needs-app` | Hati inaendeshwa nje ya Cove. | Iendeshe ndani ya Cove. [Zaidi](#needs-app) |

Kugusa Ghairi katika kidirisha au kichaguzi si kosa. Mwito hurudisha `None` katika Python na `null` katika Node, kwa hivyo kagua hilo.

<a id="permission-denied"></a>

## `permission-denied`: ulikataa

iOS huuliza mara moja kabla Cove haijatumia vitu vya faragha: kalenda zako, vikumbusho, anwani, picha, mahali, kamera, maikrofoni na kadhalika. Ukiwa uligusa Usiruhusu, kila mwito wa baadaye hushindwa na `permission-denied`, na iOS haiulizi tena.

Ili kurekebisha, fungua programu ya Mipangilio, nenda kwenye **Programu › Cove**, na uwashe ruhusa hiyo. Kisha endesha hati tena.

> Ruhusa huulizwa tu wakati Cove imefunguliwa kwenye skrini. Endesha hati mpya mara moja ndani ya Cove na ujibu maswali kabla ya kuianzisha kutoka kwa wijeti au mkato.

<a id="terminal-approval"></a>

## Terminal inauliza "Allow terminal programs to use …?"

Programu yoyote ya Linux inaweza kuendeshwa kwenye terminal ya Cove, zikiwemo programu ulizosakinisha. Kwa hivyo mara ya kwanza programu ya terminal inaposoma aina moja ya data ya faragha kwa `cove call`, kama vile kalenda yako, Cove hukuuliza mara moja. Jibu lako huhifadhiwa kwa aina hiyo ya data.

- Hati za Python na Node ndani ya Cove (`python3`, `node`, kitufe cha Endesha) haziulizi. Programu zingine za terminal pekee ndizo huuliza.
- Tazama majibu yako: `cove call app.terminalAccess.list`.
- Badilisha uamuzi wako: `cove call app.terminalAccess.reset` husahau kila jibu, kwa hivyo utaulizwa tena wakati ujao. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` husahau moja tu.

Ikiwa ulikataa, mwito hushindwa na `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove haiko kwenye skrini

Baadhi ya njia huonyesha kitu: tahadhari, orodha, vichaguzi, kamera, karatasi ya kushiriki. Zingine huhitaji Cove iwe kwenye skrini kwa sababu zingine, kama vile mahali ulipo sasa au kusoma ubao wa kunakili. Zinafanya kazi tu wakati Cove imefunguliwa.

Hati zinazoanzishwa kutoka kwa kitufe cha wijeti, hati ya kuonyesha upya wijeti au kitendo cha Mikato ambacho hakifungui Cove huendeshwa bila dirisha. Hapo njia hizi hushindwa na `needs-foreground`.

- Endesha hati ndani ya Cove badala yake, kwa ▶ au kwenye terminal.
- Katika Mikato, tumia **Run Command in Cove**: hufungua Cove kwanza.
- Au kagua kwanza na ufanye kitu tulivu zaidi, kama vile arifa. `app.capabilities.get` hukuambia kinachofanya kazi sasa hivi. Tazama [Mbele na nyuma](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: kifaa hiki hakiwezi kufanya hivyo

Njia ipo, lakini kifaa hiki au toleo hili la iOS haliwezi kufanya hivyo. Sababu za kawaida:

- Kifaa hakina maunzi: iPad haiwezi kusoma lebo za NFC au kucheza mitetemo, na kiigaji hakina kamera.
- iOS ni ya zamani sana: AI kwenye kifaa (`ai.local`), tafsiri (`ai.translate`) na kengele (`pim.alarm`) zinahitaji iOS 26 au mpya zaidi.
- Mipangilio imezimwa: AI kwenye kifaa inahitaji Apple Intelligence iwe imewashwa katika Mipangilio.
- Hakuna intaneti: hali ya hewa na ramani zinaihitaji.

Andika `cove methods` kwenye terminal ili kuona kila njia na kama inafanya kazi kwenye kifaa hiki sasa hivi. Katika hati, `app.capabilities.get` hutoa orodha hiyo hiyo, pamoja na sababu. [Mifano](examples.md) huruka kipengele kinachokosekana kwa ujumbe mfupi, kwa hivyo unaweza kunakili jinsi inavyofanya.

<a id="timeout"></a>

## `timeout`: ilichukua muda mrefu sana

Kila njia ina kikomo cha muda, ili hati isisubiri milele. Tahadhari na vichaguzi husubiri hadi dakika kumi kwa ajili yako; miito mingine mingi husubiri sekunde 30. Ukurasa wa kila njia katika marejeleo unaeleza kikomo chake.

- Jaribu tena: mtandao wa polepole au kifaa chenye shughuli nyingi mara nyingi ndiyo sababu.
- Kurasa za wavuti (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` na upakuaji wa iCloud huchukua kigezo cha `timeout`: zipe sekunde zaidi.

<a id="invalid-input"></a>

## `invalid-input`: thamani si sahihi

Kigezo kinakosekana, kimeandikwa vibaya, au ni cha aina isiyo sahihi (maandishi mahali pa nambari). Kagua haya kwanza:

- Majina: Python hutumia mistari ya chini (`start_date`), Node hutumia camelCase katika kitu kimoja (`{ startDate }`), na terminal hutumia majina yale yale kama Node, katika JSON.
- Tarehe ni maandishi kama vile `2026-12-15` au `2026-12-15T09:30`.
- Kwenye terminal, weka JSON ndani ya alama za nukuu moja: `cove call ui.toast '{"text":"Hi"}'`.

Ujumbe wa kosa hutaja kigezo husika. Ukurasa wa kila njia katika [marejeleo](reference/index.md) huorodhesha vigezo vyake.

## Arifa hazionekani

- Huenda arifa zimezimwa kwa Cove. Kagua Mipangilio › Programu › Cove › Arifa, au endesha `cove call extension.notification.getStatus`.
- Umakini, kama vile Usisumbue au Kulala, unaweza kuzificha.
- Arifa yenye `delay` au `date` huja baadaye. `extension.notification.getPending` huorodhesha zile zinazosubiri.
- Kutuma tena kwa `id` ile ile hubadilisha ile ya awali badala ya kuongeza nyingine.

<a id="files"></a>

## Faili zangu ziko wapi?

Faili ambazo SDK inakutengenezea, kama vile picha ulizochagua, skani, rekodi na picha za skrini za kurasa za wavuti, huenda kwenye folda inayoitwa `Cove SDK` katika folda ya nyumbani ya terminal: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` na kadhalika. Njia hurudisha njia kamili ya kila faili, na njia hiyo hufanya kazi katika Python, Node na terminal.

Programu ya Faili haionyeshi folda hii. Ili kuhifadhi faili, ihamishe hadi kwenye folda ya Cove au mradi, au mruhusu mtu aihifadhi kwa `data.fileExport.save`. Futa faili ambazo huzihitaji tena.

Unapotoa njia ya faili kwa njia fulani, njia kamili ndiyo salama zaidi. Njia husika zimeelezwa katika [Faili na njia](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, au "No module named cove"

Moduli ya `cove` hufanya kazi tu ndani ya Cove kwenye iPhone na iPad.

- Kwenye kompyuta, haiwezi kufanya kazi: hakuna kifaa cha kuwasiliana nacho. Andika hati kwenye kompyuta, kisha uiendeshe ndani ya Cove.
- Usifanye `pip install cove` au `npm install cove`. Hizo ni vifurushi vya watu wengine vyenye jina lile lile. Moduli ya Cove yenyewe tayari ipo.
- Kwenye terminal ya Cove, `node-linux` ya Linux haina moduli hiyo (`python3-linux` inayo). Tumia `python3` au `node` ya Cove, au `cove call` kutoka kwa programu nyingine yoyote ya Linux.

## Bado umekwama?

- Endesha `cove methods` na `cove call app.capabilities.get` na uangalie kile zinachosema kuhusu njia hiyo.
- Jaribu [mfano](examples.md) unaolingana. Ukifanya kazi, ulinganishe na hati yako.
- Tuulize: [Usaidizi](https://coveide.app/support/).
