# Når noget går galt

Find den besked, du så, nedenfor. Hvert afsnit forklarer i almindelige ord, hvad den betyder, og hvad du kan gøre ved det.

## Overblik over fejl

Når et kald ikke virker, stopper dit script med en fejl, der har en kort kode. Python og Node viser en `CoveError`, og terminalen udskriver `cove: <code>: <message>`.

| Kode | Hvad det betyder | Hvad du skal gøre |
| --- | --- | --- |
| `permission-denied` | Du (eller personen, der bruger scriptet) sagde nej til en tilladelse. | Slå den til i Indstillinger › Apps › Cove. [Mere](#permission-denied) |
| `needs-foreground` | Metoden viser noget på skærmen, men Cove er ikke åben. | Åbn Cove, og kør det der. [Mere](#needs-foreground) |
| `capability-unavailable` | Denne enhed eller iOS-version kan ikke gøre det. | Tjek med `cove methods`. [Mere](#capability-unavailable) |
| `timeout` | Det tog for lang tid, så Cove stoppede det. | Prøv igen, eller giv det mere tid. [Mere](#timeout) |
| `invalid-input` | En værdi, du gav, mangler, er stavet forkert eller har den forkerte type. | Sammenlign med metodens side i referencen. [Mere](#invalid-input) |
| `busy` | Noget andet bruger den lige nu. | Vent et øjeblik, og prøv igen. |
| `cancelled` | Programmet stoppede kaldet: Ctrl+C, eller det afsluttede først. | I Node skal du bruge `await` på hvert kald. |
| `unknown-method` | Denne version af Cove har ikke den metode. | Tjek stavningen, eller opdater Cove. |
| `native-error` | iOS rapporterede et problem. | Læs beskeden: den fortæller, hvad iOS sagde. |
| `needs-app` | Scriptet kører uden for Cove. | Kør det i Cove. [Mere](#needs-app) |

At trykke på Annuller i en dialog eller en vælger er ikke en fejl. Kaldet returnerer `None` i Python og `null` i Node, så tjek for det.

<a id="permission-denied"></a>

## `permission-denied`: du sagde nej

iOS spørger én gang, før Cove må bruge private ting: dine kalendere, påmindelser, kontakter, fotos, lokalitet, kamera, mikrofon osv. Hvis du trykkede på Tillad ikke, fejler alle senere kald med `permission-denied`, og iOS spørger ikke igen.

For at rette det skal du åbne appen Indstillinger, gå til **Apps › Cove** og slå tilladelsen til. Kør derefter scriptet igen.

> Der bliver kun spurgt om tilladelse, mens Cove er åben på skærmen. Kør et nyt script én gang i Cove, og svar på spørgsmålene, før du starter det fra en widget eller en genvej.

<a id="terminal-approval"></a>

## Terminalen spørger "Tillad terminalprogrammer at bruge …?"

Ethvert Linux-program kan køre i Coves terminal, inklusive programmer, du selv har installeret. Første gang et terminalprogram læser én type private data med `cove call`, f.eks. din kalender, spørger Cove dig derfor én gang. Dit svar gemmes for den pågældende datatype.

- Python- og Node-scripts i Cove (`python3`, `node`, knappen Kør) spørger ikke. Kun andre terminalprogrammer gør.
- Se dine svar: `cove call app.terminalAccess.list`.
- Skift mening: `cove call app.terminalAccess.reset` glemmer alle svar, så du bliver spurgt igen næste gang. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` glemmer kun ét.

Hvis du sagde nej, fejler kaldet med `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove er ikke på skærmen

Nogle metoder viser noget: advarsler, lister, vælgere, kameraet, delingsarket. Andre kræver, at Cove er på skærmen af andre grunde, f.eks. din aktuelle lokalitet eller læsning af udklipsholderen. De virker kun, mens Cove er åben.

Scripts, der startes fra en widget-knap, en widgets opdateringsscript eller en Genveje-handling, der ikke åbner Cove, kører uden et vindue. Der fejler disse metoder med `needs-foreground`.

- Kør scriptet i Cove i stedet, med ▶ eller i terminalen.
- I Genveje kan du bruge **Run Command in Cove**: den åbner Cove først.
- Eller tjek først og gør noget mere diskret, f.eks. en notifikation. `app.capabilities.get` fortæller dig, hvad der virker lige nu. Se [Forgrund og baggrund](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: denne enhed kan ikke gøre det

Metoden findes, men denne enhed eller denne iOS-version kan ikke gøre det. Almindelige årsager:

- Enheden mangler hardwaren: en iPad kan ikke læse NFC-tags eller afspille haptiske mønstre, og simulatoren har intet kamera.
- iOS er for gammel: AI på enheden (`ai.local`), oversættelse (`ai.translate`) og alarmer (`pim.alarm`) kræver iOS 26 eller nyere.
- En indstilling er slået fra: AI på enheden kræver, at Apple Intelligence er slået til i Indstillinger.
- Der er intet internet: vejret og kort kræver det.

Skriv `cove methods` i terminalen for at se alle metoder, og om de virker på denne enhed lige nu. I et script giver `app.capabilities.get` den samme liste med begrundelsen. [Eksemplerne](examples.md) springer en manglende funktion over med en kort besked, så du kan kopiere, hvordan de gør det.

<a id="timeout"></a>

## `timeout`: det tog for lang tid

Hver metode har en tidsgrænse, så et script aldrig venter evigt. Advarsler og vælgere venter op til ti minutter på dig; de fleste andre kald venter 30 sekunder. Hver metodes side i referencen angiver dens grænse.

- Prøv igen: et langsomt netværk eller en travl enhed er ofte årsagen.
- Websider (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` og iCloud-overførsler tager en `timeout`-parameter: giv dem flere sekunder.

<a id="invalid-input"></a>

## `invalid-input`: en værdi er forkert

En parameter mangler, er stavet forkert eller har den forkerte type (tekst, hvor der hører et tal til). Tjek disse først:

- Navne: Python bruger understregninger (`start_date`), Node bruger camelCase i ét objekt (`{ startDate }`), og terminalen bruger de samme navne som Node i JSON.
- Datoer er tekst som f.eks. `2026-12-15` eller `2026-12-15T09:30`.
- I terminalen skal du sætte JSON i enkelte anførselstegn: `cove call ui.toast '{"text":"Hi"}'`.

Fejlbeskeden nævner parameteren. Hver metodes side i [referencen](reference/index.md) viser dens parametre.

## Notifikationer vises ikke

- Notifikationer kan være slået fra for Cove. Tjek Indstillinger › Apps › Cove › Notifikationer, eller kør `cove call extension.notification.getStatus`.
- Et Fokus, som f.eks. Forstyr ikke eller Søvn, kan skjule dem.
- En notifikation med en `delay` eller en `date` kommer senere. `extension.notification.getPending` viser dem, der stadig venter.
- Hvis du sender igen med samme `id`, erstattes den tidligere i stedet for at tilføje en ny.

<a id="files"></a>

## Hvor er mine filer?

Filer, som SDK'et opretter for dig, f.eks. fotos du har valgt, scanninger, optagelser og skærmbilleder af websider, havner i en mappe ved navn `Cove SDK` i terminalens hjemmemappe: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` osv. Metoder returnerer den fulde sti til hver fil, og den sti virker i Python, Node og terminalen.

Appen Arkiver viser ikke denne mappe. Hvis du vil gemme en fil, skal du flytte den ind i Coves mappe eller et projekt, eller lade personen gemme den med `data.fileExport.save`. Slet filer, du ikke længere har brug for.

Når du giver en metode en filsti, er en fuld sti sikrest. Relative stier er forklaret i [Filer og stier](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, eller "No module named cove"

Modulet `cove` virker kun inde i Cove på iPhone og iPad.

- På en computer kan det ikke virke: der er ingen enhed at tale med. Skriv scriptet på computeren, og kør det derefter i Cove.
- Kør ikke `pip install cove` eller `npm install cove`. Det er andre folks pakker med samme navn. Coves eget modul er der allerede.
- I Coves terminal har Linux-udgaven `node-linux` det ikke (`python3-linux` har det). Brug Coves `python3` eller `node`, eller `cove call` fra ethvert andet Linux-program.

## Sidder du stadig fast?

- Kør `cove methods` og `cove call app.capabilities.get`, og se, hvad de siger om metoden.
- Prøv det tilsvarende [eksempel](examples.md). Hvis det virker, så sammenlign det med dit script.
- Spørg os: [Support](https://coveide.app/support/).
