# Cove SDK

Yenza i-iPhone noma i-iPad yakho yenze izinto ngemigqa embalwa yekhodi: isikhumbuzo njalo ekuseni, i-widget enenkinobho, noma umbhalo osesithombeni. I-Cove SDK yakhelwe ngaphakathi ku-Cove. Akukho okumele ukufake, isebenza ungaxhunyiwe ku-inthanethi, futhi iyafana ku-Python, i-Node ne-terminal.

## Ongakwenza

Ngayinye yalezi iyindlela emfushane enesikripthi esiphelele, esilungele ukukopishelwa.

- **[I-widget enenkinobho](guides/water-widget.md)**: Bala izingilazi zamanzi ku-Home Screen yakho, ngaphandle kokuvula i-Cove.
- **[Usuku lwakho esazisweni esisodwa](guides/morning-agenda.md)**: Imicimbi yanamuhla evela ekhalendeni lakho, njalo ekuseni.
- **[Umbhalo osesithombeni](guides/photo-ocr.md)**: Khetha isithombe bese ukopisha umbhalo okuso.
- **[Finyeza okukopishile](guides/summarize-clipboard.md)**: I-AI ka-Apple esedivayisini, mahhala futhi iyimfihlo.
- **[Gcina ikhasi lewebhu](guides/save-web-page.md)**: Gcina noma iyiphi i-athikili njenge-Markdown ehlanzekile.
- **[I-Safari ne-Share Sheet](guides/safari-and-share.md)**: Qalisa izikripthi zomsebenzisi ku-Safari bese uthumela amakhasi, umbhalo noma izithombe ku-Cove.
- **[Kuqalise nge-Shortcuts noma i-Siri](guides/shortcuts.md)**: Faka okokufaka bese uthola umphumela emuva.
- **[Ngikuphi, nesimo sezulu](guides/location-weather.md)**: Ikheli lakho, isibikezelo sezulu nekhofi eliseduze.
- **[Izibonelo esezilungile](examples.md)**: Sezikhona kakade kudivayisi yakho. Vula esisodwa bese ucindezela u-Run.

## Isikripthi sakho sokuqala

Lokhu kuthatha ngaphansi komzuzu. Vula i-Cove, yenza ifayela elisha elibizwa nge-`hello.py` (noma `hello.mjs` ku-Node), bese unamathisela lokhu:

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

Cindezela u-▶ (Run) phezulu ngakwesokudla somhleli. Okokuqala, i-iOS iyabuza ukuthi i-Cove ingathumela yini izaziso: thepha u-Allow. Kuvela isaziso, bese idivayisi yakho ithi sawubona.

Yilokho kuphela ukubiza i-SDK: igama, elinjengo-`notify`, namanani ambalwa, njengesihloko. [Ukuqalisa](getting-started.md) kuqhubekela phambili ngesinyathelo esisodwa, ngombuzo nempendulo.

## Engakwenza

- Izaziso, ama-widget e-Home Screen, i-Live Activities kanye nosesho lwe-Spotlight.
- Amakhalenda akho, izikhumbuzo noxhumana nabo, indawo yakho, amamephu, ama-alamu nezibali-sikhathi, isimo sezulu kanye ne-Health.
- Izithombe nekhamera, ukufunda umbhalo namakhodi e-QR, ukukhuluma nokulalela, ukudlala nokuqopha umsindo.
- I-clipboard, i-Keychain yamaphasiwedi nokhiye, isikhethi samafayela kanye ne-iCloud Drive.
- Izexwayiso, izinhlu, izikhethi zosuku, ukubuka kuqala amafayela namakhasi ewebhu, esikrinini.
- I-Shortcuts ne-Siri, izixhumanisi eziqalisa izikripthi zakho, kanye ne-AI ka-Apple esedivayisini nokuhumusha.

Konke kusebenza kudivayisi yakho. I-Cove ayinayo iseva phakathi: ikhalenda lakho, izithombe nendawo akusoze kwashiya i-iPhone noma i-iPad yakho ngaphandle kokuba isikripthi sakho sizithumele ndawana thize.

## Amagama ozowabona

- **Indlela (Method)**: into eyodwa engazenziwa yi-SDK, njenge-`pim.calendar.getEvents` (ukufunda imicimbi yekhalenda). Ingxenye engaphambi kwechashaza lokugcina iyiqembu layo: `pim` yedatha yomuntu siqu, `media` yezithombe nomsindo, njalo njalo.
- **Ipharamitha (Parameter)**: inani olinika indlela, njenge-`title` yesaziso.
- **Imvume (Permission)**: i-iOS ikubuza kanye ngaphambi kokuba i-Cove ikwazi ukusebenzisa ikhalenda lakho, izithombe, indawo nezinye izinto eziyimfihlo. Ungashintsha impendulo yakho kamuva ku-Settings › Apps › Cove.
- **I-JSON**: indlela elula yokubhala idatha njengombhalo, njenge-`{"title": "Hi"}`. I-terminal iyisebenzisela amapharamitha nemiphumela.
- **I-Promise ne-await**: ku-Node, ukubiza kubuyisela i-Promise, okusho ukuthi "impendulo iza kamuva kancane". Bhala u-`await` phambi kokubiza ukuze uyilinde.

## Okulandelayo

- [Ukuqalisa](getting-started.md): izikripthi zakho zokuqala ku-Python, i-Node ne-terminal, isinyathelo ngesinyathelo.
- [Izibonelo](examples.md): izikripthi esezilungile, okwenziwa yileyo naleyo nendlela yokuyivula.
- [Uma kukhona okungahambi kahle](troubleshooting.md): wonke amaphutha ngamagama alula, nokumele ukwenze.
- [Sebenzisa nabasizi be-AI](ai-assistants.md): vumela i-ChatGPT, i-Claude, i-Codex noma i-Cursor ikubhalele izikripthi ze-Cove.
- [Imiqondo](concepts.md): ukuthi ukubiza, izimvume, ingemuva namafayela kusebenza kanjani.
- [Ukusuka ku-Scriptable](from-scriptable.md): yonke i-API ye-Scriptable nokumele ukusebenzise ku-Cove esikhundleni sayo.
- [Ukusuka ku-Pythonista](from-pythonista.md): amamojula e-Pythonista ku-Cove, okusebenzayo nokungasebenzi.
- [Iphakheji ye-Python ka-Apple (apple_fm_sdk)](apple-foundation-models.md): iphakheji esemthethweni ka-Apple yemodeli yayo esedivayisini, eyakhelwe ku-Cove: izingxoxo, ukusakaza namathuluzi, ngekhodi efanayo neku-Mac.
- [Inkomba](reference/index.md): yonke indlela, nokusetshenziswa kwayo ku-Python, i-Node ne-terminal kanye nesibonelo.

Ukuze uvule le mibhalo usuka ku-Cove, qalisa u-**Cove SDK: Open Documentation** kumenyu ye-Help, noma ku-Command Palette (uhlu oluseshekayo lwayo yonke imiyalo ye-Cove; ⇧⌘P kukhibhodi). Iyivula kule webhusayithi ngolimi lwakho. Ikhophi yesiNgisi yakhelwe ngaphakathi ku-Cove lapho ungaxhunyiwe ku-inthanethi.
