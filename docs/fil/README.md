# Cove SDK

Pagawan ng mga bagay ang iyong iPhone o iPad gamit ang ilang linya ng code: isang paalala tuwing umaga, isang widget na may button, o ang text sa isang larawan. Nakapaloob na ang Cove SDK sa Cove. Walang kailangang i-install, gumagana ito nang offline, at pareho lang ito sa Python, Node, at terminal.

## Ano ang magagawa mo

Ang bawat isa rito ay isang maikling gabay na may kumpletong script, handa nang kopyahin.

- **[Isang widget na may button](guides/water-widget.md)**: Magbilang ng mga baso ng tubig mula sa iyong Home Screen, nang hindi binubuksan ang Cove.
- **[Ang araw mo sa isang notification](guides/morning-agenda.md)**: Ang mga event ngayong araw mula sa iyong kalendaryo, tuwing umaga.
- **[Text mula sa isang larawan](guides/photo-ocr.md)**: Pumili ng larawan at kopyahin ang text na nasa loob nito.
- **[Ibuod ang kinopya mo](guides/summarize-clipboard.md)**: On-device AI ng Apple, libre at pribado.
- **[Mag-save ng web page](guides/save-web-page.md)**: Panatilihin ang anumang artikulo bilang malinis na Markdown.
- **[Safari at ang Share Sheet](guides/safari-and-share.md)**: Magpatakbo ng mga user script sa Safari at magpadala ng mga page, text, o larawan sa Cove.
- **[Patakbuhin mula sa Shortcuts o Siri](guides/shortcuts.md)**: Magpasa ng input at makakuha ng resulta pabalik.
- **[Nasaan ako, at ang lagay ng panahon](guides/location-weather.md)**: Ang iyong address, ang forecast, at mga kapihan sa malapit.
- **[Mga handang halimbawa](examples.md)**: Nasa device mo na. Magbukas ng isa at pindutin ang Run.

## Ang una mong script

Wala pang isang minuto ang aabutin nito. Buksan ang Cove, gumawa ng bagong file na pinangalanang `hello.py` (o `hello.mjs` para sa Node), at i-paste ito:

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

Pindutin ang ▶ (Run) sa kanang itaas ng editor. Sa unang pagkakataon, tatanungin ka ng iOS kung maaaring magpadala ng mga notification ang Cove: i-tap ang Allow. Lalabas ang isang notification, at magsasabi ng hello ang iyong device.

Ganoon lang kasimple ang isang tawag sa SDK: isang pangalan, gaya ng `notify`, at ilang value, gaya ng pamagat. Mas pinapalalim pa ito ng [Pagsisimula](getting-started.md), na may tanong at sagot.

## Ano ang kaya nitong gawin

- Mga notification, widget sa Home Screen, Live Activities, at paghahanap sa Spotlight.
- Ang iyong mga kalendaryo, paalala at contact, lokasyon, mapa, alarm at timer, lagay ng panahon, at Health.
- Mga larawan at camera, pagbabasa ng text at QR code, pagsasalita at pakikinig, pag-play at pag-record ng tunog.
- Ang clipboard, ang Keychain para sa mga password at key, ang file picker, at iCloud Drive.
- Mga alerto, listahan, date picker, preview ng file, at web page, sa screen.
- Shortcuts at Siri, mga link na nagpapatakbo ng iyong mga script, at on-device AI at pagsasalin ng Apple.

Tumatakbo ang lahat sa iyong device. Walang server sa pagitan ang Cove: hindi kailanman umaalis sa iyong iPhone o iPad ang kalendaryo, mga larawan, at lokasyon mo maliban na lang kung ipadala ng sarili mong script ang mga ito sa kung saan.

## Mga salitang makikita mo

- **Method**: isang bagay na kayang gawin ng SDK, gaya ng `pim.calendar.getEvents` (magbasa ng mga event sa kalendaryo). Ang bahagi bago ang huling tuldok ay ang grupo nito: `pim` para sa personal na data, `media` para sa mga larawan at tunog, at iba pa.
- **Parameter**: isang value na ibinibigay mo sa isang method, gaya ng `title` ng isang notification.
- **Permission**: isang beses kang tatanungin ng iOS bago magamit ng Cove ang iyong kalendaryo, mga larawan, lokasyon, at iba pang pribadong bagay. Maaari mong baguhin ang iyong sagot sa ibang pagkakataon sa Settings › Apps › Cove.
- **JSON**: isang simpleng paraan ng pagsulat ng data bilang text, gaya ng `{"title": "Hi"}`. Ginagamit ito ng terminal para sa mga parameter at resulta.
- **Promise at await**: sa Node, nagbabalik ng Promise ang isang tawag, na nangangahulugang "darating ang sagot makalipas ang ilang sandali". Isulat ang `await` sa harap ng tawag para hintayin ito.

## Saan susunod na pupunta

- [Pagsisimula](getting-started.md): ang mga una mong script sa Python, Node, at terminal, hakbang-hakbang.
- [Mga halimbawa](examples.md): ang mga handang script, ano ang ginagawa ng bawat isa, at paano ito buksan.
- [Kapag may nagkaproblema](troubleshooting.md): bawat error sa simpleng salita, at ano ang gagawin.
- [Gamitin kasama ng mga AI assistant](ai-assistants.md): hayaan ang ChatGPT, Claude, Codex, o Cursor na magsulat ng mga Cove script para sa iyo.
- [Mga konsepto](concepts.md): paano gumagana ang mga tawag, pahintulot, background, at file.
- [Galing sa Scriptable](from-scriptable.md): bawat Scriptable API at ano ang gagamitin sa Cove bilang kapalit.
- [Galing sa Pythonista](from-pythonista.md): mga module ng Pythonista sa Cove, ano ang gumagana at ano ang hindi.
- [Python package ng Apple (apple_fm_sdk)](apple-foundation-models.md): ang opisyal na package ng Apple para sa on-device model nito, nakapaloob sa Cove: mga pag-uusap, streaming, at mga tool, gamit ang parehong code tulad ng sa Mac.
- [Sanggunian](reference/index.md): bawat method, na may paggamit sa Python, Node, at terminal at isang halimbawa.

Upang buksan ang mga doc na ito mula sa Cove, patakbuhin ang **Cove SDK: Open Documentation** mula sa Help menu, o mula sa Command Palette (ang nahahanap na listahan ng lahat ng command ng Cove; ⇧⌘P sa keyboard). Binubuksan nito ang mga ito sa website na ito sa iyong wika. May nakapaloob na kopyang Ingles sa Cove para sa mga pagkakataong offline ka.
