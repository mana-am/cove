# Quan alguna cosa falla

Cerca a continuació el missatge que has vist. Cada apartat explica què vol dir amb paraules senzilles i què cal fer-hi.

## Errors d'un cop d'ull

Quan una crida no funciona, l'script s'atura amb un error que té un codi curt. Python i Node mostren un `CoveError`, i el terminal imprimeix `cove: <code>: <message>`.

| Codi | Què vol dir | Què cal fer |
| --- | --- | --- |
| `permission-denied` | Tu (o la persona que fa servir l'script) has denegat un permís. | Activa'l a Configuració › Apps › Cove. [Més](#permission-denied) |
| `needs-foreground` | El mètode mostra alguna cosa en pantalla, però Cove no és obert. | Obre Cove i executa'l allà. [Més](#needs-foreground) |
| `capability-unavailable` | Aquest dispositiu o aquesta versió d'iOS no ho pot fer. | Comprova-ho amb `cove methods`. [Més](#capability-unavailable) |
| `timeout` | Ha trigat massa, així que Cove ho ha aturat. | Torna-ho a provar o dona-li més temps. [Més](#timeout) |
| `invalid-input` | Falta un valor, està mal escrit o és del tipus incorrecte. | Compara-ho amb la pàgina del mètode a la referència. [Més](#invalid-input) |
| `busy` | Una altra cosa ho està fent servir ara mateix. | Espera un moment i torna-ho a provar. |
| `cancelled` | El programa ha aturat la crida: Ctrl+C, o ha acabat abans. | A Node, fes `await` a cada crida. |
| `unknown-method` | Aquesta versió de Cove no té aquest mètode. | Revisa l'ortografia o actualitza Cove. |
| `native-error` | iOS ha informat d'un problema. | Llegeix el missatge: indica què ha dit iOS. |
| `needs-app` | L'script s'executa fora de Cove. | Executa'l dins de Cove. [Més](#needs-app) |

Tocar Cancel·la en un diàleg o un selector no és un error. La crida retorna `None` a Python i `null` a Node, així que comprova-ho.

<a id="permission-denied"></a>

## `permission-denied`: has dit que no

iOS pregunta una vegada abans que Cove pugui accedir a dades privades: calendaris, recordatoris, contactes, fotos, ubicació, càmera, micròfon, etc. Si vas tocar No permetis, totes les crides posteriors fallen amb `permission-denied` i iOS no ho torna a preguntar.

Per solucionar-ho, obre l'app Configuració, ves a **Apps › Cove** i activa el permís. Després, torna a executar l'script.

> Els permisos només es demanen mentre Cove és obert en pantalla. Executa un script nou una vegada dins de Cove i respon les preguntes abans d'iniciar-lo des d'un giny o una drecera.

<a id="terminal-approval"></a>

## El terminal pregunta «Vols permetre que els programes del terminal facin servir …?»

Qualsevol programa de Linux es pot executar al terminal de Cove, inclosos els programes que hagis instal·lat. Per això, la primera vegada que un programa del terminal llegeix un tipus de dada privada amb `cove call`, com ara el calendari, Cove t'ho pregunta una vegada. La teva resposta es desa per a aquell tipus de dada.

- Els scripts de Python i Node a Cove (`python3`, `node`, el botó Executa) no ho pregunten. Només ho fan altres programes del terminal.
- Consulta les teves respostes: `cove call app.terminalAccess.list`.
- Canvia d'opinió: `cove call app.terminalAccess.reset` oblida totes les respostes, de manera que t'ho tornarà a preguntar la propera vegada. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` només n'oblida una.

Si vas dir que no, la crida falla amb `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove no és en pantalla

Alguns mètodes mostren alguna cosa: alertes, llistes, selectors, la càmera, el full de compartir. D'altres necessiten Cove en pantalla per altres motius, com ara la ubicació actual o llegir el porta-retalls. Només funcionen mentre Cove és obert.

Els scripts iniciats des d'un botó de giny, l'script d'actualització d'un giny o una acció de Dreceres que no obri Cove s'executen sense finestra. Allà aquests mètodes fallen amb `needs-foreground`.

- Executa l'script dins de Cove, amb ▶ o al terminal.
- A Dreceres, fes servir **Executa l'ordre a Cove**: primer obre Cove.
- O comprova-ho abans i fes alguna cosa més discreta, com una notificació. `app.capabilities.get` t'indica què funciona ara mateix. Consulta [Primer pla i segon pla](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: aquest dispositiu no ho pot fer

El mètode existeix, però aquest dispositiu o aquesta versió d'iOS no ho pot fer. Motius habituals:

- Al dispositiu li falta el maquinari: un iPad no pot llegir etiquetes NFC ni reproduir patrons hàptics, i el simulador no té càmera.
- La versió d'iOS és massa antiga: la IA al dispositiu (`ai.local`), la traducció (`ai.translate`) i les alarmes (`pim.alarm`) necessiten iOS 26 o posterior.
- Hi ha un ajust desactivat: la IA al dispositiu necessita Apple Intelligence activat a Configuració.
- No hi ha internet: el temps i els mapes en necessiten.

Escriu `cove methods` al terminal per veure tots els mètodes i si funcionen en aquest dispositiu ara mateix. En un script, `app.capabilities.get` dona la mateixa llista, amb el motiu. Els [exemples](examples.md) ometen una funció que falta amb un missatge breu, així que pots copiar com ho fan.

<a id="timeout"></a>

## `timeout`: ha trigat massa

Cada mètode té un límit de temps perquè un script no esperi mai indefinidament. Les alertes i els selectors esperen fins a deu minuts; la majoria de les altres crides, 30 segons. La pàgina de cada mètode a la referència indica el seu límit.

- Torna-ho a provar: una xarxa lenta o un dispositiu ocupat sovint en són la causa.
- Les pàgines web (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` i les descàrregues d'iCloud accepten un paràmetre `timeout`: dona'ls més segons.

<a id="invalid-input"></a>

## `invalid-input`: un valor és incorrecte

Falta un paràmetre, està mal escrit o és del tipus incorrecte (text on hi hauria d'haver un número). Comprova primer això:

- Noms: Python fa servir guions baixos (`start_date`), Node fa servir camelCase en un sol objecte (`{ startDate }`), i el terminal fa servir els mateixos noms que Node, en JSON.
- Les dates són text com ara `2026-12-15` o `2026-12-15T09:30`.
- Al terminal, posa el JSON entre cometes simples: `cove call ui.toast '{"text":"Hi"}'`.

El missatge d'error indica el nom del paràmetre. La pàgina de cada mètode a la [referència](reference/index.md) llista els seus paràmetres.

## Les notificacions no es mostren

- Potser les notificacions estan desactivades per a Cove. Comprova Configuració › Apps › Cove › Notificacions, o executa `cove call extension.notification.getStatus`.
- Un Mode de concentració, com ara No molestar o Descans, les pot amagar.
- Una notificació amb `delay` o `date` arriba més tard. `extension.notification.getPending` llista les que encara esperen.
- Tornar a enviar amb el mateix `id` substitueix l'anterior en lloc d'afegir-ne una altra.

<a id="files"></a>

## On són els meus arxius?

Els arxius que l'SDK crea per a tu, com ara fotos que hagis triat, escanejos, gravacions i captures de pàgines web, van a una carpeta anomenada `Cove SDK` dins la carpeta inicial del terminal: `~/Cove SDK/Photos`, `~/Cove SDK/Scans`, etc. Els mètodes retornen el camí complet de cada arxiu, i aquest camí funciona a Python, Node i el terminal.

L'app Arxius no mostra aquesta carpeta. Per conservar un arxiu, mou-lo a la carpeta de Cove o a un projecte, o deixa que la persona el desi amb `data.fileExport.save`. Suprimeix els arxius que ja no necessitis.

Quan passes un camí d'arxiu a un mètode, el més segur és fer servir un camí complet. Els camins relatius s'expliquen a [Arxius i camins](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, o «No module named cove»

El mòdul `cove` només funciona dins de Cove a l'iPhone i l'iPad.

- En un ordinador no pot funcionar: no hi ha cap dispositiu amb qui parlar. Escriu l'script a l'ordinador i després executa'l a Cove.
- No facis `pip install cove` ni `npm install cove`. Són paquets d'altres persones amb el mateix nom. El mòdul propi de Cove ja hi és.
- Al terminal de Cove, el `node-linux` de Linux no el té (`python3-linux` sí). Fes servir el `python3` o el `node` de Cove, o `cove call` des de qualsevol altre programa de Linux.

## Encara encallat?

- Executa `cove methods` i `cove call app.capabilities.get` i mira què diuen sobre el mètode.
- Prova l'[exemple](examples.md) corresponent. Si funciona, compara'l amb el teu script.
- Pregunta'ns-ho: [Suport](https://coveide.app/support/).
