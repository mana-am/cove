# AI ასისტენტებთან გამოყენება

AI ასისტენტებს, როგორებიცაა ChatGPT, Claude, Codex, Cursor და GitHub Copilot, შეუძლიათ დაგიწერონ Cove-ის სკრიპტები, როგორც კი გაეცნობიან Cove SDK-ს. Cove აქვეყნებს ყველაფერს, რაც მათ სჭირდებათ: skill-ს, მოკლე შენიშვნას თქვენი პროექტისთვის და სრულ დოკუმენტაციას ერთ ფაილში.

## უსწრაფესი გზა: ერთი ბმული

ჩატის ასისტენტში დაიწყეთ თქვენი მოთხოვნა სრული დოკუმენტაციის ბმულით:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

თუ ასისტენტს არ შეუძლია ბმულების გახსნა, ჩამოტვირთეთ ფაილი და მიამაგრეთ ჩატს.

## Cove-ში: ერთი ბრძანება

გახსენით თქვენი პროექტი Cove-ში და გაუშვით **Cove SDK: Add Instructions for AI to This Project** Help მენიუდან ან Command Palette-დან (Cove-ის ყველა ბრძანების საძიებო სია; კლავიატურაზე ⇧⌘P). ის დაამატებს Cove SDK-ის სექციას პროექტის `AGENTS.md` ფაილში, ხოლო `cove-sdk` skill-ს `.agents/skills/` და `.claude/skills/` საქაღალდეებში (ასლების სახით და არა ბმულებად).

ფაილები პროექტთან ერთად გადადის iCloud Drive-ის ან Git-ის საშუალებით, ასე რომ თქვენს კომპიუტერზე არსებული AI ხელსაწყო პოულობს მათ, ხოლო მის მიერ დაწერილი სკრიპტები Cove-ში ეშვება.

Cove AI, Cove-ის საკუთარი ჩატი თქვენი API გასაღებით, უკვე იცნობს SDK-ს და საჭიროებისამებრ შეუძლია მოძებნოს მეთოდების ზუსტი პარამეტრები და მაგალითები. დამატებითი კონფიგურაცია საჭირო არ არის.

Cove ასევე მოიცავს ღია კოდის **Cline** აგენტის ვერსიას გვერდით პანელში, სადაც შეგიძლიათ გამოიყენოთ საკუთარი API გასაღები. გაუშვით ზემოთ მოცემული ბრძანება თქვენს პროექტში, რათა Cline-მაც წაიკითხოს `AGENTS.md` და `cove-sdk` skill.

## ხელით: skill

Skill არის ინსტრუქციების საქაღალდე, რომელსაც AI ხელსაწყო კითხულობს, როდესაც დავალება ამას მოითხოვს. Cove SDK skill შეიცავს მოკლე გზამკვლევს (`SKILL.md`), ყველა მეთოდის სიას (`INDEX.md`) და სრულ ცნობარს (`references/`).

1. ჩამოტვირთეთ [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) და ამოაარქივეთ. მიიღებთ საქაღალდეს სახელწოდებით `cove-sdk`.
2. ჩადეთ ეს საქაღალდე იქ, სადაც თქვენი ხელსაწყო ეძებს skill-ებს. Claude Code: `.claude/skills/cove-sdk` თქვენს პროექტში, ან `~/.claude/skills/cove-sdk` ყველა პროექტისთვის. Codex: `.agents/skills/cove-sdk` თქვენს პროექტში, ან `~/.agents/skills/cove-sdk`.
3. სთხოვეთ რაც გჭირდებათ, მაგალითად „Cove სკრიპტი, რომელიც კითხულობს ტექსტს ფოტოდან“. ხელსაწყო თავად გახსნის skill-ს, როდესაც დავალება Cove-ს ეხება.

Cursor, GitHub Copilot და სხვა ხელსაწყოები, რომლებიც არ კითხულობენ skill-ებს, იყენებენ ქვემოთ მოცემულ შენიშვნას.

## ნებისმიერი ხელსაწყოსთვის: AGENTS.md შენიშვნა

ბევრი AI ხელსაწყო კითხულობს ფაილს სახელწოდებით `AGENTS.md` თქვენი პროექტის მთავარ საქაღალდეში. დააკოპირეთ მასში [Cove SDK შენიშვნა](https://coveide.app/docs/skill/AGENTS.md). ის მოკლეა: წესები Python-ისთვის, Node-ისთვის და ტერმინალისთვის, შეცდომები, ნებართვები, ფაილები და ინფორმაცია იმის შესახებ, თუ სად იპოვოთ თითოეული მეთოდი.

იგივე ტექსტი მუშაობს `CLAUDE.md`-ში (Claude Code) და `.github/copilot-instructions.md`-ში (GitHub Copilot).

## რჩევები კარგი შედეგისთვის

- მიუთითეთ, სად გაეშვება სკრიპტი: „სკრიპტი Cove-სთვის iPhone-ზე“, Python-ში, Node-ში ან ტერმინალში.
- სთხოვეთ გაითვალისწინოს გაუქმება (`None` Python-ში, `null` Node-ში) და ისეთი შეცდომები, რომელთა გამოსწორებაც შეგიძლიათ, მაგალითად `permission-denied`.
- გაუშვით ახალი სკრიპტი ერთხელ Cove-ში, როცა აპი ღიაა, რათა iOS-მა შეძლოს ნებართვების მოთხოვნა.
- თუ სახელი არ არსებობს, სკრიპტი შეცდომით შეჩერდება. სთხოვეთ ასისტენტს შეამოწმოს სახელი `INDEX.md`-ში.

## ყველა ფაილი

| ფაილი | რა არის |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Cove-ის ვებგვერდებისა და დოკუმენტაციის სია AI ხელსაწყოებისთვის. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | მხოლოდ დოკუმენტაციის გვერდების სია. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | მთელი დოკუმენტაცია ერთ Markdown ფაილში. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skill ამოსაარქივებელი საქაღალდის სახით. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Skill-ის გზამკვლევი, [INDEX.md](https://coveide.app/docs/skill/INDEX.md)-თან და `references/<namespace>.md`-თან ერთად. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | შენიშვნა პროექტის `AGENTS.md` ფაილისთვის. |

ამ დოკუმენტაციის თითოეული გვერდი ასევე ხელმისაწვდომია სუფთა Markdown-ის სახით, მის მისამართზე ბოლო დახრილი ხაზის ნაცვლად `.md`-ის დამატებით, მაგალითად [docs/getting-started.md](https://coveide.app/docs/getting-started.md). საწყისი გვერდია [docs/index.md](https://coveide.app/docs/index.md).
