# დაწყება

თქვენი პირველი Cove SDK სკრიპტის შექმნას სულ რამდენიმე წუთი სჭირდება: ის აგზავნის შეტყობინებას და ხმამაღლა ამბობს „გამარჯობას“. გჭირდებათ მხოლოდ Cove და მეტი არაფერი: მოდული `cove` (Cove-ის ის ნაწილი, რომელსაც თქვენი სკრიპტები უკავშირდება) ჩაშენებულია, ასე რომ დასაყენებელი არაფერია.

## Python

შექმენით ფაილი სახელით `hello.py` ნებისმიერ საქაღალდეში, რომელიც Cove-ში გაქვთ გახსნილი:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

დააჭირეთ ▶ (Run) ღილაკს რედაქტორის ზედა მარჯვენა კუთხეში, ან აკრიფეთ `python3 hello.py` Cove-ის ტერმინალში. პირველ ჯერზე iOS გკითხავთ, შეუძლია თუ არა Cove-ს შეტყობინებების გაგზავნა: შეეხეთ Allow-ს. შემდეგ გამოჩნდება შეტყობინება და თქვენი მოწყობილობა წარმოთქვამს: „Hello from Cove“.

Python-ში ყოველი გამოძახება ელოდება დასრულებას და აბრუნებს შედეგს. სახელებში გამოიყენება ქვედა ტირეები, ხოლო ყოველი პარამეტრი (მნიშვნელობა, რომელსაც გამოძახებას გადასცემთ) სახელდებულია: `title="..."`.

### Cove Python და Linux Python

Cove მოიცავს Python-ის ორ გარემოს და მოდული `cove` ორივეში მუშაობს:

- **Cove Python (`python3`, `pip`, ▶ Run ღილაკი, ნოუთბუქები და Shortcuts)**: Python 3.14, რომელიც მუშაობს უშუალოდ აპის შიგნით. ის ირთვება მილიწამებში, მუშაობს ოფლაინ რეჟიმში ჩაშენებული NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` და `apple_fm_sdk` პაკეტებით და საშუალებას გაძლევთ დააყენოთ სუფთა Python პაკეტები `pip install`-ით.
- **Linux Python (`python3-linux`, `pip-linux` ან `COVE_PYTHON_DISABLE=1`)**: სრული Linux Python Cove-ის ტერმინალის გარემოში. გამოიყენეთ მაშინ, როცა პაკეტს სჭირდება C/Rust კომპილაცია ან Linux-ის სისტემური ბიბლიოთეკები, ან როცა მუშაობთ Cove-ის საქაღალდეების გარეთ მდებარე ფაილებთან.

## JavaScript და TypeScript

შექმენით ფაილი სახელით `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

დააჭირეთ ▶ (Run), ან აკრიფეთ `node hello.mjs` ტერმინალში. Node-ში ყოველი გამოძახება აბრუნებს Promise-ს: JavaScript-ში ეს ნიშნავს, რომ „პასუხი ცოტა მოგვიანებით მოვა“. დაწერეთ `await` გამოძახების წინ, რათა დაელოდოთ მას. პარამეტრები წარმოადგენს ერთ ობიექტს: `{ title: '...' }`. გაფართოება `.mjs` საშუალებას გაძლევთ გამოიყენოთ `await` ფაილის ზედა დონეზე. `.js` ფაილში გამოიყენეთ `const { notify } = require('cove')` `async` ფუნქციის შიგნით. გირჩევნიათ TypeScript? დაარქვით ფაილს `hello.ts`: Cove მას პირდაპირ გაუშვებს, რედაქტორმა კი ყველა მეთოდის ტიპი იცის.

## ტერმინალი

