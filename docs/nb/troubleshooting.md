# Når noe går galt

Finn meldingen du så nedenfor. Hver del forklarer hva den betyr i klartekst og hva du kan gjøre med det.

## Feil på et øyeblikk

Når et kall ikke fungerer, stopper skriptet med en feil som har en kort kode. Python og Node viser en `CoveError`, og terminalen skriver ut `cove: <code>: <message>`.

| Kode | Hva det betyr | Hva du skal gjøre |
| --- | --- | --- |
| `permission-denied` | Du (eller personen som bruker skriptet) sa nei til en tillatelse. | Slå den på i Innstillinger › Apper › Cove. [Mer](#permission-denied) |
| `needs-foreground` | Metoden viser noe på skjermen, men Cove er ikke åpen. | Åpne Cove og kjør den der. [Mer](#needs-foreground) |
| `capability-unavailable` | Denne enheten eller iOS-versjonen kan ikke gjøre det. | Sjekk med `cove methods`. [Mer](#capability-unavailable) |
| `timeout` | Det tok for lang tid, så Cove stoppet det. | Prøv igjen, eller gi den mer tid. [Mer](#timeout) |
| `invalid-input` | En verdi du oppga mangler, er feilstavet eller av feil type. | Sammenlign med metodens side i referansen. [Mer](#invalid-input) |
| `busy` | Noe annet bruker den akkurat nå. | Vent et øyeblikk og prøv igjen. |
| `cancelled` | Programmet stoppet kallet: Ctrl+C, eller det ble avsluttet først. | I Node, bruk `await` på hvert kall. |
| `unknown-method` | Denne versjonen av Cove har ikke den metoden. | Sjekk stavingen, eller oppdater Cove. |
| `native-error` | iOS rapporterte et problem. | Les meldingen: den sier hva iOS sa. |
| `needs-app` | Skriptet kjører utenfor Cove. | Kjør det i Cove. [Mer](#needs-app) |

Å trykke på Avbryt i en dialog eller velger er ikke en feil. Kallet returnerer `None` i Python og `null` i Node, så sjekk for det.

<a id="permission-denied"></a>

## `permission-denied`: du sa nei

iOS spør én gang før Cove får bruke private ting: kalendere, påminnelser, kontakter, bilder, posisjon, kamera, mikrofon og så videre. Hvis du trykket på Ikke tillat, feiler alle senere kall med `permission-denied`, og iOS spør ikke igjen.

For å fikse det åpner du Innstillinger-appen, går til **Apper › Cove** og slår på tillatelsen. Kjør deretter skriptet på nytt.

> En tillatelse blir bare bedt om mens Cove er åpen på skjermen. Kjør et nytt skript én gang i Cove og svar på spørsmålene før du starter det fra en widget eller en snarvei.

<a id="terminal-approval"></a>

## Terminalen spør «Vil du tillate at terminalprogrammer bruker …?»

Alle Linux-programmer kan kjøre i Coves terminal, inkludert programmer du har installert selv. Derfor spør Cove deg én gang første gang et terminalprogram leser én type private data med `cove call`, for eksempel kalenderen din. Svaret ditt lagres for den typen data.

- Python- og Node-skript i Cove (`python3`, `node`, Kjør-knappen) spør ikke. Bare andre terminalprogrammer gjør det.
- Se svarene dine: `cove call app.terminalAccess.list`.
- Ombestemme deg: `cove call app.terminalAccess.reset` glemmer alle svar, slik at du blir spurt på nytt neste gang. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` glemmer bare én.

Hvis du sa nei, feiler kallet med `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove er ikke på skjermen

Noen metoder viser noe: varsler, lister, velgere, kameraet eller delingsarket. Andre trenger Cove på skjermen av andre grunner, som nåværende posisjon eller lesing av utklippstavlen. De fungerer bare mens Cove er åpen.

Skript som startes fra en widget-knapp, et oppdateringsskript for en widget eller en Snarveier-handling som ikke åpner Cove, kjører uten vindu. Der feiler disse metodene med `needs-foreground`.

- Kjør skriptet i Cove i stedet, med ▶ eller i terminalen.
- I Snarveier bruker du **Kjør kommando i Cove**: den åpner Cove først.
- Eller sjekk først og gjør noe mer diskret, som en varsling. `app.capabilities.get` forteller deg hva som fungerer akkurat nå. Se [Forgrunn og bakgrunn](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: denne enheten kan ikke gjøre det

Metoden finnes, men denne enheten eller iOS-versjonen kan ikke gjøre det. Vanlige årsaker:

- Enheten mangler maskinvaren: en iPad kan ikke lese NFC-brikker eller spille av haptiske mønstre, og simulatoren har ikke kamera.
- iOS er for gammel: lokal AI på enheten (`ai.local`), oversettelse (`ai.translate`) og alarmer (`pim.alarm`) krever iOS 26 eller nyere.
- En innstilling er slått av: lokal AI på enheten krever at Apple Intelligence er slått på i Innstillinger.
- Det er ikke internett: vær og kart trenger det.

Skriv `cove methods` i terminalen for å se hver metode og om den fungerer på denne enheten akkurat nå. I et skript gir `app.capabilities.get` den samme listen, med årsaken. [Eksemplene](examples.md) hopper over en manglende funksjon med en kort melding, så du kan kopiere hvordan de gjør det.

<a id="timeout"></a>

## `timeout`: det tok for lang tid

Hver metode har en tidsgrense, slik at et skript aldri venter evig. Varsler og velgere venter på deg i opptil ti minutter; de fleste andre kall i 30 sekunder. Hver metodes side i referansen oppgir grensen sin.

- Prøv igjen: et tregt nettverk eller en opptatt enhet er ofte årsaken.
- Nettsider (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` og iCloud-nedlastinger tar en `timeout`-parameter: gi dem flere sekunder.

<a id="invalid-input"></a>

## `invalid-input`: en verdi er feil

En parameter mangler, er feilstavet eller har feil type (tekst der det skal være et tall). Sjekk dette først:

- Navn: Python bruker understreker (`start_date`), Node bruker camelCase i ett objekt (`{ startDate }`), og terminalen bruker de samme navnene som Node, i JSON.
- Datoer er tekst som `2026-12-15` eller `2026-12-15T09:30`.
- I terminalen setter du JSON i enkle anførselstegn: `cove call ui.toast '{"text":"Hi"}'`.

Feilmeldingen oppgir navnet på parameteren. Hver metodes side i [referansen](reference/index.md) lister opp parametrene sine.

## Varslinger vises ikke

- Varslinger kan være slått av for Cove. Sjekk Innstillinger › Apper › Cove › Varslinger, eller kjør `cove call extension.notification.getStatus`.
- Et Fokus, som Ikke forstyrr eller Søvn, kan skjule dem.
- En varsling med `delay` eller `date` kommer senere. `extension.notification.getPending` lister opp de som fortsatt venter.
- Hvis du sender på nytt med samme `id`, erstattes den forrige i stedet for at det legges til en ny.

<a id="files"></a>

## Hvor er filene mine?

Filer som SDK-et lager for deg, som bilder du har valgt, skanninger, opptak og skjermbilder av nettsider, havner i en mappe som heter `Cove SDK` i terminalens hjemmemappe: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` og så videre. Metoder returnerer den fullstendige banen til hver fil, og den banen fungerer i Python, Node og terminalen.

Filer-appen viser ikke denne mappen. For å beholde en fil flytter du den til Coves mappe eller et prosjekt, eller lar personen lagre den med `data.fileExport.save`. Slett filer du ikke lenger trenger.

Når du gir en metode en filbane, er en fullstendig bane tryggest. Relative baner forklares i [Filer og baner](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, eller «No module named cove»

`cove`-modulen fungerer bare inne i Cove på iPhone og iPad.

- På en datamaskin kan den ikke fungere: det er ingen enhet å snakke med. Skriv skriptet på datamaskinen, og kjør det deretter i Cove.
- Ikke kjør `pip install cove` eller `npm install cove`. Det er andre folks pakker med samme navn. Coves egen modul er allerede på plass.
- I Coves terminal har ikke Linux-versjonen `node-linux` den (`python3-linux` har den). Bruk Coves `python3` eller `node`, eller `cove call` fra et hvilket som helst annet Linux-program.

## Fortsatt fast?

- Kjør `cove methods` og `cove call app.capabilities.get` og se hva de sier om metoden.
- Prøv det tilhørende [eksempelet](examples.md). Hvis det fungerer, sammenlign det med skriptet ditt.
- Spør oss: [Support](https://coveide.app/support/).
