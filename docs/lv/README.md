# Cove SDK

Lieciet savam iPhone vai iPad paveikt lietas ar dažām koda rindiņām: atgādinājums katru rītu, logrīks ar pogu, teksts no fotoattēla. Cove SDK ir iebūvēts lietotnē Cove. Nekas nav jāinstalē, tas darbojas bezsaistē un ir vienāds gan Python, gan Node, gan terminālī.

## Ko varat izveidot

Katra no šīm ir īsa recepte ar visu skriptu, kas gatavs kopēšanai.

- **[Logrīks ar pogu](guides/water-widget.md)**: skaitiet izdzertās ūdens glāzes tieši no sākuma ekrāna, neatverot Cove.
- **[Jūsu diena vienā paziņojumā](guides/morning-agenda.md)**: šodienas notikumi no kalendāra katru rītu.
- **[Teksts no fotoattēla](guides/photo-ocr.md)**: izvēlieties fotoattēlu un nokopējiet tajā esošo tekstu.
- **[Apkopojiet nokopēto](guides/summarize-clipboard.md)**: Apple ierīcē iebūvētais mākslīgais intelekts — bez maksas un privāti.
- **[Saglabājiet tīmekļa lapu](guides/save-web-page.md)**: saglabājiet jebkuru rakstu kā tīru Markdown tekstu.
- **[Safari un koplietošanas lapa](guides/safari-and-share.md)**: palaidiet lietotāja skriptus pārlūkā Safari un sūtiet lapas, tekstu vai fotoattēlus uz Cove.
- **[Palaidiet no Saīsnēm vai Siri](guides/shortcuts.md)**: padodiet ievadi un saņemiet rezultātu atpakaļ.
- **[Kur es esmu, un kādi ir laikapstākļi](guides/location-weather.md)**: jūsu adrese, prognoze un tuvākā kafija.
- **[Gatavi piemēri](examples.md)**: jau atrodas jūsu ierīcē. Atveriet kādu un nospiediet Palaist.

## Jūsu pirmais skripts

Tas aizņems mazāk nekā minūti. Atveriet Cove, izveidojiet jaunu failu ar nosaukumu `hello.py` (vai `hello.mjs` priekš Node) un ielīmējiet šo:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
```

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
```

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
```

Nospiediet ▶ (Palaist) redaktora augšējā labajā stūrī. Pirmo reizi iOS pajautās, vai Cove drīkst sūtīt paziņojumus: pieskarieties Atļaut. Parādīsies paziņojums, un jūsu ierīce sasveicināsies.

Tas arī ir viss, kas ir SDK izsaukums: nosaukums, piemēram, `notify`, un dažas vērtības, piemēram, virsraksts. [Darba sākšana](getting-started.md) sper soli tālāk — ar jautājumu un atbildi.

## Ko tas spēj

- Paziņojumi, sākuma ekrāna logrīki, Tiešraides aktivitātes un Spotlight meklēšana.
- Jūsu kalendāri, atgādinājumi un kontakti, atrašanās vieta, kartes, modinātāji un taimeri, laikapstākļi un Veselība.
- Fotoattēli un kamera, teksta un QR kodu lasīšana, runāšana un klausīšanās, skaņas atskaņošana un ierakstīšana.
- Starpliktuve, Keychain parolēm un atslēgām, failu atlasītājs un iCloud Drive.
- Brīdinājumi, saraksti, datuma atlasītāji, failu priekšskatījumi un tīmekļa lapas uz ekrāna.
- Saīsnes un Siri, saites, kas palaiž jūsu skriptus, kā arī Apple ierīcē iebūvētais mākslīgais intelekts un tulkošana.

Viss darbojas jūsu ierīcē. Cove neizmanto nekādu starpniekserveri: jūsu kalendārs, fotoattēli un atrašanās vieta nekad neatstāj jūsu iPhone vai iPad, ja vien jūsu pašu skripts tos kaut kur nenosūta.

## Termini, ar kuriem sastapsieties

- **Metode**: viena darbība, ko SDK spēj paveikt, piemēram, `pim.calendar.getEvents` (nolasīt kalendāra notikumus). Daļa pirms pēdējā punkta ir tās grupa: `pim` ir personas datiem, `media` ir fotoattēliem un skaņai utt.
- **Parametrs**: vērtība, ko nododat metodei, piemēram, paziņojuma `title`.
- **Atļauja**: iOS vienreiz pajautā, pirms Cove drīkst izmantot jūsu kalendāru, fotoattēlus, atrašanās vietu un citas privātas lietas. Atbildi vēlāk varat mainīt sadaļā Iestatījumi › Lietotnes › Cove.
- **JSON**: vienkāršs veids, kā pierakstīt datus kā tekstu, piemēram, `{"title": "Hi"}`. Terminālis to izmanto parametriem un rezultātiem.
- **Promise un await**: Node vidē izsaukums atgriež Promise, kas nozīmē "atbilde pienāks nedaudz vēlāk". Uzrakstiet `await` pirms izsaukuma, lai to sagaidītu.

## Kur doties tālāk

- [Darba sākšana](getting-started.md): jūsu pirmie skripti Python, Node un terminālī soli pa solim.
- [Piemēri](examples.md): gatavie skripti, ko katrs no tiem dara un kā tos atvērt.
- [Kad kaut kas noiet greizi](troubleshooting.md): katra kļūda vienkāršos vārdos un ko darīt.
- [Lietošana ar AI asistentiem](ai-assistants.md): ļaujiet ChatGPT, Claude, Codex vai Cursor uzrakstīt Cove skriptus jūsu vietā.
- [Koncepti](concepts.md): kā darbojas izsaukumi, atļaujas, fona režīms un faili.
- [Pāreja no Scriptable](from-scriptable.md): katra Scriptable API un ko tās vietā izmantot Cove.
- [Pāreja no Pythonista](from-pythonista.md): Pythonista moduļi lietotnē Cove — kas darbojas un kas nē.
- [Apple Python pakotne (apple_fm_sdk)](apple-foundation-models.md): Apple oficiālā pakotne ierīcē iebūvētajam modelim, kas iebūvēta Cove: sarunas, straumēšana un rīki ar tādu pašu kodu kā uz Mac.
- [Atsauce](reference/index.md): katra metode ar Python, Node un termināļa lietojumu un piemēru.

Lai atvērtu šo dokumentāciju no Cove, palaidiet **Cove SDK: Open Documentation** no izvēlnes Help vai no komandu paletes (meklējamā visu Cove komandu saraksta; ⇧⌘P uz tastatūras). Tā atvērsies šajā tīmekļa vietnē jūsu valodā. Angļu valodas kopija ir iebūvēta lietotnē Cove gadījumiem, kad esat bezsaistē.
