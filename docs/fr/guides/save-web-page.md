# Enregistrer une page web en Markdown

`web.evaluate` charge une page en arrière-plan et y exécute votre JavaScript ; un petit script transforme l'article en Markdown, et votre script Python ou Node l'enregistre dans un fichier.

## Ce que vous allez créer

`save_page.py https://example.com/post` crée `Clippings/<page title>.md` dans le dossier de Cove : le titre, l'adresse ainsi que les titres, paragraphes, listes, liens et blocs de code de l'article.

Pour exécuter un script directement depuis le menu d'extensions de Safari ou la feuille de partage d'iOS sans raccourci, consultez [Exécuter des scripts depuis Safari et la feuille de partage](safari-and-share.md). Voici ci-dessous la méthode avec un raccourci lorsque vous souhaitez que `web.evaluate` récupère un lien en arrière-plan.

## Ce dont vous avez besoin

- Cove sur iPhone ou iPad, et une connexion réseau.
- Aucune autorisation.

## Le script de page

`web.evaluate` exécute le JavaScript comme le corps d'une fonction asynchrone dans la page chargée, et renvoie ce qu'elle retourne avec `return`. Enregistrez ceci sous `Scripts/page-to-markdown.js` ; les scripts Python et Node l'utilisent tous les deux.

```js
const root = document.querySelector('article') || document.querySelector('main') || document.body;
const skip = new Set(['SCRIPT', 'STYLE', 'NAV', 'FOOTER', 'HEADER', 'ASIDE', 'NOSCRIPT', 'FORM']);
const tick = String.fromCharCode(96);

function inline(node) {
  let out = '';
  for (const child of node.childNodes) {
    if (child.nodeType === Node.TEXT_NODE) { out += child.textContent.replace(/\s+/g, ' '); continue; }
    if (child.nodeType !== Node.ELEMENT_NODE || skip.has(child.tagName)) continue;
    const text = inline(child);
    if (child.tagName === 'A' && child.href) out += '[' + text.trim() + '](' + child.href + ')';
    else if (child.tagName === 'STRONG' || child.tagName === 'B') out += '**' + text + '**';
    else if (child.tagName === 'EM' || child.tagName === 'I') out += '*' + text + '*';
    else if (child.tagName === 'CODE') out += tick + child.textContent + tick;
    else if (child.tagName === 'BR') out += '\n';
    else out += text;
  }
  return out;
}

function block(node, lines) {
  for (const child of node.children) {
    const tag = child.tagName;
    if (skip.has(tag)) continue;
    if (/^H[1-6]$/.test(tag)) lines.push('#'.repeat(Number(tag[1])) + ' ' + inline(child).trim());
    else if (tag === 'P') lines.push(inline(child).trim());
    else if (tag === 'UL' || tag === 'OL') {
      [...child.children].forEach((li, i) => lines.push((tag === 'OL' ? (i + 1) + '. ' : '- ') + inline(li).trim()));
    } else if (tag === 'PRE') lines.push(tick.repeat(3) + '\n' + child.textContent.trimEnd() + '\n' + tick.repeat(3));
    else if (tag === 'IMG' && child.src) lines.push('![' + (child.alt || '') + '](' + child.src + ')');
    else block(child, lines);
  }
  return lines;
}

return { title: document.title, url: location.href, markdown: block(root, []).filter((l) => l.trim()).join('\n\n') };
```

Il est volontairement court. Les pages qui se construisent avec JavaScript peuvent nécessiter `wait_for` (Python) ou `waitFor` (Node) : un sélecteur CSS à attendre avant que le script ne s'exécute.

<a id="in-python"></a>

## Le script en Python

Enregistrez-le sous `Scripts/save_page.py`.

```python
import re
import sys
from pathlib import Path

import cove

here = Path(__file__).parent
url = sys.argv[1] if len(sys.argv) > 1 else cove.shortcuts.get_input()
if not url:
    url = cove.ui.prompt(title="Save which page?", fields=[{"placeholder": "https://", "keyboard": "url"}])
if not url:
    sys.exit("No page given.")

page = cove.web.evaluate(url=url.strip(), script=(here / "page-to-markdown.js").read_text(), timeout=60)

name = re.sub(r"[^\w\- ]+", "", page["title"]).strip()[:80] or "page"
folder = here.parent / "Clippings"
folder.mkdir(exist_ok=True)
path = folder / f"{name}.md"
path.write_text(f"# {page['title']}\n\n<{page['url']}>\n\n{page['markdown']}\n")

print(path)
cove.shortcuts.set_output(value=str(path))
```

