# Votre programme du jour dans une notification

Un script d’une vingtaine de lignes lit les événements du jour dans l’app Calendrier et les regroupe dans une notification. Une automatisation de Raccourcis le lance chaque matin sans ouvrir Cove.

## Ce que vous allez créer

À 7 h, une notification affiche « 3 événements aujourd’hui », à raison d’une ligne par événement (« 09:30 Réunion d’équipe », « 13:00 Déjeuner avec Sam »). Si la journée est libre, la notification vous l’indique.

## Ce qu’il vous faut

- Cove sur iPhone ou iPad, avec le dossier de Cove dans l’app Fichiers (Sur mon iPhone › Cove).
- L’accès à vos calendriers et l’autorisation d’afficher des notifications. Cove vous demande les deux au premier lancement. Exécutez le script une fois dans Cove avant de l’automatiser.
- L’app Raccourcis pour lancer le script chaque jour.

<a id="in-python"></a>

## Le script en Python

Enregistrez-le sous `Scripts/agenda.py` dans le dossier de Cove.

```python
from datetime import date, datetime, timedelta

import cove

today = date.today()
events = cove.pim.calendar.get_events(
    start_date=today.isoformat(),
    end_date=(today + timedelta(days=1)).isoformat(),
)

lines = []
for event in events:
    if event["allDay"]:
        lines.append(f"All day  {event['title']}")
    else:
        start = datetime.fromisoformat(event["startDate"]).astimezone()
        lines.append(f"{start:%H:%M}  {event['title']}")

if lines:
    title = f"{len(lines)} event{'s' if len(lines) > 1 else ''} today"
    body = "\n".join(lines)
else:
    title, body = "Nothing planned today", "Enjoy the free day."

cove.notify(title=title, body=body, id="morning-agenda")
print(title)
print(body)
```

`get_events` renvoie tous les événements entre les deux dates, dans l’ordre chronologique. Les événements récurrents apparaissent une fois par jour où ils ont lieu. Les dates sont renvoyées sous forme de texte au format ISO 8601. `astimezone()` les convertit dans votre fuseau horaire.

Avec `id`, la notification du jour remplace celle de la veille dans le Centre de notifications.

<a id="in-node"></a>

## Le script en Node

Enregistrez-le sous `Scripts/agenda.mjs`.

```js
import { pim, extension } from 'cove';

const today = new Date();
const day = (d) => d.toLocaleDateString('en-CA'); // YYYY-MM-DD, local time
const tomorrow = new Date(today.getTime() + 24 * 60 * 60 * 1000);

const events = await pim.calendar.getEvents({ startDate: day(today), endDate: day(tomorrow) });

const lines = events.map((e) => {
  if (e.allDay) return `All day  ${e.title}`;
  const time = new Date(e.startDate).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  return `${time}  ${e.title}`;
});

const title = lines.length ? `${lines.length} event${lines.length > 1 ? 's' : ''} today` : 'Nothing planned today';
const body = lines.length ? lines.join('\n') : 'Enjoy the free day.';

await extension.notification.send({ title, body, id: 'morning-agenda' });
console.log(title);
console.log(body);
```

## Lancer le script une fois dans Cove

Ouvrez le fichier et touchez Exécuter, ou saisissez cette commande dans le terminal.

```sh
python3 Scripts/agenda.py
```

Cove demande l’accès à vos calendriers, puis l’autorisation d’afficher des notifications. Touchez Autoriser dans les deux cas. La notification apparaît aussitôt, même si Cove reste ouvert.

Vous pouvez aussi tester les appels séparément depuis le terminal.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

La première fois qu’un programme du terminal lit votre calendrier, Cove demande une fois si vous autorisez cet accès pour les programmes du terminal.

## Lancer le script chaque matin

1. Ouvrez l’app Raccourcis et touchez Automatisation.
2. Touchez le bouton Plus, choisissez Heure de la journée, réglez l’heure sur 7 h, sélectionnez Tous les jours et choisissez Exécuter immédiatement.
3. Ajoutez l’action **Exécuter un script Python** de Cove. Dans Script, indiquez `Scripts/agenda.py`.
4. Pour la version Node, ajoutez l’action **Exécuter une commande shell** avec la commande `node Scripts/agenda.mjs`.

L’action lance le script sans ouvrir Cove et renvoie ce qu’il a affiché. Les appels au calendrier et aux notifications fonctionnent sans fenêtre. Les boîtes de dialogue exigent que Cove soit à l’écran. Consultez la page [Concepts](../concepts.md).

## En cas de problème

- `permission-denied` indique que l’accès au calendrier ou les notifications sont désactivés. Activez-les dans Réglages › Apps › Cove.
- `needs-foreground` indique que la demande d’autorisation attend encore une réponse. Lancez le script une fois dans Cove.
- Si la notification ne s’affiche pas, vérifiez vos modes de concentration et Réglages › Notifications › Cove.

Vous pouvez aussi gérer les erreurs dans le script.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Pour aller plus loin

- Retrouvez des exemples prêts à l’emploi dans le dossier `cove-sdk` des exemples de Cove. `calendar_today.mjs` affiche les événements du jour et `notifications.py` crée une notification avec des boutons qui lancent un script.
- Ajoutez les rappels du jour avec [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) et `due_before`.
- Ajoutez la météo avec [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). Consultez le guide [Localisation et météo](location-weather.md).
- Pour programmer la notification directement depuis Cove, utilisez `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")`. Le texte se répète à l’identique. L’automatisation ci-dessus le génère chaque jour.
