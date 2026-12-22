# Cove SDK

Cuir do iPhone nó do iPad ag obair le cúpla líne cóid: meabhrúchán gach maidin, giuirléid le cnaipe, nó an téacs i ngrianghraf. Tá Cove SDK tógtha isteach i Cove. Níl aon rud le suiteáil, oibríonn sé as líne, agus tá sé mar an gcéanna i Python, Node agus sa teirminéal.

## Cad is féidir leat a dhéanamh

Is oideas gairid gach ceann acu seo leis an script iomlán, réidh le cóipeáil.

- **[Giuirléid le cnaipe](guides/water-widget.md)**: Comhair gloiní uisce ó do Scáileán Baile, gan Cove a oscailt.
- **[Do lá in aon fhógra amháin](guides/morning-agenda.md)**: Imeachtaí an lae inniu ó d'fhéilire, gach maidin.
- **[Téacs ó ghrianghraf](guides/photo-ocr.md)**: Roghnaigh grianghraf agus cóipeáil an téacs atá ann.
- **[Déan achoimre ar a bhfuil cóipeáilte agat](guides/summarize-clipboard.md)**: AI ar an ngléas ó Apple, saor in aisce agus príobháideach.
- **[Sábháil leathanach gréasáin](guides/save-web-page.md)**: Coinnigh aon alt mar Markdown glan.
- **[Safari agus an Bhileog Roinnte](guides/safari-and-share.md)**: Rith scripteanna úsáideora i Safari agus seol leathanaigh, téacs nó grianghraif chuig Cove.
- **[Rith ó Aicearraí nó ó Siri é](guides/shortcuts.md)**: Cuir ionchur isteach agus faigh toradh ar ais.
- **[Cá bhfuilim, agus an aimsir](guides/location-weather.md)**: Do sheoladh, an réamhaisnéis agus caife in aice láimhe.
- **[Samplaí réamhdhéanta](examples.md)**: Ar do ghléas cheana féin. Oscail ceann agus brúigh Rith.

## Do chéad script

Ní thógann sé seo ach níos lú ná nóiméad. Oscail Cove, déan comhad nua darbh ainm `hello.py` (nó `hello.mjs` do Node), agus greamaigh é seo:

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

Brúigh ▶ (Rith) ag barr ar dheis an eagarthóra. An chéad uair, fiafraíonn iOS an bhfuil cead ag Cove fógraí a sheoladh: tapáil Ceadaigh. Taispeántar fógra, agus deir do ghléas Dia duit.

Sin a bhfuil i nglao SDK: ainm, mar shampla `notify`, agus cúpla luach, mar shampla an teideal. Téann [Tús a chur leis](getting-started.md) céim amháin eile, le ceist agus freagra.

## Cad is féidir leis a dhéanamh

- Fógraí, giuirléidí Scáileáin Baile, Gníomhaíochtaí Beo agus cuardach Spotlight.
- D'fhéilirí, do mheabhrúcháin agus do theagmhálaithe, do shuíomh, léarscáileanna, aláraim agus lasc-amaí, an aimsir agus Sláinte.
- Grianghraif agus an ceamara, téacs agus cóid QR a léamh, labhairt agus éisteacht, fuaim a sheinm agus a thaifeadadh.
- An gearrthaisce, an Eochairshlabhra le haghaidh pasfhocal agus eochracha, an roghnóir comhad agus iCloud Drive.
- Foláirimh, liostaí, roghnóirí dáta, réamhamhairc comhad agus leathanaigh gréasáin, ar an scáileán.
- Aicearraí agus Siri, naisc a ritheann do scripteanna, agus AI agus aistriúchán ar an ngléas ó Apple.

Ritheann gach rud ar do ghléas. Níl aon fhreastalaí idir eatarthu ag Cove: ní fhágann d'fhéilire, do ghrianghraif ná do shuíomh do iPhone nó do iPad choíche mura seolann do script féin áit éigin iad.

## Focail a fheicfidh tú

- **Modh**: rud amháin is féidir leis an SDK a dhéanamh, mar shampla `pim.calendar.getEvents` (imeachtaí féilire a léamh). Is é an chuid roimh an bponc deireanach a ghrúpa: `pim` do shonraí pearsanta, `media` do ghrianghraif agus d'fhuaim, agus mar sin de.
- **Paraiméadar**: luach a thugann tú do mhodh, mar shampla `title` fógra.
- **Cead**: fiafraíonn iOS díot uair amháin sular féidir le Cove d'fhéilire, do ghrianghraif, do shuíomh agus rudaí príobháideacha eile a úsáid. Is féidir leat do fhreagra a athrú níos déanaí i Socruithe › Aipeanna › Cove.
- **JSON**: bealach simplí chun sonraí a scríobh mar théacs, mar shampla `{"title": "Hi"}`. Úsáideann an teirminéal é le haghaidh paraiméadar agus torthaí.
- **Promise agus await**: i Node, tugann glao Promise ar ais, rud a chiallaíonn "tagann an freagra beagán níos déanaí". Scríobh `await` os comhair an ghlao chun fanacht leis.

## Cá rachaidh tú ina dhiaidh seo

- [Tús a chur leis](getting-started.md): do chéad scripteanna i Python, Node agus sa teirminéal, céim ar chéim.
- [Samplaí](examples.md): na scripteanna réamhdhéanta, cad a dhéanann gach ceann acu agus conas é a oscailt.
- [Nuair a théann rud éigin mícheart](troubleshooting.md): gach earráid i bhfocail shimplí, agus cad ba cheart a dhéanamh.
- [Úsáid le cúntóirí AI](ai-assistants.md): lig do ChatGPT, Claude, Codex nó Cursor scripteanna Cove a scríobh duit.
- [Coincheapa](concepts.md): conas a oibríonn glaonna, ceadanna, an cúlra agus comhaid.
- [Ag teacht ó Scriptable](from-scriptable.md): gach API Scriptable agus cad atá le húsáid i Cove ina áit.
- [Ag teacht ó Pythonista](from-pythonista.md): modúil Pythonista i Cove, cad a oibríonn agus cad nach n-oibríonn.
- [Pacáiste Python Apple (apple_fm_sdk)](apple-foundation-models.md): pacáiste oifigiúil Apple dá mhúnla ar an ngléas, tógtha isteach i Cove: comhráite, sruthú agus uirlisí, leis an gcód céanna is atá ar Mac.
- [Tagairt](reference/index.md): gach modh, le húsáid Python, Node agus teirminéil agus sampla.

Chun na doiciméid seo a oscailt ó Cove, rith **Cove SDK: Open Documentation** ón roghchlár Cabhair, nó ón bPailéad Orduithe (an liosta inchuardaithe d'orduithe uile Cove; ⇧⌘P ar mhéarchlár). Osclaíonn sé ar an suíomh gréasáin seo i do theanga féin iad. Tá cóip Bhéarla tógtha isteach i Cove nuair a bhíonn tú as líne.
