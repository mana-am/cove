# Սկսել

Ձեր առաջին Cove SDK սկրիպտը տևում է ընդամենը մի քանի րոպե․ այն ուղարկում է ծանուցում և բարձրաձայն ողջունում է։ Ձեզ պետք է միայն Cove-ը և ուրիշ ոչինչ․ `cove` մոդուլը (Cove-ի այն հատվածը, որի հետ շփվում են ձեր սկրիպտները) ներկառուցված է, ուստի ոչինչ տեղադրել պետք չէ։

## Python

Ստեղծեք `hello.py` անունով ֆայլ Cove-ում բացված ցանկացած թղթապանակում․

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Սեղմեք ▶ (Run) խմբագրիչի վերևի աջ անկյունում կամ մուտքագրեք `python3 hello.py` Cove-ի տերմինալում։ Առաջին անգամ iOS-ը կհարցնի՝ արդյոք Cove-ը կարող է ուղարկել ծանուցումներ․ սեղմեք Allow։ Այնուհետև կհայտնվի ծանուցումը, և ձեր սարքը կարտասանի «Hello from Cove»։

Python-ում յուրաքանչյուր կանչ սպասում է մինչև ավարտվի և վերադարձնում է արդյունքը։ Անուններում օգտագործվում են ընդգծումներ, իսկ յուրաքանչյուր պարամետր (արժեք, որը տալիս եք կանչին) անվանված է․ `title="..."`։

### Cove Python և Linux Python

Cove-ը ներառում է Python-ի երկու միջավայր, և `cove` մոդուլը աշխատում է երկուսում էլ․

- **Cove Python (`python3`, `pip`, ▶ Run կոճակը, նոթբուքները և Shortcuts-ը)**․ Python 3.14, որն աշխատում է անմիջապես հավելվածի ներսում։ Այն գործարկվում է միլիվայրկյանների ընթացքում, աշխատում է օֆլայն՝ արդեն ներկառուցված NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` և `apple_fm_sdk` գրադարաններով, և թույլ է տալիս տեղադրել մաքուր Python փաթեթներ `pip install`-ի միջոցով։
- **Linux Python (`python3-linux`, `pip-linux` կամ `COVE_PYTHON_DISABLE=1`)**․ լիարժեք Linux Python Cove-ի տերմինալային միջավայրում։ Օգտագործեք այն, երբ փաթեթին անհրաժեշտ է C/Rust կոմպիլյացիա կամ Linux-ի համակարգային գրադարաններ, կամ երբ աշխատում եք Cove-ի թղթապանակներից դուրս գտնվող ֆայլերի հետ։

## JavaScript և TypeScript

Ստեղծեք `hello.mjs` անունով ֆայլ․

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Սեղմեք ▶ (Run) կամ տերմինալում մուտքագրեք `node hello.mjs`։ Node-ում յուրաքանչյուր կանչ վերադարձնում է Promise․ սա JavaScript-ի եղանակն է ասելու, որ «պատասխանը կգա մի փոքր ուշ»։ Գրեք `await` կանչից առաջ՝ դրան սպասելու համար։ Պարամետրերը մեկ օբյեկտ են՝ `{ title: '...' }`։ `.mjs` վերջավորությունը թույլ է տալիս օգտագործել `await` ֆայլի վերին մակարդակում։ `.js` ֆայլում օգտագործեք `const { notify } = require('cove')` `async` ֆունկցիայի ներսում։ Նախընտրո՞ւմ եք TypeScript։ Անվանեք ֆայլը `hello.ts`․ Cove-ը գործարկում է այն ինչպես կա, իսկ խմբագրիչը գիտի յուրաքանչյուր մեթոդի տիպերը։

## Տերմինալ

Cove-ի տերմինալի ցանկացած ծրագիր կարող է օգտագործել SDK-ն `cove call`-ի միջոցով, ուստի այն աշխատում է նաև Bash, PHP, Ruby և Linux ծրագրերից․

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call`-ը ստանում է մեթոդի լրիվ անունը և նրա պարամետրերը JSON ձևաչափով (տեքստի տեսքով գրված տվյալներ, օրինակ՝ `{"text":"Hi"}`) և տպում է արդյունքը JSON-ով։ Երբ արդյունք չկա (`null`, օրինակ՝ Cancel սեղմելուց հետո), այն ոչինչ չի տպում։ `cove methods`-ը ցուցադրում է բոլոր մեթոդները և արդյոք դրանք կարող են օգտագործվել հենց հիմա։

