# Copier le texte d’une photo

`media.photoPicker.pickSingle` permet de choisir une photo et `media.scan.text` y reconnaît le texte directement sur l’appareil. En dix lignes, un script transforme une photo de page, de panneau ou de reçu en texte à copier.

## Ce que vous allez créer

Lancez le script et choisissez une photo. Le texte s’affiche et est copié dans le presse-papiers.

## Ce qu’il vous faut

- Cove ouvert à l’écran sur iPhone ou iPad pour afficher le sélecteur de photos.
- Le sélecteur système transmet uniquement la photo choisie, sans autorisation. La reconnaissance s’effectue sur l’appareil, hors ligne.

<a id="in-python"></a>

## Le script en Python

Enregistrez-le sous `Scripts/photo_text.py`.

```python
import sys

import cove

photo = cove.media.photo_picker.pick_single(type="image")
if photo is None:
    sys.exit("No photo picked.")

result = cove.media.scan.text(path=photo["path"])
if not result["text"]:
    sys.exit("No text found in the photo.")

print(result["text"])
cove.copy(text=result["text"])
cove.ui.toast(text=f"Copied {len(result['lines'])} lines", style="success")
```

- `pick_single` copie la photo dans `~/Cove SDK/Photos` et renvoie `{path, type, width, height, ...}`. Si vous annulez, la méthode renvoie `None`.
- `scan.text` renvoie `{text, lines}`. Chaque ligne contient `text`, `confidence` (de 0 à 1) et `box`, sa position dans l’image en coordonnées relatives à partir du coin supérieur gauche.
- Les photos sont souvent au format HEIC. `scan.text` lit les formats HEIC, JPEG et PNG.

<a id="in-node"></a>

## Le script en Node

Enregistrez-le sous `Scripts/photo-text.mjs`.

```js
import { data, media, ui } from 'cove';

const photo = await media.photoPicker.pickSingle({ type: 'image' });
if (!photo) {
  console.error('No photo picked.');
  process.exit(1);
}

const result = await media.scan.text({ path: photo.path });
if (!result.text) {
  console.error('No text found in the photo.');
  process.exit(1);
}

console.log(result.text);
await data.clipboard.write({ text: result.text });
await ui.toast({ text: `Copied ${result.lines.length} lines`, style: 'success' });
```

## Exécuter le script

Touchez Exécuter dans l’éditeur du script ou saisissez cette commande dans le terminal.

```sh
python3 Scripts/photo_text.py
```

Le terminal peut aussi traiter une image déjà présente dans le dossier de Cove.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Les chemins sont absolus ou relatifs au dossier de Cove (Sur mon iPhone › Cove dans l’app Fichiers).

## Améliorer les résultats

- Si vous connaissez les langues du texte, indiquez-les par ordre de préférence avec `languages=["en-US", "zh-Hans"]`. Par défaut, elles sont détectées automatiquement.
- `level="fast"` est plus rapide pour les gros caractères bien lisibles. La valeur par défaut `accurate` convient mieux aux petits caractères.
- Gardez uniquement les lignes reconnues avec suffisamment de certitude avec `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Autres façons d’obtenir l’image

- Pour choisir plusieurs photos à la fois, utilisez `cove.media.photo_picker.pick(limit=0)`. La méthode renvoie une liste (0 signifie sans limite).
- Pour prendre une photo, utilisez `cove.media.camera.take_photo()`. La méthode demande l’accès à l’appareil photo au premier appel.
- Pour numériser un document, utilisez `cove.media.scan.document()`. La méthode ouvre le scanner du système, redresse chaque page et renvoie les chemins des images dans l’ordre. Transmettez chaque chemin à `scan.text`.
- Pour récupérer la dernière capture d’écran, `cove.media.photo_library.get_latest(limit=1)` renvoie les photos et captures les plus récentes sans ouvrir le sélecteur. Le système demande l’accès à toute la photothèque au premier appel.
- Pour lire des codes QR et des codes-barres dans une image, utilisez `cove.media.scan.barcode_in_image(path=...)`.

## En cas de problème

- `needs-foreground` indique que le sélecteur exige que Cove soit à l’écran. Depuis un raccourci en arrière-plan, transmettez un fichier directement à `scan.text`, qui fonctionne sans fenêtre.
- `invalid-input` indique que le chemin ne mène à aucun fichier. Utilisez un chemin absolu ou relatif au dossier de Cove.
- `permission-denied` indique que l’accès à l’appareil photo, au scanner de documents ou à `photo_library.get_latest` est désactivé. Activez-le dans Réglages › Apps › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Pour aller plus loin

- Retrouvez `photo_text.py` prêt à l’emploi dans le dossier `cove-sdk` des exemples de Cove. Dans le même dossier, `camera_and_photos.py` prend une photo, enregistre une image dans Photos et retrouve la dernière capture d’écran.
- Résumez ou traduisez le texte avec [Résumer le contenu du presse-papiers](summarize-clipboard.md) et [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Enregistrez le résultat sous forme de rappel avec [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Retrouvez toutes les méthodes de numérisation dans la [référence de media](../reference/media.md#media.scan.text).
