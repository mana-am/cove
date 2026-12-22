# શરૂઆત

તમારી પહેલી Cove SDK સ્ક્રિપ્ટમાં થોડી જ મિનિટો લાગે છે: તે એક નોટિફિકેશન મોકલે છે અને મોટેથી હેલો કહે છે. તમારે ફક્ત Cove ની જરૂર છે અને બીજું કંઈ નહીં: `cove` મોડ્યુલ (Cove નો તે ભાગ જેની સાથે તમારી સ્ક્રિપ્ટ્સ વાત કરે છે) અંદર જ સામેલ છે, એટલે કંઈ ઇન્સ્ટોલ કરવાની જરૂર નથી.

## Python

Cove માં તમે ખોલેલા કોઈપણ ફોલ્ડરમાં `hello.py` નામની ફાઇલ બનાવો:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

એડિટરની ઉપર જમણી બાજુએ ▶ (Run) દબાવો, અથવા Cove ના ટર્મિનલમાં `python3 hello.py` ટાઇપ કરો. પહેલી વાર, iOS પૂછશે કે શું Cove નોટિફિકેશન મોકલી શકે છે: મંજૂર કરો પર ટૅપ કરો. પછી નોટિફિકેશન દેખાશે, અને તમારું ડિવાઇસ "Hello from Cove" બોલશે.

Python માં દરેક કૉલ પૂરો થાય ત્યાં સુધી રાહ જુએ છે અને પરિણામ પાછું આપે છે. નામોમાં અંડરસ્કોર વપરાય છે, અને દરેક પેરામીટર (તમે કૉલને આપેલી કિંમત) નામ સાથે હોય છે: `title="..."`.

### Cove Python અને Linux Python

Cove માં બે Python એન્વાયર્નમેન્ટ સામેલ છે, અને `cove` મોડ્યુલ બંનેમાં કામ કરે છે:

- **Cove Python (`python3`, `pip`, ▶ Run બટન, નોટબુક્સ અને શૉર્ટકટ્સ)**: એપની અંદર નેટિવ રીતે ચાલતું Python 3.14. તે મિલિસેકન્ડમાં શરૂ થાય છે, પહેલેથી સામેલ NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` અને `apple_fm_sdk` સાથે ઑફલાઇન કામ કરે છે, અને તમને `pip install` વડે પ્યોર-Python પૅકેજ ઇન્સ્ટોલ કરવા દે છે.
- **Linux Python (`python3-linux`, `pip-linux`, અથવા `COVE_PYTHON_DISABLE=1`)**: Cove ના ટર્મિનલ એન્વાયર્નમેન્ટની અંદર સંપૂર્ણ Linux Python. જ્યારે કોઈ પૅકેજને નેટિવ C/Rust કમ્પાઇલેશન અથવા Linux સિસ્ટમ લાઇબ્રેરીઓની જરૂર હોય, અથવા Cove ના ફોલ્ડર્સની બહારની ફાઇલો સાથે કામ કરવું હોય ત્યારે તેનો ઉપયોગ કરો.

## JavaScript અને TypeScript

`hello.mjs` નામની ફાઇલ બનાવો:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (Run) દબાવો, અથવા ટર્મિનલમાં `node hello.mjs` ટાઇપ કરો. Node માં દરેક કૉલ Promise પાછો આપે છે: "જવાબ થોડી વાર પછી આવશે" એવું કહેવાની JavaScript ની રીત. તેની રાહ જોવા માટે કૉલની આગળ `await` લખો. પેરામીટર્સ એક ઑબ્જેક્ટ છે, `{ title: '...' }`. `.mjs` એન્ડિંગ તમને ફાઇલની ટોચ પર `await` વાપરવા દે છે. `.js` ફાઇલમાં, `async` ફંક્શનની અંદર `const { notify } = require('cove')` વાપરો. TypeScript પસંદ છે? ફાઇલને `hello.ts` નામ આપો: Cove તેને જેમ છે તેમ ચલાવે છે, અને એડિટર દરેક મેથડના ટાઇપ્સ જાણે છે.

## ટર્મિનલ

Cove ના ટર્મિનલમાં કોઈપણ પ્રોગ્રામ `cove call` વડે SDK નો ઉપયોગ કરી શકે છે, એટલે તે Bash, PHP, Ruby અને Linux પ્રોગ્રામ્સમાંથી પણ કામ કરે છે:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` મેથડનું પૂરું નામ અને તેના પેરામીટર્સ JSON (ટેક્સ્ટ તરીકે લખેલો ડેટા, જેમ કે `{"text":"Hi"}`) તરીકે લે છે, અને પરિણામ JSON તરીકે પ્રિન્ટ કરે છે. જ્યારે કોઈ પરિણામ ન હોય (`null`, ઉદાહરણ તરીકે રદ કર્યા પછી), ત્યારે તે કંઈ પ્રિન્ટ કરતું નથી. `cove methods` દરેક મેથડની યાદી આપે છે અને તે અત્યારે વાપરી શકાય તેમ છે કે નહીં તે જણાવે છે.

