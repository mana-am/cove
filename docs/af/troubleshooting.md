# Wanneer iets verkeerd loop

Soek die boodskap wat jy gesien het hieronder. Elke deel verduidelik wat dit in gewone taal beteken en wat om daaromtrent te doen.

## Foute in 'n oogopslag

Wanneer 'n oproep nie werk nie, stop jou skrip met 'n fout wat 'n kort kode het. Python en Node wys 'n `CoveError`, en die terminaal druk `cove: <code>: <message>`.

| Kode | Wat dit beteken | Wat om te doen |
| --- | --- | --- |
| `permission-denied` | Jy (of die persoon wat die skrip gebruik) het nee gesê vir 'n toestemming. | Skakel dit aan in Instellings › Toepassings › Cove. [Meer](#permission-denied) |
| `needs-foreground` | Die metode wys iets op die skerm, maar Cove is nie oop nie. | Maak Cove oop en laat loop dit daar. [Meer](#needs-foreground) |
| `capability-unavailable` | Hierdie toestel of iOS-weergawe kan dit nie doen nie. | Gaan na met `cove methods`. [Meer](#capability-unavailable) |
| `timeout` | Dit het te lank geneem, so Cove het dit gestop. | Probeer weer, of gee dit meer tyd. [Meer](#timeout) |
| `invalid-input` | 'n Waarde wat jy gegee het ontbreek, is verkeerd gespel of is die verkeerde soort. | Vergelyk met die metode se bladsy in die verwysing. [Meer](#invalid-input) |
| `busy` | Iets anders gebruik dit op die oomblik. | Wag 'n oomblik en probeer weer. |
| `cancelled` | Die program het die oproep gestop: Ctrl+C, of dit het eerste geëindig. | In Node, `await` elke oproep. |
| `unknown-method` | Hierdie Cove het nie daardie metode nie. | Gaan die spelling na, of werk Cove by. |
| `native-error` | iOS het 'n probleem aangemeld. | Lees die boodskap: dit sê wat iOS gesê het. |
| `needs-app` | Die skrip loop buite Cove. | Laat loop dit in Cove. [Meer](#needs-app) |

Om Kanselleer in 'n dialoog of 'n kieser te tik is nie 'n fout nie. Die oproep gee `None` in Python en `null` in Node terug, so kyk daarvoor.

<a id="permission-denied"></a>

## `permission-denied`: jy het nee gesê

iOS vra een keer voordat Cove privaat dinge mag gebruik: jou kalenders, herinnerings, kontakte, foto's, ligging, kamera, mikrofoon en so meer. As jy Moenie Toelaat Nie getik het, misluk elke latere oproep met `permission-denied`, en iOS vra nie weer nie.

Om dit reg te stel, maak die Instellings-toepassing oop, gaan na **Toepassings › Cove**, en skakel die toestemming aan. Laat loop dan die skrip weer.

> 'n Toestemming word slegs gevra terwyl Cove op die skerm oop is. Laat loop 'n nuwe skrip een keer in Cove en beantwoord die vrae voordat jy dit vanaf 'n legstuk of 'n kortpad begin.

<a id="terminal-approval"></a>

## Die terminaal vra "Allow terminal programs to use …?"

Enige Linux-program kan in Cove se terminaal loop, insluitend programme wat jy geïnstalleer het. Dus die eerste keer dat 'n terminaalprogram een soort privaat data met `cove call` lees, soos jou kalender, vra Cove jou een keer. Jou antwoord word vir daardie soort data gehou.

- Python- en Node-skripte in Cove (`python3`, `node`, die Run-knoppie) vra nie. Slegs ander terminaalprogramme doen dit.
- Sien jou antwoorde: `cove call app.terminalAccess.list`.
- Verander van plan: `cove call app.terminalAccess.reset` vergeet elke antwoord, so jy word volgende keer weer gevra. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` vergeet slegs een.

As jy nee gesê het, misluk die oproep met `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove is nie op die skerm nie

Sommige metodes wys iets: waarskuwings, lyste, kiesers, die kamera, die deelblad. Sommige het Cove om ander redes op die skerm nodig, soos jou huidige ligging of om die knipbord te lees. Hulle werk slegs terwyl Cove oop is.

Skripte wat vanaf 'n legstukknoppie, 'n legstuk se verfrissingskrip of 'n Kortpaaie-aksie begin word wat nie Cove oopmaak nie, loop sonder 'n venster. Daar misluk hierdie metodes met `needs-foreground`.

- Laat loop die skrip eerder in Cove, met ▶ of in die terminaal.
- In Kortpaaie, gebruik **Run Command in Cove**: dit maak Cove eerste oop.
- Of kyk eers en doen iets stiller, soos 'n kennisgewing. `app.capabilities.get` vertel jou wat op die oomblik werk. Sien [Voorgrond en agtergrond](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: hierdie toestel kan dit nie doen nie

Die metode bestaan, maar hierdie toestel of hierdie iOS-weergawe kan dit nie doen nie. Algemene redes:

- Die toestel kort die hardeware: 'n iPad kan nie NFC-etikette lees of haptiese patrone speel nie, en die simulator het geen kamera nie.
- iOS is te oud: KI op die toestel (`ai.local`), vertaling (`ai.translate`) en alarms (`pim.alarm`) benodig iOS 26 of nuwer.
- 'n Instelling is af: KI op die toestel benodig Apple Intelligence aangeskakel in Instellings.
- Daar is geen internet nie: die weer en kaarte benodig dit.

Tik `cove methods` in die terminaal om elke metode te sien en of dit op hierdie toestel op die oomblik werk. In 'n skrip gee `app.capabilities.get` dieselfde lys, met die rede. Die [voorbeelde](examples.md) slaan 'n ontbrekende funksie oor met 'n kort boodskap, so jy kan kopieer hoe hulle dit doen.

<a id="timeout"></a>

## `timeout`: dit het te lank geneem

Elke metode het 'n tydsbeperking, so 'n skrip wag nooit vir ewig nie. Waarskuwings en kiesers wag tot tien minute vir jou; die meeste ander oproepe 30 sekondes. Elke metode se bladsy in die verwysing sê wat sy beperking is.

- Probeer weer: 'n stadige netwerk of 'n besige toestel is dikwels die rede.
- Webbladsye (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` en iCloud-aflaaie neem 'n `timeout`-parameter: gee hulle meer sekondes.

<a id="invalid-input"></a>

## `invalid-input`: 'n waarde is verkeerd

'n Parameter ontbreek, is verkeerd gespel, of is die verkeerde soort (teks waar 'n nommer hoort). Gaan hierdie eerste na:

- Name: Python gebruik onderstrepe (`start_date`), Node gebruik camelCase in een objek (`{ startDate }`), en die terminaal gebruik dieselfde name as Node, in JSON.
- Datums is teks soos `2026-12-15` of `2026-12-15T09:30`.
- In die terminaal, sit die JSON in enkel-aanhalingstekens: `cove call ui.toast '{"text":"Hi"}'`.

Die foutboodskap noem die parameter. Elke metode se bladsy in die [verwysing](reference/index.md) lys sy parameters.

## Kennisgewings wys nie

- Kennisgewings is dalk af vir Cove. Gaan na Instellings › Toepassings › Cove › Kennisgewings, of laat loop `cove call extension.notification.getStatus`.
- 'n Fokus, soos Moenie Steur Nie of Slaap, versteek dit dalk.
- 'n Kennisgewing met 'n `delay` of 'n `date` kom later. `extension.notification.getPending` lys die wat nog wag.
- Om weer te stuur met dieselfde `id` vervang die vorige een in plaas daarvan om nog een by te voeg.

<a id="files"></a>

## Waar is my lêers?

Lêers wat die SDK vir jou maak, soos foto's wat jy gekies het, skanderings, opnames en skermkiekies van webbladsye, gaan na 'n vouer genaamd `Cove SDK` in die terminaal se tuisvouer: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` en so aan. Metodes gee die volledige pad van elke lêer terug, en daardie pad werk in Python, Node en die terminaal.

Die Lêers-toepassing wys nie hierdie vouer nie. Om 'n lêer te hou, skuif dit na Cove se vouer of 'n projek, of laat die persoon dit stoor met `data.fileExport.save`. Vee lêers uit wat jy nie meer nodig het nie.

Wanneer jy 'n metode 'n lêerpad gee, is 'n volledige pad die veiligste. Relatiewe paaie word verduidelik in [Lêers en paaie](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, of "No module named cove"

Die `cove`-module werk slegs binne Cove op iPhone en iPad.

- Op 'n rekenaar kan dit nie werk nie: daar is geen toestel om mee te praat nie. Skryf die skrip op die rekenaar, en laat loop dit dan in Cove.
- Moenie `pip install cove` of `npm install cove` doen nie. Dit is ander mense se pakkette met dieselfde naam. Cove se eie module is reeds daar.
- In Cove se terminaal het die Linux `node-linux` dit nie (`python3-linux` het dit wel). Gebruik Cove se `python3` of `node`, of `cove call` vanaf enige ander Linux-program.

## Nog steeds vasgehak?

- Laat loop `cove methods` en `cove call app.capabilities.get` en kyk wat hulle oor die metode sê.
- Probeer die bypassende [voorbeeld](examples.md). As dit werk, vergelyk dit met jou skrip.
- Vra ons: [Ondersteuning](https://coveide.app/support/).
