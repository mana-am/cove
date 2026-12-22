# Cove SDK

Fanya iPhone au iPad yako ifanye mambo kwa mistari michache ya msimbo: kikumbusho kila asubuhi, wijeti yenye kitufe, maandishi yaliyo kwenye picha. Cove SDK imejengwa ndani ya Cove. Hakuna cha kusakinisha, inafanya kazi nje ya mtandao, na ni sawa katika Python, Node na terminal.

## Unachoweza kutengeneza

Kila kimoja kati ya hivi ni kichocheo kifupi chenye hati nzima, tayari kunakili.

- **[Wijeti yenye kitufe](guides/water-widget.md)**: Hesabu glasi za maji kutoka Skrini ya Mwanzo, bila kufungua Cove.
- **[Siku yako katika arifa moja](guides/morning-agenda.md)**: Matukio ya leo kutoka kwenye kalenda yako, kila asubuhi.
- **[Maandishi kutoka kwenye picha](guides/photo-ocr.md)**: Chagua picha na unakili maandishi yaliyo ndani yake.
- **[Fupisha ulichonakili](guides/summarize-clipboard.md)**: AI ya Apple kwenye kifaa, bure na ya faragha.
- **[Hifadhi ukurasa wa wavuti](guides/save-web-page.md)**: Hifadhi makala yoyote kama Markdown safi.
- **[Safari na Share Sheet](guides/safari-and-share.md)**: Endesha hati za mtumiaji katika Safari na utume kurasa, maandishi au picha kwenda Cove.
- **[Iendeshe kutoka Shortcuts au Siri](guides/shortcuts.md)**: Ingiza data na upate matokeo.
- **[Niko wapi, na hali ya hewa](guides/location-weather.md)**: Anwani yako, utabiri wa hali ya hewa na kahawa iliyo karibu.
- **[Mifano iliyo tayari](examples.md)**: Tayari ipo kwenye kifaa chako. Fungua mmoja na ubonyeze Run.

## Hati yako ya kwanza

Hii inachukua chini ya dakika moja. Fungua Cove, tengeneza faili mpya inayoitwa `hello.py` (au `hello.mjs` kwa Node), na ubandike hii:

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

Bonyeza ▶ (Run) juu kulia mwa kihariri. Mara ya kwanza, iOS inauliza ikiwa Cove inaweza kutuma arifa: gusa Allow. Arifa inaonekana, na kifaa chako kinasema hello.

Hivyo ndivyo wito wa SDK ulivyo: jina, kama vile `notify`, na thamani chache, kama vile kichwa. [Kuanza](getting-started.md) inaenda hatua moja mbele zaidi, ikiwa na swali na jibu.

## Inachoweza kufanya

- Arifa, wijeti za Skrini ya Mwanzo, Live Activities na utafutaji wa Spotlight.
- Kalenda zako, vikumbusho na anwani, eneo lako, ramani, kengele na vipima muda, hali ya hewa na Health.
- Picha na kamera, kusoma maandishi na misimbo ya QR, kuzungumza na kusikiliza, kucheza na kurekodi sauti.
- Ubao wa kunakili, Keychain ya nywila na funguo, kiteua faili na iCloud Drive.
- Tahadhari, orodha, viteua tarehe, hakikisho za faili na kurasa za wavuti, kwenye skrini.
- Shortcuts na Siri, viungo vinavyoendesha hati zako, na AI na tafsiri ya Apple kwenye kifaa.

Kila kitu kinaendeshwa kwenye kifaa chako. Cove haina seva katikati: kalenda yako, picha na eneo haviondoki kamwe kwenye iPhone au iPad yako isipokuwa hati yako mwenyewe izitume mahali fulani.

## Maneno utakayoyaona

- **Method**: kitu kimoja ambacho SDK inaweza kufanya, kama vile `pim.calendar.getEvents` (kusoma matukio ya kalenda). Sehemu iliyo kabla ya nukta ya mwisho ni kundi lake: `pim` kwa data ya kibinafsi, `media` kwa picha na sauti, na kadhalika.
- **Parameter**: thamani unayopa method, kama vile `title` ya arifa.
- **Permission**: iOS inakuuliza mara moja kabla Cove haijaweza kutumia kalenda yako, picha, eneo na mambo mengine ya faragha. Unaweza kubadilisha jibu lako baadaye katika Settings › Apps › Cove.
- **JSON**: njia rahisi ya kuandika data kama maandishi, kama vile `{"title": "Hi"}`. Terminal inaitumia kwa parameters na matokeo.
- **Promise na await**: katika Node, wito unarudisha Promise, ambayo ina maana "jibu linakuja baadaye kidogo". Andika `await` mbele ya wito ili kulisubiri.

## Pa kwenda baadaye

- [Kuanza](getting-started.md): hati zako za kwanza katika Python, Node na terminal, hatua kwa hatua.
- [Mifano](examples.md): hati zilizo tayari, kile ambacho kila moja inafanya na jinsi ya kuifungua.
- [Wakati kitu kinapoenda vibaya](troubleshooting.md): kila hitilafu kwa maneno rahisi, na cha kufanya.
- [Tumia na wasaidizi wa AI](ai-assistants.md): acha ChatGPT, Claude, Codex au Cursor zikuandikie hati za Cove.
- [Dhana](concepts.md): jinsi miito, ruhusa, uendeshaji wa chinichini na faili zinavyofanya kazi.
- [Kutoka Scriptable](from-scriptable.md): kila API ya Scriptable na kile cha kutumia katika Cove badala yake.
- [Kutoka Pythonista](from-pythonista.md): moduli za Pythonista katika Cove, kinachofanya kazi na kisichofanya kazi.
- [Kifurushi cha Python cha Apple (apple_fm_sdk)](apple-foundation-models.md): kifurushi rasmi cha Apple kwa modeli yake kwenye kifaa, kilichojengwa ndani ya Cove: mazungumzo, utiririshaji na zana, kwa msimbo sawa na kwenye Mac.
- [Marejeleo](reference/index.md): kila method, ikiwa na matumizi ya Python, Node na terminal pamoja na mfano.

Ili kufungua nyaraka hizi kutoka Cove, endesha **Cove SDK: Open Documentation** kutoka kwenye menyu ya Help, au kutoka Command Palette (orodha inayoweza kutafutwa ya amri zote za Cove; ⇧⌘P kwenye kibodi). Inazifungua kwenye tovuti hii katika lugha yako. Nakala ya Kiingereza imejengwa ndani ya Cove kwa wakati unapokuwa nje ya mtandao.