## પ્રશ્ન પૂછો

ડાયલૉગ્સ પણ એ જ રીતે કામ કરે છે. આ સ્ક્રિપ્ટ તમારું નામ પૂછે છે અને તમારું અભિવાદન કરે છે:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

જ્યારે તમે રદ કરો પર ટૅપ કરો છો, ત્યારે કૉલ Python માં `None` અને Node માં `null` પાછો આપે છે. તે કોઈ ભૂલ નથી.

## જ્યારે કંઈક ખોટું થાય

જે કૉલ કામ ન કરે તે એક એરર આપે છે જેમાં તેનું કારણ જણાવતો કોડ હોય છે:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

સૌથી સામાન્ય કોડ્સ: `permission-denied` (તમે પરવાનગી માટે ના પાડી; તેને સેટિંગ્સ › એપ્સ › Cove માં બદલો) અને `needs-foreground` (મેથડ સ્ક્રીન પર કંઈક બતાવે છે, એટલે Cove ખુલ્લી હોવી જરૂરી છે). દરેક કોડ, સરળ શબ્દોમાં અને શું કરવું તેની માહિતી સાથે: [જ્યારે કંઈક ખોટું થાય](troubleshooting.md).

## ચલાવવા માટે તૈયાર ઉદાહરણો

Cove માં SDK ના દરેક ભાગ માટે ટૂંકી ઉદાહરણ સ્ક્રિપ્ટ્સ આવે છે. Cove માં **File › Open Examples** પસંદ કરો (અથવા Cove ના આઇકનને ટચ કરીને પકડી રાખો અને **Examples & Courses** પસંદ કરો), `cove-sdk` ફોલ્ડર ખોલો, કોઈ ફાઇલ ખોલો અને ▶ દબાવો. [ઉદાહરણો](examples.md) તે બધાની યાદી આપે છે, જેમાં દરેક શું કરે છે અને તે કઈ પરવાનગી માંગી શકે છે તે પણ સામેલ છે.

- `hello_device.py`: ઉપરની સ્ક્રિપ્ટ્સ એક જ ફાઇલમાં: ડિવાઇસની માહિતી, તમે અનુભવી શકો તેવું ટૅપ, મોટેથી બોલાતું વાક્ય.
- `dialogs.py`: ટેક્સ્ટ ફીલ્ડ્સ, લિસ્ટ્સ, તારીખો, અલર્ટ્સ અને બૅનર્સ.
- `notifications.py`: બટનો સાથેનું નોટિફિકેશન જેના પર ટૅપ કરવાથી સ્ક્રિપ્ટ ફરીથી ચાલે છે.
- `device_status.sh`: `cove call` અને `jq` સાથે bash માંથી એ જ વસ્તુ.

દરેક ઉદાહરણ એવા ફીચરને ટૂંકા સંદેશ સાથે સંભાળે છે જે ડિવાઇસમાં ન હોય (સિમ્યુલેટરમાં કૅમેરા હોતો નથી), એટલે તમે તે બધા ચલાવી શકો છો.

## આગળનાં પગલાં

- હોમ સ્ક્રીન વિજેટ બનાવો: [વોટર વિજેટ](guides/water-widget.md).
- દરરોજ સવારે આજના ઇવેન્ટ્સ મેળવો: [સવારનો એજન્ડા](guides/morning-agenda.md).
- શૉર્ટકટ્સ અથવા Siri માંથી સ્ક્રિપ્ટ ચલાવો: [શૉર્ટકટ્સ](guides/shortcuts.md).
- Apple ના પોતાના Python પૅકેજ વડે Apple ના ઑન-ડિવાઇસ મોડેલ સાથે વાત કરો, Mac જેવો જ કોડ: [Apple નું Python પૅકેજ (apple_fm_sdk)](apple-foundation-models.md).
- AI સહાયકને તમારા માટે સ્ક્રિપ્ટ્સ લખવા દો: Command Palette માંથી **Cove SDK: Add Instructions for AI to This Project** ચલાવો, અથવા [AI સહાયકો સાથે ઉપયોગ કરો](ai-assistants.md) જુઓ.
- Cove માંથી આ ડૉક્સ ખોલો: Command Palette અથવા Help મેનુમાંથી **Cove SDK: Open Documentation** ચલાવો. તે તમારી ભાષામાં વેબસાઇટ પર ખોલે છે, અથવા જ્યારે તમે ઑફલાઇન હોવ ત્યારે Cove માં સામેલ અંગ્રેજી કૉપી ખોલે છે.
- દરેક મેથડ જુઓ: [રેફરન્સ](reference/index.md).
