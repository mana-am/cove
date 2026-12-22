# Le paquet Python d'Apple (apple_fm_sdk)

`apple_fm_sdk` est le paquet Python officiel d'Apple pour son modèle sur l'appareil, celui qui propulse Apple Intelligence. Sur Mac, vous l'installez avec `pip install apple-fm-sdk`. Cove est le seul endroit où il fonctionne sur iPhone et iPad. Il est intégré, donc `import apple_fm_sdk` marche sans rien installer, et un script écrit sur Mac tourne dans Cove sans modification.

Il utilise le même modèle que [`cove.ai.local`](reference/ai.md#ai.local.generate). Pour une question rapide, `cove.ai.local.generate` est plus court, et il fonctionne en Python, Node et dans le terminal. Utilisez `apple_fm_sdk` pour les conversations, les réponses qui s'affichent au fil de l'écriture, les outils que le modèle peut appeler, les réponses typées et le code que vous partagez avec un Mac.

## Ce qu'il vous faut

- iOS 26 ou ultérieur, sur un iPhone ou iPad compatible avec Apple Intelligence.
- Apple Intelligence activé dans Réglages › Apple Intelligence et Siri, et le modèle téléchargé. Le téléchargement démarre dès que vous l'activez.
- Un vrai appareil. Le simulateur ne dispose pas du modèle.
- `token_count` nécessite iOS 26.4 ou ultérieur.

Aucune autorisation n'est demandée. Tout s'exécute sur l'appareil, hors ligne et gratuitement.

Cove propose deux Python, et tous deux incluent le paquet. Votre code reste identique dans les deux :

- `python3` dans le terminal, ainsi que le bouton Exécuter de l'éditeur, utilisent Cove Python (CPython 3.14 intégré à l'app). Il contient le paquet d'Apple, tel quel.
- `python3-linux` est le Python de Debian dans le Linux de Cove. Il contient la copie du paquet par Cove, avec les mêmes noms, arguments, résultats et erreurs. Quelques détails diffèrent : voir [Différences avec le Mac](#differences-from-the-mac).

## Une question et une réponse

```python
import asyncio
import apple_fm_sdk as fm


async def main():
    model = fm.SystemLanguageModel()
    available, reason = model.is_available()
    if not available:
        print("The on-device model is not available here:", reason)
        return

    session = fm.LanguageModelSession(instructions="Answer in one or two short sentences.")
    print(await session.respond("What is a haiku?"))


asyncio.run(main())
```

`respond`, `stream_response` et le `call` d'un outil sont `async`, comme dans le paquet d'Apple. Exécutez-les avec `asyncio.run`.

Pour modifier la façon dont le modèle rédige, passez des options :

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` choisit un cas d'usage (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) ou des garde-fous plus souples (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Passez le modèle à la session avec `fm.LanguageModelSession(model=model)`.

## Afficher la réponse au fil de l'écriture

`stream_response` renvoie la réponse pendant que le modèle l'écrit. Chaque valeur est la réponse complète jusqu'ici, et non uniquement la nouvelle partie :

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Le streaming ne renvoie que du texte. Appuyez sur Ctrl+C pour arrêter : le modèle s'arrête aussi dans l'app.

## Réponses typées avec @generable

Décrivez la réponse sous forme de classe, et le modèle la remplit. `fm.guide` indique ce qu'est chaque champ et limite ses valeurs :

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` accepte aussi `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` et `regex`. Sans classe, passez `schema=` (un `fm.GenerationSchema`) ou `json_schema=` (un dict). Vous obtenez alors un `fm.GeneratedContent` ; lisez un champ avec `content.value(str, for_property="name")`.

## Outils que le modèle peut appeler

Un outil est une fonction de votre script que le modèle appelle pendant qu'il répond, pour ce qu'il ne peut pas savoir :

```python
@fm.generable("Which city")
class CityArguments:
    city: str = fm.guide("The city's name")


class LocalTime(fm.Tool):
    name = "local_time"
    description = "The current time in a city"

    @property
    def arguments_schema(self) -> fm.GenerationSchema:
        return CityArguments.generation_schema()

    async def call(self, args: fm.GeneratedContent) -> str:
        city = args.value(str, for_property="city")
        times = {"tokyo": "21:30", "paris": "13:30"}
        return f"It is {times.get(city.lower(), '12:00')} in {city}."


session = fm.LanguageModelSession(tools=[LocalTime()])
print(await session.respond("What time is it in Tokyo right now?"))
```

Si `call` lève une exception, le modèle reçoit « Tool error:  » suivi du message, et continue.

## Une conversation

Une session retient ce qui a été dit, afin que la question suivante puisse s'appuyer sur la précédente :

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Une session répond à une requête à la fois. Une deuxième requête attend que la première soit terminée. Utilisez une session par conversation.

## Enregistrer une conversation et la reprendre plus tard

`session.transcript` contient toute la conversation. Enregistrez-la en JSON, puis démarrez une nouvelle session à partir de celle-ci plus tard :

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Une transcription enregistrée sur Mac fonctionne aussi, et inversement.

## L'exemple complet

Cove fournit ceci sous forme de script prêt à exécuter : choisissez **Fichier › Ouvrir les exemples**, ouvrez le dossier `cove-sdk` puis `apple_foundation_models.py`. Il pose une question, diffuse une réponse en streaming, génère une réponse typée, appelle un outil et enregistre la conversation. Voir [Exemples](examples.md).

## Différences avec le Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Installation | Intégré | Intégré. `pip install apple-fm-sdk` indique qu'il est déjà installé | `pip install apple-fm-sdk`, qui compile la bibliothèque Swift d'Apple |
| Images (`fm.ImageAttachment`) | Fonctionnent sur iOS 27 | Lèvent `fm.ImagePromptError` (aussi une `NotImplementedError`) qui invite à utiliser `python3` | Fonctionnent sur macOS 27 |
| `model.variant` | Sur iOS 27 | Toujours `None` | Comme dans la doc d'Apple |
| `token_count` | iOS 26.4 ou ultérieur | iOS 26.4 ou ultérieur | Comme dans la doc d'Apple |
| Tout le reste | Fonctionne | Fonctionne | Fonctionne |

« Tout le reste » désigne : `SystemLanguageModel` avec `is_available`, `context_size` et `token_count` ; `LanguageModelSession` avec `respond` (texte, `generating=`, `schema=`, `json_schema=`, `options=`) et `stream_response` ; les transcriptions ; les outils ; `@fm.generable` et `fm.guide` ; ainsi que toutes les classes d'erreur. Ce que Cove ne peut pas faire lève une erreur qui l'indique. Il ne fait jamais semblant de fonctionner.

Dans `python3-linux`, l'app ferme une session inutilisée depuis 10 minutes, et au plus 16 sessions sont ouvertes simultanément. Importer la copie de Cove en dehors de Cove lève `ImportError` et invite à exécuter `pip install apple-fm-sdk` sur Mac.

## Erreurs

Les erreurs sont celles d'Apple, dans les deux Python. Toutes héritent de `fm.FoundationModelsError` ; les erreurs survenant pendant que le modèle répond sont aussi des `fm.GenerationError` :

```python
try:
    print(await session.respond("Summarize this chapter: ..."))
except fm.ExceededContextWindowSizeError:
    print("The conversation is too long. Start a new session.")
except fm.GuardrailViolationError:
    print("The model will not answer this.")
except fm.FoundationModelsError as error:
    print("The model failed:", error)
```

Les autres : `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` et `fm.InvalidGenerationSchemaError`.

Une session contient `model.context_size` jetons. `await model.token_count(prompt)` indique combien un prompt en consomme. Il compte aussi `instructions=`, un schéma, une liste d'outils ou une transcription.

## Depuis Node et le terminal

`apple_fm_sdk` est réservé à Python. Node et `cove call` disposent des mêmes fonctionnalités via les méthodes de session sur lesquelles repose la copie de Cove : [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) et [close](reference/ai.md#ai.local.session.close), avec [ai.local.countTokens](reference/ai.md#ai.local.countTokens) pour les jetons. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) donne également `contextSize`.

```js
import { ai } from 'cove';

const { id } = await ai.local.session.create({ instructions: 'Answer in one sentence.' });
const { requestId } = await ai.local.session.respond({ id, prompt: 'What is a haiku?' });
let event;
do {
  event = await ai.local.session.next({ id, requestId });
} while (event?.type !== 'done');
console.log(event.content);
await ai.local.session.close({ id });
```

Pour une seule question, [ai.local.generate](reference/ai.md#ai.local.generate) est plus simple.

## En cas de problème

- **`is_available()` renvoie `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED` : activez Apple Intelligence dans Réglages › Apple Intelligence et Siri. `MODEL_NOT_READY` : le modèle est encore en cours de téléchargement ; laissez l'appareil connecté au Wi-Fi et sur secteur, puis réessayez plus tard. `DEVICE_NOT_ELIGIBLE` : cet appareil ne peut pas exécuter le modèle, ou iOS est antérieur à la version 26.
- **Dans le simulateur.** Le simulateur ne dispose pas du modèle. Utilisez un vrai iPhone ou iPad.
- **`token_count` échoue.** Il nécessite iOS 26.4 ou ultérieur. Mettez iOS à jour.
- **`ImagePromptError` dans `python3-linux`.** Exécutez le script avec `python3`, qui prend en charge les images sur iOS 27.
- **`ImportError` sur Mac.** La copie de Cove ne fonctionne que dans Cove. Sur Mac, exécutez `pip install apple-fm-sdk` pour obtenir le paquet d'Apple.

Plus d'erreurs expliquées simplement : [En cas de problème](troubleshooting.md).