Cove-ის ტერმინალში არსებულ ნებისმიერ პროგრამას შეუძლია გამოიყენოს SDK `cove call`-ის საშუალებით, ასე რომ ის მუშაობს Bash, PHP, Ruby და Linux პროგრამებიდანაც:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` იღებს მეთოდის სრულ სახელსა და მის პარამეტრებს JSON სახით (ტექსტად ჩაწერილი მონაცემები, მაგალითად `{"text":"Hi"}`) და ბეჭდავს შედეგს JSON-ად. როდესაც შედეგი არ არის (`null`, მაგალითად Cancel-ის შემდეგ), ის არაფერს ბეჭდავს. `cove methods` ჩამოთვლის ყველა მეთოდს და გიჩვენებთ, შეიძლება თუ არა მათი გამოყენება ამ მომენტში.

## კითხვის დასმა

დიალოგური ფანჯრებიც იმავე პრინციპით მუშაობს. ეს სკრიპტი გეკითხებათ სახელს და გესალმებათ:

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

როდესაც შეეხებით Cancel-ს, გამოძახება აბრუნებს `None`-ს Python-ში და `null`-ს Node-ში. ეს შეცდომა არ არის.

## როცა რაღაც არასწორად მიდის

გამოძახება, რომელიც ვერ სრულდება, იწვევს შეცდომას კოდით, რომელიც მიზეზს განმარტავს:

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

ყველაზე გავრცელებული კოდებია: `permission-denied` (უარი თქვით ნებართვაზე; შეგიძლიათ შეცვალოთ Settings › Apps › Cove-ში) და `needs-foreground` (მეთოდი ეკრანზე რაღაცას აჩვენებს, ამიტომ Cove გახსნილი უნდა იყოს). ყველა კოდი, მარტივი სიტყვებით და მოქმედების ინსტრუქციით: [როცა რაღაც არასწორად მიდის](troubleshooting.md).

## გასაშვებად მზა მაგალითები

Cove-ს მოჰყვება მოკლე სანიმუშო სკრიპტები SDK-ის ყველა ნაწილისთვის. აირჩიეთ **File › Open Examples** Cove-ში (ან შეეხეთ და გეჭიროთ Cove-ის ხატულა და აირჩიეთ **Examples & Courses**), გახსენით საქაღალდე `cove-sdk`, გახსენით ფაილი და დააჭირეთ ▶. [მაგალითები](examples.md) ჩამოთვლის ყველა მათგანს, იმის მითითებით, თუ რას აკეთებს თითოეული და რა ნებართვა შეიძლება მოითხოვოს.

- `hello_device.py`: ზემოთ მოცემული სკრიპტები ერთ ფაილში: ინფორმაცია მოწყობილობაზე, შეხება, რომელსაც იგრძნობთ და ხმამაღლა წარმოთქმული წინადადება.
- `dialogs.py`: ტექსტური ველები, სიები, თარიღები, გაფრთხილებები და ბანერები.
- `notifications.py`: შეტყობინება ღილაკებით, რომელიც შეხებისას სკრიპტს ხელახლა უშვებს.
- `device_status.sh`: იგივე bash-იდან, `cove call`-ისა და `jq`-ის გამოყენებით.

თითოეული მაგალითი მოკლე შეტყობინებით ამუშავებს ისეთ ფუნქციას, რომელიც მოწყობილობას არ აქვს (მაგალითად, სიმულატორს არ აქვს კამერა), ასე რომ შეგიძლიათ გაუშვათ ყველა მათგანი.

## შემდეგი ნაბიჯები

- შექმენით მთავარი ეკრანის ვიჯეტი: [წყლის ვიჯეტი](guides/water-widget.md).
- მიიღეთ დღევანდელი მოვლენები ყოველ დილით: [დილის განრიგი](guides/morning-agenda.md).
- გაუშვით სკრიპტი Shortcuts-იდან ან Siri-დან: [Shortcuts](guides/shortcuts.md).
- ესაუბრეთ Apple-ის მოწყობილობაზე არსებულ მოდელს Apple-ის საკუთარი Python პაკეტით, ზუსტად იმავე კოდით, როგორც Mac-ზე: [Apple-ის Python პაკეტი (apple_fm_sdk)](apple-foundation-models.md).
- მიეცით AI ასისტენტს საშუალება დაგიწეროთ სკრიპტები: გაუშვით **Cove SDK: Add Instructions for AI to This Project** ბრძანებების პალიტრიდან, ან იხილეთ [გამოყენება AI ასისტენტებთან](ai-assistants.md).
- გახსენით ეს დოკუმენტაცია Cove-იდან: გაუშვით **Cove SDK: Open Documentation** ბრძანებების პალიტრიდან ან Help მენიუდან. ის გაიხსნება ვებსაიტზე თქვენს ენაზე, ან Cove-ში ჩაშენებულ ინგლისურ ასლზე, როცა ოფლაინ ხართ.
- იხილეთ ყველა მეთოდი: [ცნობარი](reference/index.md).
