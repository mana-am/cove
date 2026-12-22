# AI yordamchilari bilan foydalanish

ChatGPT, Claude, Codex, Cursor va GitHub Copilot kabi AI yordamchilari Cove SDK bilan tanishgandan so‘ng siz uchun Cove skriptlarini yoza oladi. Cove ularga kerakli narsalarni e’lon qiladi: skill, loyihangiz uchun qisqa eslatma va barcha hujjatlar bitta faylda.

## Eng tezkor usul: bitta havola

Chat yordamchisida so‘rovingizni barcha hujjatlarga olib boradigan havoladan boshlang:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Agar yordamchi havolalarni ocha olmasa, faylni yuklab oling va uning o‘rniga chatga biriktiring.

## Cove ichida: bitta buyruq

Loyihangizni Cove da oching va Help menyusidan yoki Command Palette dan (Cove ning barcha buyruqlarining qidiriladigan ro‘yxati; klaviaturada ⇧⌘P) **Cove SDK: Add Instructions for AI to This Project** buyrug‘ini ishga tushiring. Bu loyihaning `AGENTS.md` fayliga Cove SDK bo‘limini, `.agents/skills/` va `.claude/skills/` jildlariga esa `cove-sdk` skill ni (havola emas, nusxa sifatida) qo‘shadi.

Fayllar iCloud Drive yoki Git orqali loyiha bilan birga ko‘chib yuradi, shuning uchun kompyuteringizdagi AI vositasi ularni topadi va u yozgan skriptlar Cove da ishlaydi.

Cove ning o‘z API kalitingiz bilan ishlaydigan chati — Cove AI SDK ni allaqachon biladi va so‘rov bo‘yicha aniq metod parametrlari hamda misollarni topa oladi. Hech narsa sozlash shart emas.

Cove shuningdek yon panelda ochiq manbali **Cline** agentining o‘z kalitingiz bilan ishlaydigan versiyasini ham o‘z ichiga oladi. Cline ham `AGENTS.md` va `cove-sdk` skill ni o‘qishi uchun yuqoridagi buyruqni loyihangizda ishga tushiring.

## Qo‘lda: skill

Skill — bu AI vositasi vazifa talab qilganda o‘qiydigan ko‘rsatmalar jildi. Cove SDK skill da qisqa qo‘llanma (`SKILL.md`), har bir metod ro‘yxati (`INDEX.md`) va to‘liq ma’lumotnoma (`references/`) mavjud.

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) ni yuklab oling va arxivdan chiqaring. Siz `cove-sdk` nomli jildga ega bo‘lasiz.
2. Ushbu jildni vositangiz skill larni qidiradigan joyga qo‘ying. Claude Code: loyihangizda `.claude/skills/cove-sdk` yoki har bir loyiha uchun `~/.claude/skills/cove-sdk`. Codex: loyihangizda `.agents/skills/cove-sdk` yoki `~/.agents/skills/cove-sdk`.
3. Xohlagan narsangizni so‘rang, masalan "rasmdagi matnni o‘qiydigan Cove skripti". Vazifa Cove ga tegishli bo‘lganda vosita skill ni o‘zi ochadi.

Cursor, GitHub Copilot va skill larni o‘qimaydigan boshqa vositalar quyidagi eslatmadan foydalanadi.

## Har qanday vosita: AGENTS.md eslatmasi

Ko‘pgina AI vositalari loyihangizning yuqori qismidagi `AGENTS.md` faylini o‘qiydi. Unga [Cove SDK eslatmasini](https://coveide.app/docs/skill/AGENTS.md) nusxalang. U qisqa: Python, Node va terminal qoidalari, xatolar, ruxsatlar, fayllar va har bir metodni qayerdan topish haqida.

Xuddi shu matn `CLAUDE.md` (Claude Code) va `.github/copilot-instructions.md` (GitHub Copilot) fayllarida ham ishlaydi.

## Yaxshi natijalar uchun maslahatlar

- Skript qayerda ishlashini ayting: "iPhone dagi Cove uchun skript", Python, Node yoki terminalda.
- Undan Bekor qilishni (Python da `None`, Node da `null`) va siz tuzata oladigan xatolarni, masalan `permission-denied` ni qayta ishlashni so‘rang.
- iOS ruxsat so‘rashi uchun yangi skriptni ilova ochiq paytda Cove da bir marta ishga tushiring.
- Agar nom mavjud bo‘lmasa, skript xato bilan to‘xtaydi. Yordamchidan nomni `INDEX.md` da tekshirishni so‘rang.

## Har bir fayl

| Fayl | Bu nima |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | AI vositalari uchun Cove veb-sahifalari va hujjatlari ro‘yxati. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Faqat hujjat sahifalari ro‘yxati. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Barcha hujjatlar bitta Markdown faylda. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Arxivdan chiqariladigan jild ko‘rinishidagi skill. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | [INDEX.md](https://coveide.app/docs/skill/INDEX.md) va `references/<namespace>.md` bilan skill qo‘llanmasi. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Loyihaning `AGENTS.md` fayli uchun eslatma. |

Ushbu hujjatlarning har bir sahifasi oxirgi qiyshiq chiziq o‘rniga `.md` qo‘yilgan manzilda oddiy Markdown ko‘rinishida ham mavjud, masalan [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Boshlang‘ich sahifa — [docs/index.md](https://coveide.app/docs/index.md).
