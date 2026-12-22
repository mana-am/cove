# Fupisha maandishi yaliyonakiliwa kwa modeli iliyo kwenye kifaa

`ai.local.generate` hujibu ombi kwa kutumia modeli ya Apple iliyo kwenye kifaa. Hivyo, skripti inaweza kusoma maandishi uliyonakili, kuyafupisha na kurudisha muhtasari kwenye ubao wa kunakili. Yote hufanyika kwenye kifaa bila intaneti.

## Utakachounda

Nakili makala au ujumbe mrefu na uendeshe skripti. Kidirisha kitaonyesha muhtasari wa sentensi tatu. Gusa Copy ili kuweka muhtasari kwenye ubao wa kunakili badala ya maandishi ya awali.

## Unachohitaji

- iOS au iPadOS 26 au toleo jipya zaidi, kifaa kinachotumia Apple Intelligence na Apple Intelligence ikiwa imewashwa kwenye Settings.
- Cove iwe wazi kwenye skrini ili iweze kusoma ubao wa kunakili na kuonyesha kidirisha.
- Huhitaji intaneti wala ufunguo wa API. Maandishi yote hubaki kwenye kifaa.

Modeli hii ndogo inafaa kwa kufupisha, kuandika upya na kuchomoa taarifa. Uwezo wake wa kujibu maswali yanayotegemea maarifa ya nje ni mdogo.

## Hakikisha modeli iko tayari

```python
import cove

print(cove.ai.local.get_status())
```

`available` huwa true modeli inapoweza kutumika. Isipopatikana, `reason` huonyesha sababu, `os` (toleo la mfumo ni la kabla ya 26) au `device`. `detail` hutoa maelezo zaidi, kama `appleIntelligenceNotEnabled` au `modelNotReady` (bado inapakuliwa). `message` ni sentensi unayoweza kuonyesha.

<a id="in-python"></a>

## Skripti ya Python

Ihifadhi kama `Scripts/summarize.py`.

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()` na `cove.copy()` ni majina mafupi ya `cove.data.clipboard.read()` na `cove.data.clipboard.write()`.
- `ui.alert` hurudisha nambari ya nafasi ya kitufe kilichoguswa. Copy iko katika nafasi ya 0. Kidirisha kikifungwa bila kuchagua kitufe, hurudisha `None`.
- Skripti huchukua hadi vibambo 12,000 vya kwanza. Modeli ina kikomo cha kiasi cha maandishi inayoweza kusoma kwa wakati mmoja, hivyo maandishi marefu sana husababisha hitilafu.

<a id="in-node"></a>

## Skripti ya Node

Ihifadhi kama `Scripts/summarize.mjs`.

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## Jinsi ya kuiendesha

Nakili maandishi, rudi kwenye Cove, kisha gusa Run au andika amri hii kwenye terminali:

```sh
python3 Scripts/summarize.py
```

Mfumo unaweza kuuliza kama Cove inaruhusiwa kubandika maandishi kutoka kwenye programu nyingine. Gusa Allow Paste.

## Majibu yenye muundo maalumu

`ai.local.generate_object` (Node: `ai.local.generateObject`) hurudisha data inayofuata muundo wa JSON Schema. Kwa mfano, inaweza kuorodhesha mambo ya kufanya yaliyotajwa katika ujumbe:

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

Jibu hufuata muundo huo kila mara. Thamani ya `description` ya kila sifa huielekeza modeli.

## Matatizo yanayoweza kutokea

- `capability-unavailable`: Modeli haiwezi kutumika hapa. `ai.local.getStatus()` hueleza sababu.
- `needs-foreground`: Ili kusoma ubao wa kunakili na kuonyesha kidirisha, Cove lazima iwe wazi kwenye skrini. Ukiendesha skripti kwa kitufe cha wijeti au njia ya mkato inayoendeshwa chinichini, ipe maandishi kama ingizo la njia hiyo ya mkato na utume muhtasari kama arifa.
- `invalid-input`: Ombi na jibu yanazidi kikomo cha modeli au maandishi yako katika lugha ambayo modeli haitumii. `status["languages"]` huorodhesha lugha zinazotumika.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Hatua zinazofuata

- Mifano iliyo tayari kuendeshwa kwenye folda ya `cove-sdk` katika Examples za Cove: `web_summary.mjs` hufupisha ukurasa wa wavuti au kueleza kwa nini modeli haipatikani, na `clipboard.mjs` husafisha maandishi yaliyonakiliwa.
- Tafsiri muhtasari bila intaneti kwa kutumia [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Soma muhtasari kwa sauti kwa kutumia `cove.speak(text=summary)`.
- Fupisha kurasa za wavuti: [Hifadhi ukurasa wa wavuti kama Markdown](save-web-page.md).
