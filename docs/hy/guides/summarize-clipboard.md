# Ամփոփեք պատճենված տեքստը սարքի մոդելով

`ai.local.generate`-ը հարցմանը պատասխանում է Apple-ի՝ հենց սարքում աշխատող մոդելով։ Սկրիպտը կարող է կարդալ պատճենված տեքստը, ամփոփել այն և ամփոփումը նորից դնել փոխանակման բուֆերում։ Ամբողջ աշխատանքը կատարվում է սարքում՝ առանց ինտերնետի։

## Ինչ եք ստեղծելու

Պատճենեք հոդված կամ երկար հաղորդագրություն և գործարկեք սկրիպտը։ Բացված պատուհանում կտեսնեք երեք նախադասությամբ ամփոփում։ Հպեք «Պատճենել», և ամփոփումը կփոխարինի բուֆերի պարունակությանը։

## Ինչ է անհրաժեշտ

- iOS կամ iPadOS 26 կամ ավելի նոր տարբերակ, Apple Intelligence աջակցող սարք և կարգավորումներում միացված Apple Intelligence։
- Cove-ը պետք է բաց լինի էկրանին՝ փոխանակման բուֆերը կարդալու և պատուհանը ցուցադրելու համար։
- Ո՛չ ինտերնետ է պետք, ո՛չ էլ API բանալի։ Տվյալները մնում են սարքում։

Մոդելը փոքր է։ Այն լավ է ամփոփում, վերաշարադրում և առանձնացնում մանրամասները։ Այն հարմար չէ այն հարցերի համար, որոնք տեքստից դուրս փաստերի իմացություն են պահանջում։

## Ստուգեք մոդելի հասանելիությունը

```python
import cove

print(cove.ai.local.get_status())
```

Եթե մոդելը հասանելի է, `available`-ի արժեքը true է։ Հակառակ դեպքում `reason`-ը նշում է պատճառը՝ `os` (համակարգի տարբերակը 26-ից հին է) կամ `device`։ `detail`-ը տալիս է մանրամասներ, օրինակ՝ `appleIntelligenceNotEnabled` կամ `modelNotReady` (մոդելը դեռ ներբեռնվում է)։ `message`-ը նախադասություն է, որը կարող եք ցուցադրել։

<a id="in-python"></a>

## Սկրիպտը Python-ով

Պահեք որպես `Scripts/summarize.py`։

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

- `cove.paste()`-ը և `cove.copy()`-ն `cove.data.clipboard.read()`-ի և `cove.data.clipboard.write()`-ի կարճ անուններն են։
- `ui.alert`-ը վերադարձնում է սեղմված կոճակի ինդեքսը։ 0-ը համապատասխանում է «Պատճենել» կոճակին։ Եթե պատուհանը փակեք առանց ընտրելու, այն կվերադարձնի `None`։
- Սկրիպտը վերցնում է առաջին 12 000 նիշը։ Մոդելը մեկ անգամում կարող է մշակել սահմանափակ ծավալ, և շատ երկար տեքստերը սխալ են առաջացնում։

<a id="in-node"></a>

## Սկրիպտը Node-ով

Պահեք որպես `Scripts/summarize.mjs`։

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

## Գործարկում

Պատճենեք տեքստը, անցեք Cove և հպեք «Գործարկել» կոճակին կամ տերմինալում մուտքագրեք՝

```sh
python3 Scripts/summarize.py
```

Համակարգը կարող է հարցնել՝ կարո՞ղ է Cove-ը տեղադրել այլ հավելվածից պատճենված տեքստը։ Հպեք «Թույլատրել տեղադրումը»։

## Կառուցվածքային պատասխաններ

`ai.local.generate_object`-ը (Node-ում՝ `ai.local.generateObject`) վերադարձնում է JSON Schema-ին համապատասխան տվյալներ։ Այդպես, օրինակ, կարող եք հաղորդագրությունից առանձնացնել անելիքները։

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

Պատասխանը միշտ ունի նշված կառուցվածքը։ Յուրաքանչյուր դաշտի `description`-ը հուշում է մոդելին, թե ինչ արժեք տալ։

## Հնարավոր խնդիրներ

- `capability-unavailable` — մոդելն այստեղ հասանելի չէ։ `ai.local.getStatus()`-ը ցույց է տալիս պատճառը։
- `needs-foreground` — բուֆերը կարդալու և պատուհան ցուցադրելու համար Cove-ը պետք է բաց լինի, ուստի այս սկրիպտը չի աշխատի վիջեթի կոճակից կամ ֆոնային արագ հրամանից։ Տեքստը փոխանցեք որպես արագ հրամանի մուտք և ամփոփումն ուղարկեք ծանուցմամբ։
- `invalid-input` — հարցումն ու պատասխանը միասին չափազանց երկար են մոդելի համար, կամ մոդելը չի աջակցում տեքստի լեզուն։ Աջակցվող լեզուները թվարկված են `status["languages"]`-ում։

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Հաջորդ քայլերը

- Պատրաստի օրինակներ Cove-ի օրինակների `cove-sdk` պանակում՝ `web_summary.mjs` (ամփոփում է վեբ էջը կամ հայտնում մոդելի անհասանելիության պատճառը) և `clipboard.mjs` (մաքրում է պատճենված տեքստը)։
- Թարգմանեք ամփոփումն առանց ինտերնետի՝ [ai.translate.translate](../reference/ai.md#ai.translate.translate) մեթոդով։
- Բարձրաձայն կարդացեք ամփոփումը՝ `cove.speak(text=summary)`։
- Ամփոփեք վեբ էջեր։ Տե՛ս [Պահեք վեբ էջը Markdown ձևաչափով](save-web-page.md)։