## Հարց տալ

Երկխոսության պատուհանները նույն կերպ են աշխատում։ Այս սկրիպտը հարցնում է ձեր անունը և ողջունում ձեզ․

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

Երբ սեղմում եք Cancel, կանչը վերադարձնում է `None` Python-ում և `null` Node-ում։ Դա սխալ չէ։

## Երբ ինչ-որ բան այնպես չի գնում

Չաշխատող կանչը առաջացնում է սխալ՝ պատճառը նշող կոդով․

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

Ամենատարածված կոդերն են՝ `permission-denied` (դուք մերժել եք թույլտվությունը․ փոխեք այն Settings › Apps › Cove բաժնում) և `needs-foreground` (մեթոդը էկրանին ինչ-որ բան է ցույց տալիս, ուստի Cove-ը պետք է բաց լինի)։ Բոլոր կոդերը՝ պարզ բառերով և գործողությունների նկարագրությամբ․ [Երբ ինչ-որ բան այնպես չի գնում](troubleshooting.md)։

## Գործարկման պատրաստ օրինակներ

Cove-ը տրամադրում է կարճ օրինակ սկրիպտներ SDK-ի յուրաքանչյուր բաժնի համար։ Cove-ում ընտրեք **File › Open Examples** (կամ սեղմած պահեք Cove-ի պատկերակը և ընտրեք **Examples & Courses**), բացեք `cove-sdk` թղթապանակը, բացեք ֆայլը և սեղմեք ▶։ [Օրինակներ](examples.md) էջում թվարկված են դրանք բոլորը՝ նշելով, թե յուրաքանչյուրն ինչ է անում և ինչ թույլտվություն կարող է խնդրել։

- `hello_device.py`․ վերը նշված սկրիպտները մեկ ֆայլում․ սարքի տեղեկություններ, զգացվող հպում, բարձրաձայն արտասանվող նախադասություն։
- `dialogs.py`․ տեքստային դաշտեր, ցուցակներ, ամսաթվեր, ազդանշաններ և բաններներ։
- `notifications.py`․ կոճակներով ծանուցում, որը սեղմելիս կրկին գործարկում է սկրիպտը։
- `device_status.sh`․ նույնը bash-ից՝ `cove call`-ի և `jq`-ի միջոցով։

Յուրաքանչյուր օրինակ կարճ հաղորդագրությամբ մշակում է այնպիսի հնարավորություն, որը սարքը չունի (սիմուլյատորը տեսախցիկ չունի), ուստի կարող եք գործարկել դրանք բոլորը։

## Հաջորդ քայլերը

- Ստեղծեք գլխավոր էկրանի վիջեթ․ [Ջրի վիջեթ](guides/water-widget.md)։
- Ստացեք այսօրվա իրադարձությունները ամեն առավոտ․ [Առավոտյան օրակարգ](guides/morning-agenda.md)։
- Գործարկեք սկրիպտ Shortcuts-ից կամ Siri-ից․ [Shortcuts](guides/shortcuts.md)։
- Շփվեք Apple-ի սարքի ներսում աշխատող մոդելի հետ Apple-ի սեփական Python փաթեթով՝ նույն կոդով, ինչ Mac-ում․ [Apple-ի Python փաթեթ (apple_fm_sdk)](apple-foundation-models.md)։
- Թող AI օգնականը գրի սկրիպտներ ձեր փոխարեն․ Command Palette-ից գործարկեք **Cove SDK: Add Instructions for AI to This Project**, կամ տեսեք [Օգտագործում AI օգնականների հետ](ai-assistants.md)։
- Բացեք այս փաստաթղթերը Cove-ից․ Command Palette-ից կամ Help մենյուից գործարկեք **Cove SDK: Open Documentation**։ Այն կբացի դրանք կայքում ձեր լեզվով, կամ Cove-ում ներկառուցված անգլերեն տարբերակը, երբ օֆլայն եք։
- Տեսեք բոլոր մեթոդները․ [Տեղեկատու](reference/index.md)։
