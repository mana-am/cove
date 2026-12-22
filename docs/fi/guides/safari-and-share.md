# Suorita skriptejä Safarista ja jakovalikosta

Cove sisältää kaksi iOS-laajennusta: **Safari-laajennuksen** (verkkosivuja muokkaaville käyttäjäskripteille ja nykyistä sivua käsitteleville Cove-skripteille) sekä **Jakolaajennuksen** (tekstin, linkkien, kuvien ja tiedostojen lähettämiseen mistä tahansa apista skripteillesi).

## Missä skriptit sijaitsevat

Tallenna skriptit kahteen kansioon Cove-kansion juureen (Tiedostot-apissa iPhonessani/iPadissani › Cove):

- `Safari Scripts`: Safarin skriptit (`*.user.js`-sivuskriptit sekä `.py`-, `.mjs`-, `.js`-, `.ts`- ja `.sh`-muotoiset Cove-skriptit).
- `Share Scripts`: iOS:n jakovalikossa näytettävät Cove-skriptit.

Aina kun poistut Covesta, Cove kopioi skriptiluettelon ja `*.user.js`-tiedostot laajennuksilleen. Voit myös synkronoida `Safari Scripts` -kansion heti ja tarkistaa, mitä laajennus näkee:

```python
import cove
print(cove.extension.safari.get_scripts())
```

```js
import { extension } from 'cove';
console.log(await extension.safari.getScripts());
```

```sh
cove call extension.safari.getScripts
```

## Safarin käyttäjäskriptit (`*.user.js`)

`Safari Scripts` -kansiossa oleva `.user.js`-tiedosto ajetaan suoraan Safarissa tavallisilla selaimen rajapinnoilla.

