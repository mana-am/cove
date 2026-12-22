# Cove SDK

Bëni që iPhone ose iPad juaj të kryejë veprime me pak rreshta kodi: një kujtesë çdo mëngjes, një widget me buton, tekstin në një foto. Cove SDK është i integruar në Cove. Nuk ka asgjë për të instaluar, punon jashtë linje dhe është i njëjtë në Python, Node dhe terminal.

## Çfarë mund të krijoni

Secila prej këtyre është një recetë e shkurtër me të gjithë skriptin, gati për ta kopjuar.

- **[Një widget me buton](guides/water-widget.md)**: Numëroni gotat e ujit nga Ekrani bazë, pa hapur Cove.
- **[Dita juaj në një njoftim](guides/morning-agenda.md)**: Ngjarjet e sotme nga kalendari juaj, çdo mëngjes.
- **[Tekst nga një foto](guides/photo-ocr.md)**: Zgjidhni një foto dhe kopjoni tekstin në të.
- **[Përmblidhni atë që kopjuat](guides/summarize-clipboard.md)**: IA-ja e Apple në pajisje, falas dhe private.
- **[Ruani një faqe uebi](guides/save-web-page.md)**: Ruani çdo artikull si Markdown të pastër.
- **[Safari dhe Share Sheet](guides/safari-and-share.md)**: Ekzekutoni skripte përdoruesi në Safari dhe dërgoni faqe, tekst ose foto te Cove.
- **[Ekzekutojeni nga Shortcuts ose Siri](guides/shortcuts.md)**: Kaloni të dhëna hyrëse dhe merrni një rezultat mbrapsht.
- **[Ku jam dhe moti](guides/location-weather.md)**: Adresa juaj, parashikimi i motit dhe kafenetë aty pranë.
- **[Shembuj të gatshëm](examples.md)**: Tashmë në pajisjen tuaj. Hapni një dhe shtypni Run.

## Skripti juaj i parë

Kjo zgjat më pak se një minutë. Hapni Cove, krijoni një skedar të ri të quajtur `hello.py` (ose `hello.mjs` për Node) dhe ngjitni këtë:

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

Shtypni ▶ (Run) në këndin e sipërm djathtas të editorit. Herën e parë, iOS pyet nëse Cove mund të dërgojë njoftime: prekni Allow. Shfaqet një njoftim dhe pajisja juaj thotë përshëndetje.

Kaq është një thirrje SDK: një emër, si `notify`, dhe disa vlera, si titulli. [Hapat e parë](getting-started.md) shkon një hap më tej, me një pyetje dhe një përgjigje.

## Çfarë mund të bëjë

- Njoftime, widget-e në Ekranin bazë, Aktivitetet Live dhe kërkimi Spotlight.
- Kalendarët, kujtesat dhe kontaktet tuaja, vendndodhja, hartat, alarmet dhe kohëmatësit, moti dhe Health.
- Fotot dhe kamera, leximi i tekstit dhe kodeve QR, të folurit dhe të dëgjuarit, luajtja dhe regjistrimi i zërit.
- Kujtesa e fragmenteve, Keychain për fjalëkalime dhe çelësa, përzgjedhësi i skedarëve dhe iCloud Drive.
- Sinjalizime, lista, përzgjedhës datash, pamje paraprake skedarësh dhe faqe uebi, në ekran.
- Shortcuts dhe Siri, lidhje që ekzekutojnë skriptet tuaja, si dhe IA-ja dhe përkthimi i Apple në pajisje.

Gjithçka ekzekutohet në pajisjen tuaj. Cove nuk ka asnjë server në mes: kalendari, fotot dhe vendndodhja juaj nuk largohen kurrë nga iPhone ose iPad juaj, përveç nëse skripti juaj i dërgon diku.

## Fjalë që do të shihni

- **Metodë**: një veprim që SDK-ja mund ta kryejë, si `pim.calendar.getEvents` (lexo ngjarjet e kalendarit). Pjesa para pikës së fundit është grupi i saj: `pim` për të dhëna personale, `media` për foto dhe zë, e kështu me radhë.
- **Parametër**: një vlerë që i jepni një metode, si `title` i një njoftimi.
- **Leje**: iOS ju pyet një herë para se Cove të mund të përdorë kalendarin, fotot, vendndodhjen dhe gjëra të tjera private. Përgjigjen mund ta ndryshoni më vonë te Settings › Apps › Cove.
- **JSON**: një mënyrë e thjeshtë për të shkruar të dhëna si tekst, si `{"title": "Hi"}`. Terminali e përdor për parametra dhe rezultate.
- **Promise dhe await**: në Node, një thirrje kthen një Promise, që do të thotë "përgjigjja vjen pak më vonë". Shkruani `await` para thirrjes për ta pritur atë.

## Ku të shkoni më tej

- [Hapat e parë](getting-started.md): skriptet tuaja të para në Python, Node dhe terminal, hap pas hapi.
- [Shembujt](examples.md): skriptet e gatshme, çfarë bën secili dhe si ta hapni.
- [Kur diçka shkon keq](troubleshooting.md): çdo gabim me fjalë të thjeshta dhe çfarë të bëni.
- [Përdorimi me asistentët e IA-së](ai-assistants.md): lërini ChatGPT, Claude, Codex ose Cursor të shkruajnë skripte Cove për ju.
- [Konceptet](concepts.md): si funksionojnë thirrjet, lejet, sfondi dhe skedarët.
- [Duke ardhur nga Scriptable](from-scriptable.md): çdo API e Scriptable dhe çfarë të përdorni në Cove në vend të saj.
- [Duke ardhur nga Pythonista](from-pythonista.md): modulet e Pythonista në Cove, çfarë punon dhe çfarë jo.
- [Paketa Python e Apple (apple_fm_sdk)](apple-foundation-models.md): paketa zyrtare e Apple për modelin e saj në pajisje, e integruar në Cove: biseda, transmetim dhe mjete, me të njëjtin kod si në Mac.
- [Referenca](reference/index.md): çdo metodë, me përdorimin në Python, Node dhe terminal, si dhe një shembull.

Për të hapur këtë dokumentacion nga Cove, ekzekutoni **Cove SDK: Open Documentation** nga menyja Help, ose nga Command Palette (lista e kërkueshme e të gjitha komandave të Cove; ⇧⌘P në tastierë). Ai e hap atë në këtë faqe uebi në gjuhën tuaj. Një kopje në anglisht është e integruar në Cove për kur jeni jashtë linje.
