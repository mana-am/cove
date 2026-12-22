# Cove SDK

Láttu iPhone eða iPad gera hluti fyrir þig með örfáum kóðalínum: áminningu á hverjum morgni, græju með hnappi, texta úr mynd. Cove SDK er innbyggt í Cove. Þú þarft ekkert að setja upp, það virkar án nettengingar og er eins í Python, Node og skelinni.

## Það sem þú getur búið til

Hver þessara leiðbeininga er stutt uppskrift með allri skriftunni, tilbúin til að afrita.

- **[Græja með hnappi](guides/water-widget.md)**: Teldu vatnsglös á heimaskjánum án þess að opna Cove.
- **[Dagurinn þinn í einni tilkynningu](guides/morning-agenda.md)**: Viðburðir dagsins úr dagatalinu þínu, á hverjum morgni.
- **[Texti úr mynd](guides/photo-ocr.md)**: Veldu mynd og afritaðu textann úr henni.
- **[Dragðu saman það sem þú afritaðir](guides/summarize-clipboard.md)**: Innbyggð gervigreind Apple á tækinu, ókeypis og með fullu næði.
- **[Vistaðu vefsíðu](guides/save-web-page.md)**: Geymdu hvaða grein sem er sem hreint Markdown.
- **[Safari og deilingarvalmyndin](guides/safari-and-share.md)**: Keyrðu notendaskriftur í Safari og sendu síður, texta eða myndir í Cove.
- **[Keyrðu úr Flýtileiðum eða Siri](guides/shortcuts.md)**: Sendu inntak inn og fáðu niðurstöðu til baka.
- **[Hvar er ég, og hvernig er veðrið](guides/location-weather.md)**: Heimilisfangið þitt, veðurspáin og kaffihús í nágrenninu.
- **[Tilbúin dæmi](examples.md)**: Þegar á tækinu þínu. Opnaðu eitt og ýttu á Keyra.

## Fyrsta skriftan þín

Þetta tekur innan við mínútu. Opnaðu Cove, búðu til nýja skrá sem heitir `hello.py` (eða `hello.mjs` fyrir Node) og límdu þetta inn:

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

Ýttu á ▶ (Keyra) efst til hægri í ritlinum. Í fyrsta skipti spyr iOS hvort Cove megi senda tilkynningar: pikkaðu á Leyfa. Tilkynning birtist og tækið þitt segir halló.

Þetta er allt sem SDK-kall er: nafn, eins og `notify`, og nokkur gildi, eins og titillinn. [Að hefjast handa](getting-started.md) tekur þetta einu skrefi lengra, með spurningu og svari.

## Það sem það getur gert

- Tilkynningar, græjur á heimaskjá, Virkni í rauntíma og Spotlight-leit.
- Dagatölin þín, áminningar og tengiliðir, staðsetning þín, kort, vekjarar og skeiðklukkur, veðrið og Heilsa.
- Myndir og myndavélin, lestur á texta og QR-kóðum, tal og hlustun, spilun og upptaka á hljóði.
- Klippiborðið, Lyklakippan fyrir lykilorð og lykla, skráarvalmyndin og iCloud Drive.
- Viðvaranir, listar, dagsetningarvalmyndir, forskoðun skráa og vefsíður á skjánum.
- Flýtileiðir og Siri, tenglar sem keyra skriftur þínar og innbyggð gervigreind og þýðingar Apple á tækinu.

Allt keyrir á tækinu þínu. Cove hefur engan netþjón á milli: dagatalið þitt, myndirnar og staðsetningin fara aldrei af iPhone eða iPad nema þín eigin skrifta sendi þau eitthvert.

## Orð sem þú munt sjá

- **Aðferð (Method)**: einn hlutur sem SDK-ið getur gert, eins og `pim.calendar.getEvents` (lesa dagatalsviðburði). Hlutinn fyrir framan síðasta punktinn er flokkurinn: `pim` fyrir persónuupplýsingar, `media` fyrir myndir og hljóð og svo framvegis.
- **Breytugildi (Parameter)**: gildi sem þú gefur aðferð, eins og `title` í tilkynningu.
- **Heimild (Permission)**: iOS spyr þig einu sinni áður en Cove getur notað dagatalið þitt, myndir, staðsetningu og aðra persónulega hluti. Þú getur breytt svarinu síðar í Stillingar › Öpp › Cove.
- **JSON**: einföld leið til að skrifa gögn sem texta, eins og `{"title": "Hi"}`. Skelin notar það fyrir breytugildi og niðurstöður.
- **Promise og await**: í Node skilar kall Promise, sem þýðir „svarið kemur örlítið seinna“. Skrifaðu `await` fyrir framan kallið til að bíða eftir því.

## Hvert á að fara næst

- [Að hefjast handa](getting-started.md): fyrstu skriftur þínar í Python, Node og skelinni, skref fyrir skref.
- [Dæmi](examples.md): tilbúnu skriftur, hvað hver gerir og hvernig á að opna hana.
- [Þegar eitthvað fer úrskeiðis](troubleshooting.md): hver villa á mannamáli og hvað á að gera.
- [Notkun með gervigreindaraðstoð](ai-assistants.md): láttu ChatGPT, Claude, Codex eða Cursor skrifa Cove-skriftur fyrir þig.
- [Hugtök](concepts.md): hvernig köll, heimildir, bakgrunnskeyrsla og skrár virka.
- [Ef þú kemur frá Scriptable](from-scriptable.md): öll Scriptable API og hvað á að nota í Cove í staðinn.
- [Ef þú kemur frá Pythonista](from-pythonista.md): einingar Pythonista í Cove, hvað virkar og hvað ekki.
- [Python-pakki Apple (apple_fm_sdk)](apple-foundation-models.md): opinber pakki Apple fyrir innbyggða líkanið á tækinu, innbyggður í Cove: samtöl, streymi og verkfæri, með sama kóða og á Mac.
- [Tilvísun](reference/index.md): hver aðferð, með notkun í Python, Node og skelinni ásamt dæmi.

Til að opna þessi skjöl úr Cove skaltu keyra **Cove SDK: Open Documentation** úr Hjálparvalmyndinni, eða úr skipanavalmyndinni (leitarbæri listinn yfir allar skipanir Cove; ⇧⌘P á lyklaborði). Það opnar þau á þessari vefsíðu á þínu tungumáli. Enskt eintak er innbyggt í Cove þegar þú ert án nettengingar.