- **Automaattisesti vastaavilla sivustoilla**: lisää `// ==UserScript==` -otsake, jossa on `@match` tai `@include` (sekä valinnaisesti `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Tarvittaessa valikosta**: jätä `@match` ja `@include` pois. Skripti ajetaan vain, kun valitset sen Safarin laajennusvalikosta, ja sen `return`-arvo näytetään valikossa.
- **Siirto Coveen**: sivuskripti ei voi käyttää laitteen rajapintoja suoraan, joten kutsu cove.run('script.py', data) avataksesi Coven ja ajaaksesi `Safari Scripts` -kansiossa olevan Cove-skriptin nykyisellä sivulla ja omalla `data`-lisätiedollasi.

Tallenna tämä nimellä `Safari Scripts/reading_mode.user.js`:

```js
// ==UserScript==
// @name        Reading mode
// @description Easier-to-read Wikipedia articles
// @match       *://*.wikipedia.org/wiki/*
// @exclude     *://*.wikipedia.org/wiki/Special:*
// @run-at      document-end
// ==/UserScript==

const style = document.createElement('style');
style.textContent = '#mw-content-text { font-size: 1.08em; line-height: 1.7; max-width: 42em; }';
document.head.append(style);

const button = document.createElement('button');
button.textContent = 'Save in Cove';
button.style.cssText = 'position:fixed;right:12px;bottom:16px;z-index:2147483647;padding:8px 12px;border-radius:10px;border:0;background:#0a84ff;color:#fff;font:14px -apple-system,sans-serif';
button.addEventListener('click', () => cove.run('save_from_safari.py', { from: 'reading mode' }));
document.body.append(button);
```

Ota laajennus kerran käyttöön kohdassa **Asetukset › Apit › Safari › Laajennukset › Cove** ja salli se haluamillasi sivustoilla.

## Suorita Cove-skripti nykyisellä Safari-sivulla

Jokainen `Safari Scripts` -kansion `.py`-, `.mjs`-, `.js`-, `.ts`- tai `.sh`-skripti näkyy Safarin sivuvalikon kohdassa **Cove**. Sen valitseminen lähettää sivun URL-osoitteen, otsikon, valitun tekstin, pelkän tekstin ja HTML:n (enintään 1 Mt kutakin) Coveen ja suorittaa skriptin.

Lue sivu funktiolla `extension.safari.getInput` ja lähetä yhteenveto (sekä valinnainen JavaScript, joka ajetaan sivulla palatessasi Safariin) funktiolla `extension.safari.setResult`:

```python
from pathlib import Path
import cove

page = cove.extension.safari.get_input()
if page is None:
    print("Pick this script from Safari's page menu › Cove.")
else:
    out = Path(__file__).resolve().parents[1] / "Web Clips" / "latest.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text(f"# {page['title']}\n\n<{page['url']}>\n\n{page['text']}\n")
    note = f"Saved {len(page['text'].split())} words to Web Clips/latest.md"
    cove.extension.safari.set_result(value=note, js="alert(result);")
```

```js
import { mkdirSync, writeFileSync } from 'node:fs';
import { extension } from 'cove';

const page = await extension.safari.getInput();
if (!page) {
  console.log("Pick this script from Safari's page menu › Cove.");
} else {
  const dir = new URL('../Web Clips/', import.meta.url);
  mkdirSync(dir, { recursive: true });
  writeFileSync(new URL('latest.md', dir), `# ${page.title}\n\n<${page.url}>\n\n${page.text}\n`);
  const note = `Saved ${page.text.split(/\s+/).length} words to Web Clips/latest.md`;
  await extension.safari.setResult({ value: note, js: 'alert(result);' });
}
```

## Käsittele jaettuja kohteita mistä tahansa apista (`Share Scripts`)

Tallenna skripti `Share Scripts` -kansioon Cove-kansion juureen ja poistu Covesta kerran, jotta jakolaajennus tunnistaa sen.

1. Napauta Kuvat-, Safari-, Muistiinpanot- tai Tiedostot-apissa **Jaa** › **Cove** (ensimmäisellä kerralla kohdan **Lisää** alla) ja valitse skriptisi.
2. Jakovalikko tallentaa kohteet ja kehottaa avaamaan Coven (iOS:n jakolaajennukset eivät voi vaihtaa appia itsekseen).
3. Avaa Cove: jos aikaa on kulunut alle 5 minuuttia, skripti ajetaan heti; 5 minuutin ja 24 tunnin välillä Cove kysyy ensin.

Lue jaetut kohteet funktiolla `extension.share.getInput`. Jokaisella kohteella on `type` (`"text"`, `"url"`, `"image"` tai `"file"`). Kuvat ja tiedostot kopioidaan kansioon `~/Cove SDK/Shared`:

```python
import cove

items = cove.extension.share.get_input()
if items is None:
    print("Share text, links, photos or files to Cove and pick this script.")
else:
    for item in items:
        if item["type"] == "text":
            print("Text:", item["text"])
        elif item["type"] == "url":
            print("URL:", item["url"])
        else:
            print(item["type"], item["name"], "->", item["path"])
    cove.ui.toast(text=f"Received {len(items)} item(s)", style="success")
```

```js
import { extension, ui } from 'cove';

const items = await extension.share.getInput();
if (!items) {
  console.log('Share text, links, photos or files to Cove and pick this script.');
} else {
  for (const item of items) {
    if (item.type === 'text') console.log('Text:', item.text);
    else if (item.type === 'url') console.log('URL:', item.url);
    else console.log(item.type, item.name, '->', item.path);
  }
  await ui.toast({ text: `Received ${items.length} item(s)`, style: 'success' });
}
```

## Valmiit esimerkit

Coven mukana tulee valmiita esimerkkejä kansiossa **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: muotoilee Wikipedia-artikkelit uudelleen ja lisää Tallenna-painikkeen.
- `Safari Scripts/word_count.user.js`: laskee sanat pyynnöstä Safarin laajennusvalikosta.
- `Safari Scripts/page_to_markdown.py`: tallentaa nykyisen Safari-sivun ja valinnan Markdown-muodossa ja näyttää ilmoituksen Safarissa.
- `Share Scripts/share_inbox.py`: lisää jaetut tekstit, linkit, kuvat ja tiedostot tiedostoon `Share Inbox/Share Inbox.md`.

Kopioi nämä kaksi kansiota Cove-kansion juureen ja poistu Covesta kerran kokeillaksesi niitä. Tarkemmat tiedot: [extension.safari](../reference/extension.md#extension.safari.getInput) ja [extension.share](../reference/extension.md#extension.share.getInput).
