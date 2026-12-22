# När något går fel

Hitta meddelandet du såg nedan. Varje avsnitt förklarar vad det betyder i klartext och vad du kan göra åt det.

## Översikt över fel

När ett anrop inte fungerar stoppas ditt skript med ett fel som har en kort kod. Python och Node visar ett `CoveError`, och terminalen skriver ut `cove: <code>: <message>`.

| Kod | Vad det betyder | Vad du ska göra |
| --- | --- | --- |
| `permission-denied` | Du (eller personen som använder skriptet) sa nej till en behörighet. | Slå på den i Inställningar › Appar › Cove. [Mer](#permission-denied) |
| `needs-foreground` | Metoden visar något på skärmen, men Cove är inte öppet. | Öppna Cove och kör den där. [Mer](#needs-foreground) |
| `capability-unavailable` | Den här enheten eller iOS-versionen kan inte göra det. | Kontrollera med `cove methods`. [Mer](#capability-unavailable) |
| `timeout` | Det tog för lång tid, så Cove stoppade det. | Försök igen, eller ge det mer tid. [Mer](#timeout) |
| `invalid-input` | Ett värde du angav saknas, är felstavat eller av fel typ. | Jämför med metodens sida i referensen. [Mer](#invalid-input) |
| `busy` | Något annat använder den just nu. | Vänta en stund och försök igen. |
| `cancelled` | Programmet stoppade anropet: Ctrl+C, eller så avslutades det först. | I Node, använd `await` för varje anrop. |
| `unknown-method` | Den här versionen av Cove har inte den metoden. | Kontrollera stavningen, eller uppdatera Cove. |
| `native-error` | iOS rapporterade ett problem. | Läs meddelandet: det återger vad iOS sa. |
| `needs-app` | Skriptet körs utanför Cove. | Kör det i Cove. [Mer](#needs-app) |

Att trycka på Avbryt i en dialogruta eller väljare är inget fel. Anropet ger tillbaka `None` i Python och `null` i Node, så kontrollera det.

<a id="permission-denied"></a>

## `permission-denied`: du sa nej

iOS frågar en gång innan Cove får använda privata saker: dina kalendrar, påminnelser, kontakter, bilder, plats, kamera, mikrofon och så vidare. Om du tryckte på Tillåt inte misslyckas varje senare anrop med `permission-denied`, och iOS frågar inte igen.

För att åtgärda det öppnar du appen Inställningar, går till **Appar › Cove** och slår på behörigheten. Kör sedan skriptet igen.

> En behörighet begärs bara medan Cove är öppet på skärmen. Kör ett nytt skript en gång i Cove och svara på frågorna innan du startar det från en widget eller en genväg.

<a id="terminal-approval"></a>

## Terminalen frågar "Tillåt terminalprogram att använda …?"

Vilket Linux-program som helst kan köras i Coves terminal, inklusive program du själv har installerat. Därför frågar Cove dig en gång första gången ett terminalprogram läser en typ av privat data med `cove call`, till exempel din kalender. Ditt svar sparas för den typen av data.

- Python- och Node-skript i Cove (`python3`, `node`, Kör-knappen) frågar inte. Endast andra terminalprogram gör det.
- Se dina svar: `cove call app.terminalAccess.list`.
- Ändra dig: `cove call app.terminalAccess.reset` glömmer alla svar, så du får frågan igen nästa gång. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` glömmer bara ett.

Om du sa nej misslyckas anropet med `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove är inte på skärmen

Vissa metoder visar något: varningar, listor, väljare, kameran, delningsbladet. Vissa behöver ha Cove på skärmen av andra skäl, som din aktuella plats eller för att läsa urklipp. De fungerar bara medan Cove är öppet.

Skript som startas från en widgetknapp, en widgets uppdateringsskript eller en åtgärd i Genvägar som inte öppnar Cove körs utan fönster. Där misslyckas dessa metoder med `needs-foreground`.

- Kör skriptet i Cove istället, med ▶ eller i terminalen.
- I Genvägar använder du **Kör kommando i Cove**: den öppnar Cove först.
- Eller kontrollera först och gör något tystare, som en notis. `app.capabilities.get` talar om för dig vad som fungerar just nu. Se [Förgrund och bakgrund](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: den här enheten kan inte göra det

Metoden finns, men den här enheten eller iOS-versionen kan inte göra det. Vanliga orsaker:

- Enheten saknar hårdvaran: en iPad kan inte läsa NFC-taggar eller spela upp haptiska mönster, och simulatorn har ingen kamera.
- iOS är för gammalt: AI på enheten (`ai.local`), översättning (`ai.translate`) och alarm (`pim.alarm`) kräver iOS 26 eller senare.
- En inställning är avstängd: AI på enheten kräver att Apple Intelligence är påslaget i Inställningar.
- Det finns inget internet: väder och kartor kräver det.

Skriv `cove methods` i terminalen för att se varje metod och om den fungerar på den här enheten just nu. I ett skript ger `app.capabilities.get` samma lista, med orsaken. [Exemplen](examples.md) hoppar över en funktion som saknas med ett kort meddelande, så du kan kopiera hur de gör det.

<a id="timeout"></a>

## `timeout`: det tog för lång tid

Varje metod har en tidsgräns, så ett skript väntar aldrig för evigt. Varningar och väljare väntar upp till tio minuter på dig; de flesta andra anrop 30 sekunder. Varje metods sida i referensen anger sin gräns.

- Försök igen: ett långsamt nätverk eller en upptagen enhet är ofta orsaken.
- Webbsidor (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` och iCloud-hämtningar tar en `timeout`-parameter: ge dem fler sekunder.

<a id="invalid-input"></a>

## `invalid-input`: ett värde är fel

En parameter saknas, är felstavad eller av fel typ (text där ett tal hör hemma). Kontrollera detta först:

- Namn: Python använder understreck (`start_date`), Node använder camelCase i ett objekt (`{ startDate }`), och terminalen använder samma namn som Node, i JSON.
- Datum är text som `2026-12-15` eller `2026-12-15T09:30`.
- I terminalen sätter du JSON inom enkla citattecken: `cove call ui.toast '{"text":"Hi"}'`.

Felmeddelandet anger parametern. Varje metods sida i [referensen](reference/index.md) listar dess parametrar.

## Notiser visas inte

- Notiser kan vara avstängda för Cove. Kontrollera Inställningar › Appar › Cove › Notiser, eller kör `cove call extension.notification.getStatus`.
- Ett Fokus, som Stör ej eller Sömn, kan dölja dem.
- En notis med `delay` eller `date` kommer senare. `extension.notification.getPending` listar de som fortfarande väntar.
- Att skicka igen med samma `id` ersätter den tidigare istället för att lägga till en ny.

<a id="files"></a>

## Var är mina filer?

Filer som SDK:n skapar åt dig, som bilder du valt, skanningar, inspelningar och skärmbilder av webbsidor, hamnar i en mapp som heter `Cove SDK` i terminalens hemmapp: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` och så vidare. Metoder ger tillbaka den fullständiga sökvägen till varje fil, och den sökvägen fungerar i Python, Node och terminalen.

Appen Filer visar inte den här mappen. För att behålla en fil flyttar du den till Coves mapp eller ett projekt, eller låter personen spara den med `data.fileExport.save`. Radera filer du inte längre behöver.

När du ger en metod en filsökväg är en fullständig sökväg säkrast. Relativa sökvägar förklaras i [Filer och sökvägar](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, eller "No module named cove"

Modulen `cove` fungerar bara inuti Cove på iPhone och iPad.

- På en dator kan den inte fungera: det finns ingen enhet att prata med. Skriv skriptet på datorn och kör det sedan i Cove.
- Kör inte `pip install cove` eller `npm install cove`. Det är andra personers paket med samma namn. Coves egen modul finns redan där.
- I Coves terminal har Linux-versionen `node-linux` inte den (`python3-linux` har den). Använd Coves `python3` eller `node`, eller `cove call` från valfritt annat Linux-program.

## Fortfarande fast?

- Kör `cove methods` och `cove call app.capabilities.get` och se vad de säger om metoden.
- Prova motsvarande [exempel](examples.md). Om det fungerar kan du jämföra det med ditt skript.
- Fråga oss: [Support](https://coveide.app/support/).
