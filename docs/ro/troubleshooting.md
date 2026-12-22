# Când ceva nu merge bine

Găsește mesajul pe care l-ai văzut mai jos. Fiecare secțiune explică pe scurt ce înseamnă și ce ai de făcut.

## Erorile pe scurt

Când un apel nu funcționează, scriptul se oprește cu o eroare care are un cod scurt. Python și Node afișează un `CoveError`, iar terminalul afișează `cove: <code>: <message>`.

| Cod | Ce înseamnă | Ce să faci |
| --- | --- | --- |
| `permission-denied` | Tu (sau persoana care folosește scriptul) ai refuzat o permisiune. | Activeaz-o din Configurări › Aplicații › Cove. [Mai multe](#permission-denied) |
| `needs-foreground` | Metoda afișează ceva pe ecran, dar Cove nu este deschis. | Deschide Cove și rulează acolo. [Mai multe](#needs-foreground) |
| `capability-unavailable` | Acest dispozitiv sau această versiune de iOS nu poate face asta. | Verifică cu `cove methods`. [Mai multe](#capability-unavailable) |
| `timeout` | A durat prea mult, așa că Cove l-a oprit. | Încearcă din nou sau acordă-i mai mult timp. [Mai multe](#timeout) |
| `invalid-input` | O valoare pe care ai dat-o lipsește, este scrisă greșit sau are tipul greșit. | Compară cu pagina metodei din referință. [Mai multe](#invalid-input) |
| `busy` | Altceva îl folosește chiar acum. | Așteaptă o clipă și încearcă din nou. |
| `cancelled` | Programul a oprit apelul: Ctrl+C sau s-a încheiat mai devreme. | În Node, folosește `await` la fiecare apel. |
| `unknown-method` | Această versiune de Cove nu are metoda respectivă. | Verifică scrierea sau actualizează Cove. |
| `native-error` | iOS a raportat o problemă. | Citește mesajul: spune exact ce a transmis iOS. |
| `needs-app` | Scriptul rulează în afara Cove. | Rulează-l în Cove. [Mai multe](#needs-app) |

Atingerea butonului Anulați într-o fereastră de dialog sau într-un selector nu este o eroare. Apelul returnează `None` în Python și `null` în Node, așa că verifică această valoare.

<a id="permission-denied"></a>

## `permission-denied`: ai refuzat permisiunea

iOS întreabă o singură dată înainte ca Cove să poată folosi date personale: calendarele, mementourile, contactele, pozele, localizarea, camera, microfonul și așa mai departe. Dacă ai atins Nu permiteți, fiecare apel ulterior eșuează cu `permission-denied`, iar iOS nu mai întreabă din nou.

Pentru a remedia problema, deschide aplicația Configurări, mergi la **Aplicații › Cove** și activează permisiunea. Apoi rulează scriptul din nou.

> O permisiune este cerută doar cât timp Cove este deschis pe ecran. Rulează un script nou o dată în Cove și răspunde la întrebări înainte de a-l porni dintr-un widget sau dintr-o scurtătură.

<a id="terminal-approval"></a>

## Terminalul întreabă „Allow terminal programs to use …?”

Orice program Linux poate rula în terminalul Cove, inclusiv programele pe care le-ai instalat tu. Așa că, prima dată când un program din terminal citește un tip de date personale cu `cove call`, cum ar fi calendarul tău, Cove te întreabă o singură dată. Răspunsul tău este păstrat pentru acel tip de date.

- Scripturile Python și Node din Cove (`python3`, `node`, butonul Run) nu întreabă. Doar alte programe din terminal fac asta.
- Vezi răspunsurile tale: `cove call app.terminalAccess.list`.
- Te-ai răzgândit: `cove call app.terminalAccess.reset` uită toate răspunsurile, așa că vei fi întrebat din nou data viitoare. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` uită doar unul singur.

Dacă ai răspuns nu, apelul eșuează cu `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove nu este pe ecran

Unele metode afișează ceva: alerte, liste, selectoare, camera, foaia de partajare. Altele au nevoie de Cove pe ecran din alte motive, cum ar fi localizarea curentă sau citirea clipboardului. Ele funcționează doar cât timp Cove este deschis.

Scripturile pornite dintr-un buton de widget, dintr-un script de reîmprospătare al unui widget sau dintr-o acțiune Scurtături care nu deschide Cove rulează fără o fereastră. Acolo aceste metode eșuează cu `needs-foreground`.

- Rulează în schimb scriptul în Cove, cu ▶ sau în terminal.
- În Scurtături, folosește **Run Command in Cove**: aceasta deschide mai întâi Cove.
- Sau verifică mai întâi și fă ceva mai discret, cum ar fi o notificare. `app.capabilities.get` îți spune ce funcționează chiar acum. Vezi [Prim-plan și fundal](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: acest dispozitiv nu poate face asta

Metoda există, dar acest dispozitiv sau această versiune de iOS nu o poate executa. Motive frecvente:

- Dispozitivului îi lipsește hardware-ul: un iPad nu poate citi etichete NFC sau reda șabloane haptice, iar simulatorul nu are cameră.
- iOS este prea vechi: AI pe dispozitiv (`ai.local`), traducerea (`ai.translate`) și alarmele (`pim.alarm`) necesită iOS 26 sau o versiune ulterioară.
- O configurare este dezactivată: AI pe dispozitiv necesită activarea Apple Intelligence din Configurări.
- Nu există conexiune la internet: vremea și hărțile au nevoie de ea.

Tastează `cove methods` în terminal pentru a vedea fiecare metodă și dacă funcționează pe acest dispozitiv chiar acum. Într-un script, `app.capabilities.get` oferă aceeași listă, împreună cu motivul. [Exemplele](examples.md) sar peste o funcție lipsă cu un mesaj scurt, așa că poți copia modul în care procedează.

<a id="timeout"></a>

## `timeout`: a durat prea mult

Fiecare metodă are o limită de timp, astfel încât un script să nu aștepte la nesfârșit. Alertele și selectoarele așteaptă până la zece minute; majoritatea celorlalte apeluri 30 de secunde. Pagina fiecărei metode din referință menționează limita ei.

- Încearcă din nou: o rețea lentă sau un dispozitiv ocupat este adesea motivul.
- Paginile web (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` și descărcările iCloud acceptă un parametru `timeout`: acordă-le mai multe secunde.

<a id="invalid-input"></a>

## `invalid-input`: o valoare este greșită

Un parametru lipsește, este scris greșit sau are tipul greșit (text unde ar trebui să fie un număr). Verifică mai întâi aceste lucruri:

- Numele: Python folosește liniuțe de subliniere (`start_date`), Node folosește camelCase într-un singur obiect (`{ startDate }`), iar terminalul folosește aceleași nume ca Node, în JSON.
- Datele sunt text, cum ar fi `2026-12-15` sau `2026-12-15T09:30`.
- În terminal, pune JSON-ul între ghilimele simple: `cove call ui.toast '{"text":"Hi"}'`.

Mesajul de eroare indică numele parametrului. Pagina fiecărei metode din [referință](reference/index.md) enumeră parametrii săi.

## Notificările nu apar

- Notificările ar putea fi dezactivate pentru Cove. Verifică Configurări › Aplicații › Cove › Notificări sau rulează `cove call extension.notification.getStatus`.
- O stare de Concentrare, cum ar fi Nu deranjați sau Somn, le poate ascunde.
- O notificare cu `delay` sau `date` sosește mai târziu. `extension.notification.getPending` afișează notificările care încă așteaptă.
- Trimiterea din nou cu același `id` o înlocuiește pe cea anterioară în loc să adauge alta.

<a id="files"></a>

## Unde sunt fișierele mele?

Fișierele pe care SDK-ul le creează pentru tine, cum ar fi pozele alese, scanările, înregistrările și capturile de ecran ale paginilor web, ajung într-un dosar numit `Cove SDK` din dosarul principal al terminalului: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` și așa mai departe. Metodele returnează calea completă a fiecărui fișier, iar acea cale funcționează în Python, Node și terminal.

Aplicația Fișiere nu afișează acest dosar. Pentru a păstra un fișier, mută-l în dosarul Cove sau într-un proiect, ori lasă utilizatorul să îl salveze cu `data.fileExport.save`. Șterge fișierele de care nu mai ai nevoie.

Când dai unei metode o cale de fișier, o cale completă este cea mai sigură. Căile relative sunt explicate în [Fișiere și căi](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app` sau „No module named cove”

Modulul `cove` funcționează doar în interiorul aplicației Cove pe iPhone și iPad.

- Pe un computer nu poate funcționa: nu există niciun dispozitiv cu care să comunice. Scrie scriptul pe computer, apoi rulează-l în Cove.
- Nu rula `pip install cove` sau `npm install cove`. Acelea sunt pachete ale altor persoane cu același nume. Modulul propriu al Cove este deja acolo.
- În terminalul Cove, varianta Linux `node-linux` nu îl are (`python3-linux` îl are). Folosește `python3` sau `node` din Cove, ori `cove call` din orice alt program Linux.

## Încă te-ai blocat?

- Rulează `cove methods` și `cove call app.capabilities.get` și vezi ce spun despre metodă.
- Încearcă [exemplul](examples.md) corespunzător. Dacă funcționează, compară-l cu scriptul tău.
- Întreabă-ne: [Asistență](https://coveide.app/support/).
