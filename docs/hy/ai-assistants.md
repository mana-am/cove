# Օգտագործում ԱԲ օգնականների հետ

ԱԲ օգնականները, ինչպիսիք են ChatGPT-ն, Claude-ը, Codex-ը, Cursor-ը և GitHub Copilot-ը, կարող են գրել Cove սկրիպտներ ձեզ համար, երբ ծանոթանան Cove SDK-ին։ Cove-ը հրապարակում է այն ամենը, ինչ նրանց անհրաժեշտ է՝ skill, կարճ նշում ձեր նախագծի համար և ամբողջ փաստաթղթավորումը մեկ ֆայլում։

## Ամենաարագ ճանապարհը՝ մեկ հղում

Չաթ-օգնականում սկսեք ձեր հարցումը ամբողջ փաստաթղթավորման հղումով․

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Եթե օգնականը չի կարողանում բացել հղումները, ներբեռնեք ֆայլը և կցեք այն չաթին։

## Cove-ում՝ մեկ հրաման

Բացեք ձեր նախագիծը Cove-ում և գործարկեք **Cove SDK: Add Instructions for AI to This Project** հրամանը Help մենյուից կամ Command Palette-ից (Cove-ի բոլոր հրամանների որոնելի ցանկը՝ ⇧⌘P ստեղնաշարի վրա)։ Այն ավելացնում է Cove SDK բաժին նախագծի `AGENTS.md` ֆայլում, իսկ `cove-sdk` skill-ը՝ `.agents/skills/` և `.claude/skills/` պանակներում (որպես պատճեններ, ոչ թե հղումներ)։

Ֆայլերը տեղափոխվում են նախագծի հետ iCloud Drive-ի կամ Git-ի միջոցով, այնպես որ ձեր համակարգչի ԱԲ գործիքը գտնում է դրանք, և նրա գրած սկրիպտները աշխատում են Cove-ում։

Cove AI-ը՝ Cove-ի սեփական չաթը ձեր API բանալիով, արդեն գիտի SDK-ն և կարող է ըստ պահանջի գտնել մեթոդների ճշգրիտ պարամետրերն ու օրինակները։ Կարգավորելու ոչինչ չկա։

Cove-ը կողային վահանակում ներառում է նաև բաց կոդով **Cline** գործակալի՝ ձեր սեփական բանալիով աշխատող տարբերակը։ Գործարկեք վերը նշված հրամանը ձեր նախագծում, որպեսզի Cline-ը նույնպես կարդա `AGENTS.md`-ն և `cove-sdk` skill-ը։

## Ձեռքով՝ skill-ը

Skill-ը հրահանգների պանակ է, որը ԱԲ գործիքը կարդում է, երբ առաջադրանքը պահանջում է դա։ Cove SDK skill-ը ներառում է կարճ ուղեցույց (`SKILL.md`), բոլոր մեթոդների ցանկը (`INDEX.md`) և ամբողջական տեղեկատուն (`references/`)։

1. Ներբեռնեք [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) ֆայլը և ապաարխիվացրեք այն։ Դուք կստանաք `cove-sdk` անունով պանակ։
2. Տեղադրեք այդ պանակը այնտեղ, որտեղ ձեր գործիքը փնտրում է skill-երը։ Claude Code՝ `.claude/skills/cove-sdk` ձեր նախագծում կամ `~/.claude/skills/cove-sdk`՝ բոլոր նախագծերի համար։ Codex՝ `.agents/skills/cove-sdk` ձեր նախագծում կամ `~/.agents/skills/cove-sdk`։
3. Հարցրեք այն, ինչ ցանկանում եք, օրինակ՝ «Cove սկրիպտ, որը կարդում է լուսանկարի տեքստը»։ Գործիքը ինքնուրույն կբացի skill-ը, երբ առաջադրանքը վերաբերի Cove-ին։

Cursor-ը, GitHub Copilot-ը և այլ գործիքներ, որոնք չեն կարդում skill-երը, օգտագործում են ստորև բերված նշումը։

## Ցանկացած գործիք՝ AGENTS.md նշումը

Շատ ԱԲ գործիքներ կարդում են `AGENTS.md` անունով ֆայլը ձեր նախագծի վերին մակարդակում։ Պատճենեք [Cove SDK նշումը](https://coveide.app/docs/skill/AGENTS.md) դրա մեջ։ Այն կարճ է՝ Python-ի, Node-ի և տերմինալի կանոնները, սխալները, թույլտվությունները, ֆայլերը և թե որտեղ գտնել յուրաքանչյուր մեթոդ։

Նույն տեքստը աշխատում է նաև `CLAUDE.md` (Claude Code) և `.github/copilot-instructions.md` (GitHub Copilot) ֆայլերում։

## Խորհուրդներ լավ արդյունքների համար

- Նշեք, թե որտեղ է աշխատում սկրիպտը՝ «սկրիպտ Cove-ի համար iPhone-ում», Python-ում, Node-ում կամ տերմինալում։
- Խնդրեք մշակել չեղարկումը (`None` Python-ում, `null` Node-ում) և այն սխալները, որոնք կարող եք ուղղել, օրինակ՝ `permission-denied`։
- Գործարկեք նոր սկրիպտը մեկ անգամ Cove-ում՝ բացված հավելվածով, որպեսզի iOS-ը կարողանա հարցնել թույլտվությունները։
- Եթե անունը գոյություն չունի, սկրիպտը կանգ է առնում սխալով։ Խնդրեք օգնականին ստուգել անունը `INDEX.md`-ում։

## Բոլոր ֆայլերը

| Ֆայլ | Ինչ է այն |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Cove-ի վեբ էջերի և փաստաթղթերի ցանկը՝ ԱԲ գործիքների համար։ |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Միայն փաստաթղթավորման էջերի ցանկը։ |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Ամբողջ փաստաթղթավորումը մեկ Markdown ֆայլում։ |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skill-ը՝ որպես ապաարխիվացման համար նախատեսված պանակ։ |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Skill-ի ուղեցույցը՝ [INDEX.md](https://coveide.app/docs/skill/INDEX.md)-ով և `references/<namespace>.md`-ով։ |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Նշումը նախագծի `AGENTS.md` ֆայլի համար։ |

Այս փաստաթղթերի յուրաքանչյուր էջ նաև հասանելի է որպես պարզ Markdown՝ իր հասցեով, որտեղ վերջին թեք գծի փոխարեն `.md` է, օրինակ՝ [docs/getting-started.md](https://coveide.app/docs/getting-started.md)։ Մեկնարկային էջն է [docs/index.md](https://coveide.app/docs/index.md)-ը։
