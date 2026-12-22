# Exécuter des scripts depuis Safari et le menu Partager

Cove inclut deux extensions iOS : une **extension Safari** (pour les scripts utilisateur qui modifient les pages web et les scripts Cove qui agissent sur la page active) et une **extension de partage** (pour envoyer du texte, des liens, des photos et des fichiers depuis n’importe quelle app vers vos scripts).

## Emplacement des scripts

Placez vos scripts dans deux dossiers à la racine du dossier de Cove (Sur mon iPhone/iPad › Cove dans l’app Fichiers) :

- `Safari Scripts` : scripts pour Safari (scripts de page `*.user.js` et scripts Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts` : scripts Cove proposés dans le menu Partager d’iOS.

À chaque fois que vous quittez Cove, l’app copie la liste des scripts et les fichiers `*.user.js` vers ses extensions. Vous pouvez aussi synchroniser `Safari Scripts` immédiatement et vérifier ce que voit l’extension :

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

## Scripts utilisateur Safari (`*.user.js`)

Un fichier `.user.js` dans `Safari Scripts` s’exécute directement dans Safari avec les API standard du navigateur.

- **Automatique sur les sites correspondants** : ajoutez un en-tête `// ==UserScript==` avec `@match` ou `@include` (et éventuellement `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **À la demande depuis le menu** : omettez `@match` et `@include`. Le script ne s’exécute que lorsque vous le choisissez dans le menu d’extension de Safari, et ce qu’il `return` s’affiche dans le menu.
- **Passer le relais à Cove** : un script de page ne peut pas utiliser les API de l’appareil directement, appelez donc cove.run('script.py', data) pour ouvrir Cove et exécuter un script Cove dans `Safari Scripts` avec la page active et vos `data` supplémentaires.

Enregistrez ceci sous `Safari Scripts/reading_mode.user.js` :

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

Activez l’extension une fois dans **Réglages › Apps › Safari › Extensions › Cove**, puis autorisez-la sur les sites de votre choix.

## Exécuter un script Cove sur la page Safari active

Tout script `.py`, `.mjs`, `.js`, `.ts` ou `.sh` placé dans `Safari Scripts` apparaît dans le menu de la page de Safari › **Cove**. En le choisissant, l’URL, le titre, le texte sélectionné, le texte brut et le HTML de la page (jusqu’à 1 Mo chacun) sont envoyés à Cove et le script s’exécute.

Lisez la page avec `extension.safari.getInput`, et envoyez un résumé (ainsi qu’un éventuel code JavaScript à exécuter dans la page à votre retour dans Safari) avec `extension.safari.setResult` :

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

## Traiter les éléments partagés depuis n’importe quelle app (`Share Scripts`)

Placez un script dans `Share Scripts` à la racine du dossier de Cove, puis quittez Cove une fois pour que l’extension de partage le détecte.

1. Dans Photos, Safari, Notes ou Fichiers, touchez **Partager** › **Cove** (sous **Plus** la première fois) et choisissez votre script.
2. Le menu Partager enregistre les éléments et vous invite à ouvrir Cove (les extensions de partage iOS ne peuvent pas changer d’app d’elles-mêmes).
3. Ouvrez Cove : si moins de 5 minutes se sont écoulées, votre script s’exécute aussitôt ; entre 5 minutes et 24 heures, Cove vous demande confirmation.

Lisez les éléments partagés avec `extension.share.getInput`. Chaque élément possède un `type` (`"text"`, `"url"`, `"image"` ou `"file"`). Les images et les fichiers sont copiés dans `~/Cove SDK/Shared` :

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

## Exemples prêts à l’emploi

Cove fournit des exemples complets dans **Examples › cove-sdk** :

- `Safari Scripts/reading_mode.user.js` : remet en forme les articles Wikipédia et ajoute un bouton Enregistrer.
- `Safari Scripts/word_count.user.js` : compte les mots à la demande depuis le menu d’extension de Safari.
- `Safari Scripts/page_to_markdown.py` : enregistre la page Safari active et la sélection en Markdown, puis affiche une notification dans Safari.
- `Share Scripts/share_inbox.py` : ajoute le texte, les liens, les photos et les fichiers partagés dans `Share Inbox/Share Inbox.md`.

Copiez ces deux dossiers à la racine du dossier de Cove et quittez Cove une fois pour les essayer. Tous les détails : [extension.safari](../reference/extension.md#extension.safari.getInput) et [extension.share](../reference/extension.md#extension.share.getInput).
