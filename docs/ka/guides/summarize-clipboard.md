# კოპირებული ტექსტის შეჯამება მოწყობილობის მოდელით

`ai.local.generate` მოთხოვნას Apple-ის მოდელით პასუხობს პირდაპირ მოწყობილობაზე. სკრიპტს შეუძლია წაიკითხოს კოპირებული ტექსტი, შეაჯამოს და შეჯამება ისევ ბუფერში ჩაწეროს. ინტერნეტთან კავშირი არ სჭირდება.

## რას შექმნით

დააკოპირეთ სტატია ან გრძელი შეტყობინება და გაუშვით სკრიპტი. დიალოგში სამწინადადებიანი შეჯამება გამოჩნდება. შეეხეთ „კოპირებას“ და შეჯამება ბუფერში არსებულ ტექსტს ჩაანაცვლებს.

## რა დაგჭირდებათ

- iOS ან iPadOS 26 ან უფრო ახალი ვერსია და მოწყობილობა, რომელსაც Apple Intelligence-ის მხარდაჭერა აქვს. ჩართეთ Apple Intelligence პარამეტრებში.
- Cove ეკრანზე გახსნილი უნდა იყოს ბუფერის წასაკითხად და დიალოგის საჩვენებლად.
- ინტერნეტი და API გასაღები არ გჭირდებათ. მონაცემები მოწყობილობაზე რჩება.

მოდელი პატარაა. კარგად აჯამებს და გადაამუშავებს ტექსტს და იქიდან დეტალებს არჩევს. კითხვებზე საპასუხოდ, რომლებიც დამატებით ფაქტობრივ ცოდნას მოითხოვს, ნაკლებად გამოდგება.

## შეამოწმეთ, ხელმისაწვდომია თუ არა მოდელი

```python
import cove

print(cove.ai.local.get_status())
```

თუ მოდელის გამოყენება შესაძლებელია, `available` არის true. სხვა შემთხვევაში მიზეზს `reason` აჩვენებს — `os` (სისტემის ვერსია 26-ზე ძველია) ან `device`. `detail` დამატებით ინფორმაციას იძლევა, მაგალითად `appleIntelligenceNotEnabled` ან `modelNotReady` (ჩამოტვირთვა ჯერ მიმდინარეობს). `message` შეიცავს წინადადებას, რომელიც შეგიძლიათ მომხმარებელს აჩვენოთ.

<a id="in-python"></a>

## სკრიპტი Python-ში

შეინახეთ სახელით `Scripts/summarize.py`.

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

- `cove.paste()` და `cove.copy()` არის `cove.data.clipboard.read()`-ის და `cove.data.clipboard.write()`-ის მოკლე სახელები.
- `ui.alert` აბრუნებს ღილაკის ინდექსს. კოპირების ღილაკის ინდექსია 0. თუ დიალოგს ღილაკის არჩევის გარეშე დახურავთ, მეთოდი `None`-ს დააბრუნებს.
- ტექსტი 12 000 სიმბოლომდე იკვეცება. მოდელი ერთ ჯერზე შეზღუდული მოცულობის ტექსტს ამუშავებს. ძალიან გრძელი ტექსტი შეცდომას გამოიწვევს.

<a id="in-node"></a>

## სკრიპტი Node-ში

შეინახეთ სახელით `Scripts/summarize.mjs`.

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

## გაშვება

დააკოპირეთ ტექსტი, გადადით Cove-ში და შეეხეთ „გაშვებას“ ან ტერმინალში აკრიფეთ შემდეგი ბრძანება.

```sh
python3 Scripts/summarize.py
```

სისტემამ შეიძლება გკითხოთ, შეუძლია თუ არა Cove-ს სხვა აპიდან კოპირებული ტექსტის ჩასმა. შეეხეთ ჩასმის დაშვების ღილაკს.

## სტრუქტურირებული პასუხები

`ai.local.generate_object` (Node-ში `ai.local.generateObject`) პასუხს JSON Schema-ით განსაზღვრულ ფორმატში აბრუნებს. მაგალითად, შეტყობინებიდან შეგიძლიათ შესასრულებელი საქმეების ამოღება.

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

პასუხს ყოველთვის მითითებული სტრუქტურა აქვს. თითოეული ველის `description` მოდელს ეუბნება, რა უნდა ჩაწეროს.

## შესაძლო პრობლემები

- `capability-unavailable` — მოდელი აქ ხელმისაწვდომი არ არის. მიზეზს `ai.local.getStatus()` გაჩვენებთ.
- `needs-foreground` — ბუფერის წასაკითხად და დიალოგის გამოსაჩენად Cove ეკრანზე უნდა იყოს გახსნილი, ამიტომ სკრიპტი ვიჯეტის ღილაკიდან ან ფონური მალსახმობიდან ვერ გაეშვება. ტექსტი მალსახმობს შეყვანილ მონაცემად გადაეცით და შეჯამება შეტყობინებად გაგზავნეთ.
- `invalid-input` — მოთხოვნა და პასუხი მოდელისთვის ზედმეტად გრძელია ან ტექსტის ენა მხარდაჭერილი არ არის (`status["languages"]` მხარდაჭერილი ენების სიაა).

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## შემდეგი ნაბიჯები

- Cove-ის მაგალითების `cove-sdk` საქაღალდეშია მზა სკრიპტები `web_summary.mjs` (აჯამებს ვებგვერდს ან განმარტავს, რატომ არ არის მოდელი ხელმისაწვდომი) და `clipboard.mjs` (აწესრიგებს კოპირებულ ტექსტს).
- თარგმნეთ შეჯამება ინტერნეტის გარეშე მეთოდით [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- წააკითხეთ შეჯამება ხმამაღლა მეთოდით `cove.speak(text=summary)`.
- შეაჯამეთ ვებგვერდები. იხილეთ [ვებგვერდის შენახვა Markdown-ად](save-web-page.md).