La page provient, dans l'ordre : du premier argument, de l'entrée d'un raccourci ou d'une question à l'écran. `ui.prompt` renvoie `None` lorsque vous touchez Annuler.

Si vous préférez les outils propres à Python, `cove.web.get_html(url=...)` renvoie le HTML de la page après l'exécution de son JavaScript, et Beautiful Soup (préinstallé) peut l'analyser.

<a id="in-node"></a>

## Le script en Node

Enregistrez-le sous `Scripts/save-page.mjs`.

```js
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { shortcuts, ui, web } from 'cove';

const here = new URL('./', import.meta.url);
let url = process.argv[2] ?? (await shortcuts.getInput());
if (!url) url = await ui.prompt({ title: 'Save which page?', fields: [{ placeholder: 'https://', keyboard: 'url' }] });
if (!url) {
  console.error('No page given.');
  process.exit(1);
}

const script = readFileSync(new URL('page-to-markdown.js', here), 'utf8');
const page = await web.evaluate({ url: url.trim(), script, timeout: 60 });

const name = page.title.replace(/[^\w\- ]+/g, '').trim().slice(0, 80) || 'page';
const folder = new URL('../Clippings/', here);
mkdirSync(folder, { recursive: true });
const path = new URL(encodeURIComponent(name) + '.md', folder);
writeFileSync(path, `# ${page.title}\n\n<${page.url}>\n\n${page.markdown}\n`);

console.log(decodeURIComponent(path.pathname));
await shortcuts.setOutput({ value: decodeURIComponent(path.pathname) });
```

## L'exécuter

Dans le terminal de Cove, depuis le dossier de Cove :

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Ou ouvrez le script et touchez Exécuter : il vous demandera l'adresse.

## Depuis le menu de partage de Safari

Un raccourci peut se placer dans le menu de partage et transmettre la page à votre script :

1. Dans Raccourcis, créez un nouveau raccourci. Dans ses détails, activez **Afficher dans la feuille de partage** et autorisez-le à recevoir des URL.
2. Ajoutez l'action **Run Shell Command** de Cove. Commande : `python3 Scripts/save_page.py`. Entrée : Entrée du raccourci.
3. Ajoutez éventuellement Afficher le résultat pour voir le chemin du fichier enregistré.

Dans Safari, touchez Partager et choisissez le raccourci. La commande s'exécute dans le dossier de Cove sans ouvrir Cove. Le script lit l'adresse avec `shortcuts.getInput()` et renvoie le chemin avec `shortcuts.set_output()`. Pour en savoir plus, consultez [Exécuter des scripts depuis Raccourcis](shortcuts.md).

Depuis le menu de partage, le script n'a pas de fenêtre, donc `ui.prompt` échouerait avec `needs-foreground`. Il n'est atteint que si aucune adresse n'a été fournie.

## Conserver une copie ailleurs

Lorsque vous l'exécutez dans Cove, vous pouvez aussi proposer le fichier :

- `cove.data.file_export.save(path=str(path))` vous permet d'enregistrer une copie n'importe où dans l'app Fichiers.
- `cove.device.share_sheet.share(paths=[str(path)])` ouvre la feuille de partage (Notes, Mail, AirDrop).

Les deux nécessitent que Cove soit ouvert à l'écran et renvoient `None` lorsque vous les fermez.

## Ce qui peut mal tourner

- `timeout` : la page ne s'est pas chargée à temps. Augmentez `timeout` (jusqu'à 290 secondes) ou vérifiez le réseau.
- `busy` : plus de quatre pages `web.*` se chargent en même temps. Patientez et réessayez.
- `invalid-input` : l'adresse n'est pas un lien http ou https.
- Le Markdown est vide ou contient des menus : la page place son texte en dehors de `article` et `main`. Modifiez la première ligne du script de page avec le bon sélecteur CSS.

## Étapes suivantes

- Un exemple plus court : `web_summary.mjs` dans le dossier `cove-sdk` des Exemples de Cove récupère le titre et le texte d'une page avec `web.evaluate` et les résume sur l'appareil.
- Prendre plutôt une image d'une page : [web.screenshot](../reference/web.md#web.screenshot).
- Résumer le texte enregistré sur l'appareil : [Résumer le presse-papiers](summarize-clipboard.md).
