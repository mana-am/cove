# Nuair a théann rud éigin amú

Aimsigh an teachtaireacht a chonaic tú thíos. Míníonn gach cuid cad a chiallaíonn sí i bhfocail shimplí agus cad atá le déanamh faoi.

## Earráidí go hachomair

Nuair nach n-oibríonn glao, stopann do script le hearráid a bhfuil cód gearr aici. Taispeánann Python agus Node `CoveError`, agus priontálann an teirminéal `cove: <code>: <message>`.

| Cód | Cad a chiallaíonn sé | Cad atá le déanamh |
| --- | --- | --- |
| `permission-denied` | Dhiúltaigh tú (nó an té atá ag úsáid na scripte) do chead. | Cuir ar siúl é i Socruithe › Aipeanna › Cove. [Tuilleadh](#permission-denied) |
| `needs-foreground` | Taispeánann an modh rud éigin ar an scáileán, ach níl Cove oscailte. | Oscail Cove agus rith ansin é. [Tuilleadh](#needs-foreground) |
| `capability-unavailable` | Ní féidir leis an ngléas seo nó leis an leagan iOS seo é a dhéanamh. | Seiceáil le `cove methods`. [Tuilleadh](#capability-unavailable) |
| `timeout` | Thóg sé rófhada, mar sin stop Cove é. | Bain triail eile as, nó tabhair níos mó ama dó. [Tuilleadh](#timeout) |
| `invalid-input` | Tá luach a thug tú ar iarraidh, litrithe go mícheart nó den chineál mícheart. | Cuir i gcomparáid le leathanach an mhodha sa tagairt. [Tuilleadh](#invalid-input) |
| `busy` | Tá rud éigin eile á úsáid faoi láthair. | Fan nóiméad agus bain triail eile as. |
| `cancelled` | Stop an clár an glao: Ctrl+C, nó chríochnaigh sé ar dtús. | I Node, `await` gach glao. |
| `unknown-method` | Níl an modh sin ag an leagan seo de Cove. | Seiceáil an litriú, nó nuashonraigh Cove. |
| `native-error` | Thuairiscigh iOS fadhb. | Léigh an teachtaireacht: deir sí cad a dúirt iOS. |
| `needs-app` | Ritheann an script lasmuigh de Cove. | Rith i Cove é. [Tuilleadh](#needs-app) |

Ní earráid é Cealaigh a thapáil i ndialóg nó i roghnóir. Tugann an glao `None` ar ais i Python agus `null` i Node, mar sin seiceáil é.

<a id="permission-denied"></a>

## `permission-denied`: dhiúltaigh tú

Fiafraíonn iOS uair amháin sula bhféadfaidh Cove rudaí príobháideacha a úsáid: do chuid féilirí, meabhrúcháin, teagmhálaithe, grianghraif, suíomh, ceamara, micreafón agus mar sin de. Má thapáil tú Ná Ceadaigh, teipeann ar gach glao ina dhiaidh sin le `permission-denied`, agus ní fhiafraíonn iOS arís.

Chun é a réiteach, oscail an aip Socruithe, téigh go **Aipeanna › Cove**, agus cuir an cead ar siúl. Ansin rith an script arís.

> Ní iarrtar cead ach amháin nuair a bhíonn Cove oscailte ar an scáileán. Rith script nua uair amháin i Cove agus freagair na ceisteanna sula dtosaíonn tú í ó ghiuirléid nó ó aicearra.

<a id="terminal-approval"></a>

## Fiafraíonn an teirminéal "Ceadaigh do chláir theirminéil … a úsáid?"

Is féidir le haon chlár Linux rith i dteirminéal Cove, lena n-áirítear cláir a shuiteáil tú. Mar sin, an chéad uair a léann clár teirminéil cineál amháin sonraí príobháideacha le `cove call`, ar nós d'fhéilire, fiafraíonn Cove díot uair amháin. Coimeádtar do fhreagra don chineál sonraí sin.

- Ní fhiafraíonn scripteanna Python agus Node i Cove (`python3`, `node`, an cnaipe Rith). Ní dhéanann ach cláir theirminéil eile é sin.
- Féach ar do chuid freagraí: `cove call app.terminalAccess.list`.
- Athraigh d'intinn: déanann `cove call app.terminalAccess.reset` dearmad ar gach freagra, mar sin fiafraítear díot arís an chéad uair eile. Ní dhéanann `cove call app.terminalAccess.reset '{"kind":"calendar"}'` dearmad ach ar cheann amháin.

Má dúirt tú nach ea, teipeann ar an nglao le `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: níl Cove ar an scáileán

Taispeánann roinnt modhanna rud éigin: foláirimh, liostaí, roghnóirí, an ceamara, an bhileog chomhroinnte. Teastaíonn Cove ar an scáileán ó chuid eile ar chúiseanna eile, ar nós do shuímh reatha nó an ghearrthaisce a léamh. Ní oibríonn siad ach nuair a bhíonn Cove oscailte.

Ritheann scripteanna a thosaítear ó chnaipe giuirléide, ó script athnuachana giuirléide nó ó ghníomh Aicearraí nach n-osclaíonn Cove gan fhuinneog. Ansin teipeann ar na modhanna seo le `needs-foreground`.

- Rith an script i Cove ina ionad sin, le ▶ nó sa teirminéal.
- In Aicearraí, úsáid **Rith Ordú i Cove**: osclaíonn sé Cove ar dtús.
- Nó seiceáil ar dtús agus déan rud éigin níos ciúine, ar nós fógra. Insíonn `app.capabilities.get` duit cad a oibríonn faoi láthair. Féach [Tulra agus cúlra](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: ní féidir leis an ngléas seo é a dhéanamh

Tá an modh ann, ach ní féidir leis an ngléas seo nó leis an leagan iOS seo é a dhéanamh. Cúiseanna coitianta:

- Tá an crua-earra in easnamh ar an ngléas: ní féidir le iPad clibeanna NFC a léamh ná patrúin haptaice a sheinm, agus níl aon cheamara ag an insamhlóir.
- Tá iOS ró-shean: teastaíonn iOS 26 nó níos déanaí ó AI ar an ngléas (`ai.local`), aistriúchán (`ai.translate`) agus aláraim (`pim.alarm`).
- Tá socrú múchta: teastaíonn Apple Intelligence ar siúl i Socruithe ó AI ar an ngléas.
- Níl aon idirlíon ann: teastaíonn sé ón aimsir agus ó léarscáileanna.

Clóscríobh `cove methods` sa teirminéal chun gach modh a fheiceáil agus an oibríonn sé ar an ngléas seo faoi láthair. I script, tugann `app.capabilities.get` an liosta céanna, leis an gcúis. Scippíonn na [samplaí](examples.md) gné atá ar iarraidh le teachtaireacht ghearr, ionas gur féidir leat an bealach a dhéanann siad é a chóipeáil.

<a id="timeout"></a>

## `timeout`: thóg sé rófhada

Tá teorainn ama ag gach modh, ionas nach bhfanann script go deo. Fanann foláirimh agus roghnóirí suas le deich nóiméad ort; fanann formhór na nglaonna eile 30 soicind. Deir leathanach gach modha sa tagairt a theorainn.

- Bain triail eile as: is minic gur líonra mall nó gléas gnóthach is cúis leis.
- Glacann leathanaigh ghréasáin (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` agus íoslódálacha iCloud paraiméadar `timeout`: tabhair níos mó soicindí dóibh.

<a id="invalid-input"></a>

## `invalid-input`: tá luach mícheart

Tá paraiméadar ar iarraidh, litrithe go mícheart, nó den chineál mícheart (téacs áit a bhfuil uimhir ag teastáil). Seiceáil iad seo ar dtús:

- Ainmneacha: úsáideann Python fostríocanna (`start_date`), úsáideann Node camelCase in aon réad amháin (`{ startDate }`), agus úsáideann an teirminéal na hainmneacha céanna le Node, i JSON.
- Is téacs iad dátaí ar nós `2026-12-15` nó `2026-12-15T09:30`.
- Sa teirminéal, cuir an JSON i gcomharthaí athfhriotail singile: `cove call ui.toast '{"text":"Hi"}'`.

Ainmníonn an teachtaireacht earráide an paraiméadar. Liostaíonn leathanach gach modha sa [tagairt](reference/index.md) a pharaiméadair.

## Ní thaispeánann fógraí

- D'fhéadfadh fógraí a bheith múchta do Cove. Seiceáil Socruithe › Aipeanna › Cove › Fógraí, nó rith `cove call extension.notification.getStatus`.
- D'fhéadfadh Fócas, ar nós Ná Cuir Isteach nó Codladh, iad a cheilt.
- Tagann fógra le `delay` nó `date` níos déanaí. Liostaíonn `extension.notification.getPending` na cinn atá fós ag fanacht.
- Má sheolann tú arís leis an `id` céanna, cuirtear in áit an chinn roimhe é seachas ceann eile a chur leis.

<a id="files"></a>

## Cá bhfuil mo chuid comhad?

Téann comhaid a dhéanann an SDK duit, ar nós grianghraif a roghnaigh tú, scantaí, taifeadtaí agus seatanna scáileáin de leathanaigh ghréasáin, chuig fillteán darb ainm `Cove SDK` i bhfillteán baile an teirminéil: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` agus mar sin de. Tugann modhanna conair iomlán gach comhaid ar ais, agus oibríonn an chonair sin i Python, Node agus sa teirminéal.

Ní thaispeánann an aip Comhaid an fillteán seo. Chun comhad a choinneáil, bog isteach i bhfillteán Cove nó i dtionscadal é, nó lig don duine é a shábháil le `data.fileExport.save`. Scrios comhaid nach dteastaíonn uait a thuilleadh.

Nuair a thugann tú conair chomhaid do mhodh, is í conair iomlán is sábháilte. Mínítear conairí coibhneasta in [Comhaid agus conairí](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, nó "No module named cove"

Ní oibríonn an modúl `cove` ach taobh istigh de Cove ar iPhone agus iPad.

- Ar ríomhaire, ní féidir leis oibriú: níl aon ghléas ann le labhairt leis. Scríobh an script ar an ríomhaire, ansin rith i Cove í.
- Ná rith `pip install cove` ná `npm install cove`. Is pacáistí daoine eile iad sin leis an ainm céanna. Tá modúl Cove féin ann cheana féin.
- I dteirminéal Cove, níl sé ag `node-linux` an Linux (tá sé ag `python3-linux`). Úsáid `python3` nó `node` de chuid Cove, nó `cove call` ó aon chlár Linux eile.

## Fós i bhfostú?

- Rith `cove methods` agus `cove call app.capabilities.get` agus féach ar a ndeir siad faoin modh.
- Bain triail as an [sampla](examples.md) comhoiriúnach. Má oibríonn sé, cuir i gcomparáid le do script é.
- Fiafraigh dínn: [Tacaíocht](https://coveide.app/support/).
