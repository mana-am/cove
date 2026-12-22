# Kai kažkas neveikia

Žemiau raskite matytą pranešimą. Kiekvienoje dalyje paprastai paaiškinta, ką jis reiškia ir ką daryti.

## Klaidos iš pirmo žvilgsnio

Kai iškvietimas nepavyksta, jūsų scenarijus sustoja su klaida, turinčia trumpą kodą. Python ir Node rodo `CoveError`, o terminalas išveda `cove: <code>: <message>`.

| Kodas | Ką tai reiškia | Ką daryti |
| --- | --- | --- |
| `permission-denied` | Jūs (arba scenarijų naudojantis žmogus) atsisakėte suteikti leidimą. | Įjunkite jį skiltyje Nustatymai › Programos › Cove. [Daugiau](#permission-denied) |
| `needs-foreground` | Metodas kažką rodo ekrane, bet Cove nėra atidaryta. | Atidarykite Cove ir paleiskite ten. [Daugiau](#needs-foreground) |
| `capability-unavailable` | Šis įrenginys arba iOS versija to padaryti negali. | Patikrinkite su `cove methods`. [Daugiau](#capability-unavailable) |
| `timeout` | Tai užtruko per ilgai, todėl Cove jį sustabdė. | Bandykite dar kartą arba skirkite daugiau laiko. [Daugiau](#timeout) |
| `invalid-input` | Jūsų pateiktos reikšmės trūksta, ji parašyta su klaida arba yra netinkamo tipo. | Palyginkite su metodo puslapiu žinyne. [Daugiau](#invalid-input) |
| `busy` | Šiuo metu tai naudoja kažkas kitas. | Palaukite akimirką ir bandykite dar kartą. |
| `cancelled` | Programa sustabdė iškvietimą: Ctrl+C arba ji baigėsi pirma. | Node aplinkoje naudokite `await` kiekvienam iškvietimui. |
| `unknown-method` | Ši Cove versija neturi tokio metodo. | Patikrinkite rašybą arba atnaujinkite Cove. |
| `native-error` | iOS pranešė apie problemą. | Perskaitykite pranešimą: jame nurodyta, ką pasakė iOS. |
| `needs-app` | Scenarijus veikia už Cove ribų. | Paleiskite jį Cove programoje. [Daugiau](#needs-app) |

Bakstelėjimas „Atšaukti“ dialogo lange ar parinkiklyje nėra klaida. Iškvietimas grąžina `None` Python kalboje ir `null` Node aplinkoje, todėl patikrinkite šią reikšmę.

<a id="permission-denied"></a>

## `permission-denied`: jūs atsisakėte

iOS paklausia vieną kartą, prieš Cove pradedant naudoti privačius duomenis: jūsų kalendorius, priminimus, kontaktus, nuotraukas, vietą, kamerą, mikrofoną ir pan. Jei bakstelėjote „Neleisti“, kiekvienas vėlesnis iškvietimas nepavyks su klaida `permission-denied`, o iOS daugiau neklaus.

Norėdami tai ištaisyti, atidarykite programą „Nustatymai“, eikite į **Programos › Cove** ir įjunkite leidimą. Tada paleiskite scenarijų dar kartą.

> Leidimo prašoma tik tada, kai Cove yra atidaryta ekrane. Naują scenarijų vieną kartą paleiskite Cove programoje ir atsakykite į klausimus prieš paleisdami jį iš valdiklio ar sparčiosios komandos.

<a id="terminal-approval"></a>

## Terminalas klausia „Allow terminal programs to use …?“

Cove terminale gali veikti bet kuri Linux programa, įskaitant jūsų įdiegtas programas. Todėl pirmą kartą terminalo programai skaitant tam tikros rūšies privačius duomenis per `cove call`, pavyzdžiui, jūsų kalendorių, Cove jūsų paklausia vieną kartą. Jūsų atsakymas išsaugomas tos rūšies duomenims.

- Python ir Node scenarijai Cove programoje (`python3`, `node`, mygtukas „Paleisti“) neklausia. Klausia tik kitos terminalo programos.
- Peržiūrėkite savo atsakymus: `cove call app.terminalAccess.list`.
- Apsigalvojote: `cove call app.terminalAccess.reset` pamiršta visus atsakymus, todėl kitą kartą jūsų paklaus vėl. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` pamiršta tik vieną.

Jei pasakėte ne, iškvietimas nepavyks su klaida `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove nėra ekrane

Kai kurie metodai kažką rodo: įspėjimus, sąrašus, parinkiklius, kamerą, bendrinimo lapą. Kitiems Cove reikalinga ekrane dėl kitų priežasčių, pavyzdžiui, norint gauti jūsų dabartinę vietą arba perskaityti iškarpinę. Jie veikia tik tada, kai Cove yra atidaryta.

Scenarijai, paleisti iš valdiklio mygtuko, valdiklio atnaujinimo scenarijaus arba „Sparčiųjų komandų“ veiksmo, kuris neatidaro Cove, veikia be lango. Ten šie metodai nepavyksta su klaida `needs-foreground`.

- Vietoj to paleiskite scenarijų Cove programoje su ▶ arba terminale.
- „Sparčiosiose komandose“ naudokite **Run Command in Cove**: ji pirmiausia atidaro Cove.
- Arba pirmiausia patikrinkite ir padarykite ką nors tylesnio, pavyzdžiui, išsiųskite pranešimą. `app.capabilities.get` pasako, kas šiuo metu veikia. Žr. [Priekinis ir foninis režimai](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: šis įrenginys to negali

Metodas egzistuoja, bet šis įrenginys arba ši iOS versija to padaryti negali. Dažnos priežastys:

- Įrenginiui trūksta aparatinės įrangos: iPad negali skaityti NFC žymų ar atkurti haptinių šablonų, o simuliatoriuje nėra kameros.
- Per sena iOS: įrenginyje veikiantis DI (`ai.local`), vertimas (`ai.translate`) ir žadintuvai (`pim.alarm`) reikalauja iOS 26 arba naujesnės versijos.
- Išjungtas nustatymas: įrenginyje veikiančiam DI reikia, kad „Nustatymuose“ būtų įjungta „Apple Intelligence“.
- Nėra interneto: orams ir žemėlapiams jo reikia.

Terminale įveskite `cove methods`, kad pamatytumėte kiekvieną metodą ir ar jis šiuo metu veikia šiame įrenginyje. Scenarijuje `app.capabilities.get` pateikia tą patį sąrašą su priežastimi. [Pavyzdžiai](examples.md) praleidžia trūkstamą funkciją su trumpu pranešimu, todėl galite nukopijuoti, kaip jie tai daro.

<a id="timeout"></a>

## `timeout`: tai užtruko per ilgai

Kiekvienas metodas turi laiko limitą, todėl scenarijus niekada nelaukia amžinai. Įspėjimai ir parinkikliai jūsų laukia iki dešimties minučių; dauguma kitų iškvietimų – 30 sekundžių. Kiekvieno metodo puslapyje žinyne nurodytas jo limitas.

- Bandykite dar kartą: dažna priežastis yra lėtas tinklas arba užimtas įrenginys.
- Tinklalapiai (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` ir iCloud atsisiuntimai priima parametrą `timeout`: skirkite jiems daugiau sekundžių.

<a id="invalid-input"></a>

## `invalid-input`: neteisinga reikšmė

Parametro trūksta, jis parašytas su klaida arba yra netinkamo tipo (tekstas ten, kur turi būti skaičius). Pirmiausia patikrinkite tai:

- Pavadinimai: Python naudoja pabraukimus (`start_date`), Node naudoja camelCase viename objekte (`{ startDate }`), o terminalas naudoja tokius pačius pavadinimus kaip Node, JSON formatu.
- Datos yra tekstas, pavyzdžiui, `2026-12-15` arba `2026-12-15T09:30`.
- Terminale JSON įdėkite į viengubas kabutes: `cove call ui.toast '{"text":"Hi"}'`.

Klaidos pranešime nurodomas parametro pavadinimas. Kiekvieno metodo puslapyje [žinyne](reference/index.md) išvardyti jo parametrai.

## Pranešimai nerodomi

- Cove pranešimai gali būti išjungti. Patikrinkite Nustatymai › Programos › Cove › Pranešimai arba paleiskite `cove call extension.notification.getStatus`.
- Juos gali slėpti „Susitelkimas“, pavyzdžiui, „Netrukdyti“ arba „Miegas“.
- Pranešimas su `delay` arba `date` ateina vėliau. `extension.notification.getPending` pateikia vis dar laukiančių pranešimų sąrašą.
- Siunčiant dar kartą su tuo pačiu `id`, ankstesnis pranešimas pakeičiamas, o ne pridedamas naujas.

<a id="files"></a>

## Kur yra mano failai?

Failai, kuriuos jums sukuria SDK, pavyzdžiui, jūsų pasirinktos nuotraukos, nuskaitymai, įrašai ir tinklalapių ekrano kopijos, patenka į aplanką `Cove SDK` terminalo namų aplanke: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` ir t. t. Metodai grąžina visą kiekvieno failo kelią, ir tas kelias veikia Python, Node bei terminale.

Programa „Failai“ šio aplanko nerodo. Norėdami išsaugoti failą, perkelkite jį į Cove aplanką arba projektą, arba leiskite žmogui jį išsaugoti su `data.fileExport.save`. Ištrinkite failus, kurių jums nebereikia.

Kai metodui perduodate failo kelią, saugiausia naudoti visą kelią. Santykiniai keliai paaiškinti skiltyje [Failai ir keliai](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app` arba „No module named cove“

Modulis `cove` veikia tik Cove programoje, skirtoje iPhone ir iPad.

- Kompiuteryje jis negali veikti: nėra įrenginio, su kuriuo būtų galima susisiekti. Parašykite scenarijų kompiuteryje, tada paleiskite jį Cove programoje.
- Nenaudokite `pip install cove` ar `npm install cove`. Tai kitų žmonių paketai tuo pačiu pavadinimu. Pačios Cove modulis jau yra įdiegtas.
- Cove terminale Linux `node-linux` jo neturi (`python3-linux` turi). Naudokite Cove `python3` arba `node`, arba `cove call` iš bet kurios kitos Linux programos.

## Vis tiek nepavyksta?

- Paleiskite `cove methods` ir `cove call app.capabilities.get` ir pažiūrėkite, ką jie sako apie šį metodą.
- Išbandykite atitinkamą [pavyzdį](examples.md). Jei jis veikia, palyginkite jį su savo scenarijumi.
- Paklauskite mūsų: [Palaikymas](https://coveide.app/support/).
