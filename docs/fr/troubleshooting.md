# En cas de problème

Retrouvez ci-dessous le message affiché. Chaque section explique simplement ce qu'il signifie et comment résoudre le problème.

## Aperçu des erreurs

Lorsqu'un appel échoue, votre script s'arrête avec une erreur accompagnée d'un code court. Python et Node affichent une `CoveError`, et le terminal imprime `cove: <code>: <message>`.

| Code | Signification | Que faire |
| --- | --- | --- |
| `permission-denied` | Vous (ou la personne qui utilise le script) avez refusé une autorisation. | Activez-la dans Réglages › Apps › Cove. [En savoir plus](#permission-denied) |
| `needs-foreground` | La méthode affiche quelque chose à l'écran, mais Cove n'est pas ouvert. | Ouvrez Cove et exécutez le script depuis l'app. [En savoir plus](#needs-foreground) |
| `capability-unavailable` | Cet appareil ou cette version d'iOS ne prend pas en charge cette fonction. | Vérifiez avec `cove methods`. [En savoir plus](#capability-unavailable) |
| `timeout` | L'opération a pris trop de temps, donc Cove l'a interrompue. | Réessayez ou accordez plus de temps. [En savoir plus](#timeout) |
| `invalid-input` | Une valeur fournie est manquante, mal orthographiée ou du mauvais type. | Comparez avec la page de la méthode dans la référence. [En savoir plus](#invalid-input) |
| `busy` | Un autre élément l'utilise actuellement. | Patientez un instant et réessayez. |
| `cancelled` | Le programme a interrompu l'appel : Ctrl+C, ou il s'est terminé avant. | Dans Node, utilisez `await` pour chaque appel. |
| `unknown-method` | Cette version de Cove ne dispose pas de cette méthode. | Vérifiez l'orthographe ou mettez Cove à jour. |
| `native-error` | iOS a signalé un problème. | Lisez le message : il indique ce qu'iOS a renvoyé. |
| `needs-app` | Le script s'exécute en dehors de Cove. | Exécutez-le dans Cove. [En savoir plus](#needs-app) |

Toucher Annuler dans une boîte de dialogue ou un sélecteur n'est pas une erreur. L'appel renvoie `None` en Python et `null` en Node, pensez donc à vérifier cette valeur.

<a id="permission-denied"></a>

## `permission-denied` : vous avez refusé l'autorisation

iOS demande une seule fois avant que Cove puisse accéder à vos données privées : calendriers, rappels, contacts, photos, position, appareil photo, micro, etc. Si vous avez touché Ne pas autoriser, chaque appel suivant échoue avec `permission-denied`, et iOS ne pose plus la question.

Pour corriger cela, ouvrez l'app Réglages, allez dans **Apps › Cove**, puis activez l'autorisation. Relancez ensuite le script.

> Une autorisation n'est demandée que lorsque Cove est ouvert à l'écran. Exécutez un nouveau script une première fois dans Cove et répondez aux demandes avant de le lancer depuis un widget ou un raccourci.

<a id="terminal-approval"></a>

## Le terminal demande « Autoriser les programmes du terminal à utiliser … ? »

N'importe quel programme Linux peut s'exécuter dans le terminal de Cove, y compris ceux que vous avez installés. Ainsi, la première fois qu'un programme du terminal lit un type de données privées avec `cove call`, comme votre calendrier, Cove vous demande votre accord une fois. Votre réponse est mémorisée pour ce type de données.

- Les scripts Python et Node dans Cove (`python3`, `node`, le bouton Exécuter) ne posent pas la question. Seuls les autres programmes du terminal le font.
- Voir vos réponses : `cove call app.terminalAccess.list`.
- Changer d'avis : `cove call app.terminalAccess.reset` efface toutes les réponses, afin que la question vous soit posée à nouveau la prochaine fois. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` n'en efface qu'une seule.

Si vous avez refusé, l'appel échoue avec `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground` : Cove n'est pas à l'écran

Certaines méthodes affichent un élément : alertes, listes, sélecteurs, appareil photo, feuille de partage. D'autres nécessitent que Cove soit à l'écran pour d'autres raisons, comme obtenir votre position actuelle ou lire le presse-papiers. Elles ne fonctionnent que lorsque Cove est ouvert.

Les scripts lancés depuis un bouton de widget, un script d'actualisation de widget ou une action Raccourcis qui n'ouvre pas Cove s'exécutent sans fenêtre. Dans ce cas, ces méthodes échouent avec `needs-foreground`.

- Exécutez plutôt le script dans Cove, avec ▶ ou dans le terminal.
- Dans Raccourcis, utilisez **Exécuter la commande dans Cove** : cela ouvre d'abord Cove.
- Ou vérifiez d'abord et optez pour une action plus discrète, comme une notification. `app.capabilities.get` vous indique ce qui fonctionne à cet instant. Consultez [Premier plan et arrière-plan](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable` : cet appareil ne peut pas le faire

La méthode existe, mais cet appareil ou cette version d'iOS ne peut pas l'exécuter. Raisons courantes :

- L'appareil n'a pas le matériel requis : un iPad ne peut pas lire les tags NFC ni jouer de retours haptiques, et le simulateur n'a pas d'appareil photo.
- iOS est trop ancien : l'IA sur l'appareil (`ai.local`), la traduction (`ai.translate`) et les alarmes (`pim.alarm`) nécessitent iOS 26 ou ultérieur.
- Un réglage est désactivé : l'IA sur l'appareil nécessite qu'Apple Intelligence soit activé dans Réglages.
- Il n'y a pas d'accès à Internet : la météo et les cartes en ont besoin.

Tapez `cove methods` dans le terminal pour voir chaque méthode et savoir si elle fonctionne sur cet appareil en ce moment. Dans un script, `app.capabilities.get` fournit la même liste, avec la raison. Les [exemples](examples.md) ignorent une fonctionnalité manquante avec un court message, vous pouvez donc vous en inspirer.

<a id="timeout"></a>

## `timeout` : l'opération a pris trop de temps

Chaque méthode a une limite de temps pour qu'un script ne reste jamais bloqué indéfiniment. Les alertes et sélecteurs vous attendent jusqu'à dix minutes ; la plupart des autres appels attendent 30 secondes. La page de chaque méthode dans la référence indique sa limite.

- Réessayez : un réseau lent ou un appareil occupé en est souvent la cause.
- Les pages web (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` et les téléchargements iCloud acceptent un paramètre `timeout` : accordez-leur plus de secondes.

<a id="invalid-input"></a>

## `invalid-input` : une valeur est incorrecte

Un paramètre est manquant, mal orthographié ou du mauvais type (du texte là où un nombre est attendu). Vérifiez d'abord ces points :

- Noms : Python utilise des tirets bas (`start_date`), Node utilise le camelCase dans un objet (`{ startDate }`), et le terminal utilise les mêmes noms que Node, en JSON.
- Les dates sont au format texte, par exemple `2026-12-15` ou `2026-12-15T09:30`.
- Dans le terminal, placez le JSON entre guillemets simples : `cove call ui.toast '{"text":"Hi"}'`.

Le message d'erreur indique le nom du paramètre. La page de chaque méthode dans la [référence](reference/index.md) liste ses paramètres.

## Les notifications ne s'affichent pas

- Les notifications sont peut-être désactivées pour Cove. Vérifiez Réglages › Apps › Cove › Notifications, ou exécutez `cove call extension.notification.getStatus`.
- Un mode de concentration, comme Ne pas déranger ou Sommeil, peut les masquer.
- Une notification avec un `delay` ou une `date` arrive plus tard. `extension.notification.getPending` liste celles qui sont encore en attente.
- Envoyer à nouveau avec le même `id` remplace la notification précédente au lieu d'en ajouter une autre.

<a id="files"></a>

## Où sont mes fichiers ?

Les fichiers créés par le SDK pour vous, comme les photos sélectionnées, les scans, les enregistrements et les captures de pages web, sont placés dans un dossier nommé `Cove SDK` dans le dossier personnel du terminal : `~/Cove SDK/Photos`, `~/Cove SDK/Scans`, etc. Les méthodes renvoient le chemin complet de chaque fichier, et ce chemin fonctionne en Python, dans Node et dans le terminal.

L'app Fichiers n'affiche pas ce dossier. Pour conserver un fichier, déplacez-le dans le dossier de Cove ou dans un projet, ou laissez l'utilisateur l'enregistrer avec `data.fileExport.save`. Supprimez les fichiers dont vous n'avez plus besoin.

Lorsque vous passez un chemin de fichier à une méthode, un chemin complet est plus sûr. Les chemins relatifs sont expliqués dans [Fichiers et chemins](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, ou « No module named cove »

Le module `cove` fonctionne uniquement dans Cove sur iPhone et iPad.

- Sur un ordinateur, il ne peut pas fonctionner : il n'y a aucun appareil avec lequel communiquer. Écrivez le script sur l'ordinateur, puis exécutez-le dans Cove.
- N'exécutez pas `pip install cove` ni `npm install cove`. Ce sont des paquets créés par d'autres personnes qui portent le même nom. Le module de Cove est déjà intégré.
- Dans le terminal de Cove, la version Linux `node-linux` ne l'inclut pas (`python3-linux` l'inclut). Utilisez `python3` ou `node` de Cove, ou `cove call` depuis n'importe quel autre programme Linux.

## Toujours bloqué ?

- Exécutez `cove methods` et `cove call app.capabilities.get` et examinez ce qu'ils indiquent à propos de la méthode.
- Essayez l'[exemple](examples.md) correspondant. S'il fonctionne, comparez-le avec votre script.
- Contactez-nous : [Assistance](https://coveide.app/support/).
