# Kapag may hindi gumana

Hanapin sa ibaba ang mensaheng nakita mo. Sinasabi ng bawat bahagi kung ano ang ibig sabihin nito sa simpleng salita at kung ano ang dapat gawin.

## Mga error sa isang tingin

Kapag hindi gumana ang isang call, hihinto ang iyong script na may error na may maikling code. Nagpapakita ang Python at Node ng `CoveError`, at nagpi-print ang terminal ng `cove: <code>: <message>`.

| Code | Ano ang ibig sabihin | Ano ang gagawin |
| --- | --- | --- |
| `permission-denied` | Ikaw (o ang gumagamit ng script) ay tumanggi sa isang pahintulot. | I-on ito sa Mga Setting › Mga App › Cove. [Higit pa](#permission-denied) |
| `needs-foreground` | May ipinapakita sa screen ang method, pero hindi nakabukas ang Cove. | Buksan ang Cove at doon ito patakbuhin. [Higit pa](#needs-foreground) |
| `capability-unavailable` | Hindi ito kayang gawin ng device o bersyon ng iOS na ito. | Tingnan gamit ang `cove methods`. [Higit pa](#capability-unavailable) |
| `timeout` | Masyadong matagal ito, kaya pinatigil ito ng Cove. | Subukan ulit, o bigyan ito ng mas mahabang oras. [Higit pa](#timeout) |
| `invalid-input` | Ang ibinigay mong value ay kulang, mali ang baybay, o maling uri. | Ihambing sa page ng method sa reference. [Higit pa](#invalid-input) |
| `busy` | May ibang gumagamit nito ngayon. | Maghintay sandali at subukan ulit. |
| `cancelled` | Pinatigil ng program ang call: Ctrl+C, o nauna itong natapos. | Sa Node, i-`await` ang bawat call. |
| `unknown-method` | Walang ganyang method ang Cove na ito. | Tingnan ang baybay, o i-update ang Cove. |
| `native-error` | Nag-ulat ng problema ang iOS. | Basahin ang mensahe: sinasabi nito kung ano ang sinabi ng iOS. |
| `needs-app` | Tumatakbo ang script sa labas ng Cove. | Patakbuhin ito sa Cove. [Higit pa](#needs-app) |

Ang pag-tap sa Kanselahin sa isang dialog o picker ay hindi error. Nagbabalik ang call ng `None` sa Python at `null` sa Node, kaya suriin ito.

<a id="permission-denied"></a>

## `permission-denied`: tumanggi ka

Nagbibigay ng tanong ang iOS nang isang beses bago magamit ng Cove ang mga pribadong bagay: ang iyong mga kalendaryo, paalala, contact, litrato, lokasyon, camera, mikropono, at iba pa. Kung na-tap mo ang Huwag Payagan, lahat ng susunod na call ay mabibigo na may `permission-denied`, at hindi na magtatanong ulit ang iOS.

Para ayusin ito, buksan ang Mga Setting app, pumunta sa **Mga App › Cove**, at i-on ang pahintulot. Pagkatapos, patakbuhin ulit ang script.

> Tinatanong lang ang pahintulot habang nakabukas sa screen ang Cove. Patakbuhin nang isang beses ang bagong script sa Cove at sagutin ang mga tanong bago mo ito simulan mula sa isang widget o shortcut.

<a id="terminal-approval"></a>

## Nagtatanong ang terminal ng "Payagan ang mga terminal program na gamitin ang …?"

Kahit anong Linux program ay puwedeng tumakbo sa terminal ng Cove, kasama ang mga program na in-install mo. Kaya sa unang pagkakataon na magbasa ang isang terminal program ng isang uri ng pribadong data gamit ang `cove call`, gaya ng iyong kalendaryo, magtatanong sa iyo ang Cove nang isang beses. Nakatago ang sagot mo para sa uring iyon ng data.

- Hindi nagtatanong ang mga Python at Node script sa Cove (`python3`, `node`, ang Run button). Ang ibang mga terminal program lang ang nagtatanong.
- Tingnan ang mga sagot mo: `cove call app.terminalAccess.list`.
- Magbago ng isip: binubura ng `cove call app.terminalAccess.reset` ang lahat ng sagot, kaya tatanungin ka ulit sa susunod. Binubura lang ng `cove call app.terminalAccess.reset '{"kind":"calendar"}'` ang isa.

Kung tumanggi ka, mabibigo ang call na may `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: wala sa screen ang Cove

May mga method na nagpapakita ng isang bagay: mga alerto, listahan, picker, camera, share sheet. Ang iba ay nangangailangan ng Cove sa screen para sa ibang dahilan, gaya ng kasalukuyan mong lokasyon o pagbabasa ng clipboard. Gumagana lang ang mga ito habang nakabukas ang Cove.

Ang mga script na sinimulan mula sa isang widget button, refresh script ng widget, o pagkilos sa Mga Shortcut na hindi nagbubukas ng Cove ay tumatakbo nang walang window. Doon, nabibigo ang mga method na ito na may `needs-foreground`.

- Patakbuhin na lang ang script sa Cove, gamit ang ▶ o sa terminal.
- Sa Mga Shortcut, gamitin ang **Run Command in Cove**: binubukas muna nito ang Cove.
- O suriin muna at gumawa ng mas tahimik na bagay, gaya ng abiso. Sinasabi sa iyo ng `app.capabilities.get` kung ano ang gumagana ngayon. Tingnan ang [Foreground at background](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: hindi ito kayang gawin ng device na ito

Umiiral ang method, pero hindi ito kayang gawin ng device na ito o ng bersyong ito ng iOS. Mga karaniwang dahilan:

- Kulang sa hardware ang device: hindi makapagbasa ng NFC tag o makapagpatugtog ng haptic pattern ang iPad, at walang camera ang simulator.
- Masyadong luma ang iOS: ang on-device AI (`ai.local`), pagsasalin (`ai.translate`), at mga alarm (`pim.alarm`) ay nangangailangan ng iOS 26 o mas bago.
- Naka-off ang isang setting: kailangan ng on-device AI na naka-on ang Apple Intelligence sa Mga Setting.
- Walang internet: kailangan ito ng panahon at mga mapa.

I-type ang `cove methods` sa terminal para makita ang bawat method at kung gumagana ito sa device na ito ngayon. Sa isang script, nagbibigay ang `app.capabilities.get` ng parehong listahan, kasama ang dahilan. Nilalaktawan ng mga [halimbawa](examples.md) ang kulang na feature na may maikling mensahe, kaya puwede mong kopyahin kung paano nila ito ginagawa.

<a id="timeout"></a>

## `timeout`: masyadong matagal

Bawat method ay may time limit, kaya hindi kailanman maghihintay nang habambuhay ang isang script. Naghihintay sa iyo ang mga alerto at picker nang hanggang sampung minuto; karamihan sa ibang call ay 30 segundo. Nakasaad sa page ng bawat method sa reference ang limit nito.

- Subukan ulit: madalas na dahilan ang mabagal na network o abalang device.
- Ang mga web page (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run`, at mga pag-download sa iCloud ay tumatanggap ng `timeout` parameter: bigyan sila ng mas maraming segundo.

<a id="invalid-input"></a>

## `invalid-input`: mali ang isang value

May kulang na parameter, mali ang baybay, o maling uri (text kung saan numero ang kailangan). Suriin muna ang mga ito:

- Mga pangalan: gumagamit ang Python ng mga underscore (`start_date`), gumagamit ang Node ng camelCase sa isang object (`{ startDate }`), at parehong pangalan ng Node ang gamit ng terminal, sa JSON.
- Ang mga petsa ay text gaya ng `2026-12-15` o `2026-12-15T09:30`.
- Sa terminal, ilagay ang JSON sa loob ng mga single quote: `cove call ui.toast '{"text":"Hi"}'`.

Pinapangalanan ng error message ang parameter. Nakalista sa page ng bawat method sa [reference](reference/index.md) ang mga parameter nito.

## Hindi lumalabas ang mga abiso

- Baka naka-off ang mga abiso para sa Cove. Tingnan ang Mga Setting › Mga App › Cove › Mga Abiso, o patakbuhin ang `cove call extension.notification.getStatus`.
- Baka itinatago ito ng isang Focus, gaya ng Do Not Disturb o Sleep.
- Darating nang mas huli ang abisong may `delay` o `date`. Inililista ng `extension.notification.getPending` ang mga naghihintay pa.
- Ang pagpapadala ulit gamit ang parehong `id` ay pumapalit sa nauna sa halip na magdagdag ng bago.

<a id="files"></a>

## Nasaan ang mga file ko?

Ang mga file na ginagawa ng SDK para sa iyo, gaya ng mga litratong pinili mo, mga scan, mga recording, at mga screenshot ng web page, ay napupunta sa isang folder na tinatawag na `Cove SDK` sa home folder ng terminal: `~/Cove SDK/Photos`, `~/Cove SDK/Scans`, at iba pa. Ibinabalik ng mga method ang buong path ng bawat file, at gumagana ang path na iyon sa Python, Node, at sa terminal.

Hindi ipinapakita ng Mga File app ang folder na ito. Para itago ang isang file, ilipat ito sa folder ng Cove o sa isang project, o hayaang i-save ito ng tao gamit ang `data.fileExport.save`. Burahin ang mga file na hindi mo na kailangan.

Kapag nagbibigay ka ng file path sa isang method, pinakaligtas ang buong path. Ipinaliwanag ang mga relative path sa [Mga file at path](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, o "No module named cove"

Gumagana lang ang `cove` module sa loob ng Cove sa iPhone at iPad.

- Sa computer, hindi ito gagana: walang device na makakausap. Isulat ang script sa computer, pagkatapos ay patakbuhin ito sa Cove.
- Huwag mag-`pip install cove` o `npm install cove`. Ibang package ng ibang tao ang mga iyon na kapareho ng pangalan. Naroon na ang sariling module ng Cove.
- Sa terminal ng Cove, wala nito ang Linux `node-linux` (mayroon ang `python3-linux`). Gamitin ang `python3` o `node` ng Cove, o `cove call` mula sa kahit anong ibang Linux program.

## Hindi pa rin gumagana?

- Patakbuhin ang `cove methods` at `cove call app.capabilities.get` at tingnan kung ano ang sinasabi nila tungkol sa method.
- Subukan ang katugmang [halimbawa](examples.md). Kung gumagana ito, ihambing ito sa iyong script.
- Magtanong sa amin: [Suporta](https://coveide.app/support/).
