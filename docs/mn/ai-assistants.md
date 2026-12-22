# AI туслахтай ашиглах

ChatGPT, Claude, Codex, Cursor болон GitHub Copilot зэрэг AI туслахууд Cove SDK-г мэддэг болсны дараа танд зориулж Cove скрипт бичиж чадна. Cove тэдэнд хэрэгтэй зүйлсийг нийтэлдэг: skill, таны төсөлд зориулсан богино тэмдэглэл, мөн бүх баримт бичгийг нэг файлд багтаасан хувилбар.

## Хамгийн хурдан арга: нэг холбоос

Чат туслах дээр хүсэлтээ бүх баримт бичгийн холбоосоор эхлүүлээрэй:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Хэрэв туслах холбоос нээж чадахгүй бол файлыг татаж аваад чат руу хавсаргана уу.

## Cove дотор: нэг команд

Төслөө Cove дээр нээгээд Help цэс эсвэл Command Palette (Cove-ийн бүх командын хайлттай жагсаалт; гар дээр ⇧⌘P)-аас **Cove SDK: Add Instructions for AI to This Project** командыг ажиллуулна уу. Энэ нь төслийн `AGENTS.md` файлд Cove SDK хэсгийг нэмж, `.agents/skills/` болон `.claude/skills/` хавтсанд `cove-sdk` skill-ийг (холбоос биш, хуулбар хэлбэрээр) хуулна.

Файлууд iCloud Drive эсвэл Git-ээр дамжин төсөлтэй хамт явдаг тул таны компьютер дээрх AI хэрэгсэл тэдгээрийг олж, бичсэн скриптүүд нь Cove дээр ажиллана.

Таны API түлхүүртэй ажилладаг Cove-ийн өөрийн чат болох Cove AI нь SDK-г аль хэдийн мэддэг бөгөөд шаардлагатай үед яг тохирох функцийн параметр болон жишээг хайж чадна. Нэмэлт тохиргоо хийх шаардлагагүй.

Cove-ийн хажуугийн самбарт мөн өөрийн түлхүүрийг ашигладаг нээлттэй эхийн **Cline** агент багтсан. Cline ч бас `AGENTS.md` болон `cove-sdk` skill-ийг уншдаг болгохын тулд дээрх командыг төсөлдөө ажиллуулаарай.

## Гараар: skill

Skill гэдэг нь даалгаварт шаардлагатай үед AI хэрэгслийн уншдаг зааврын хавтас юм. Cove SDK skill нь богино гарын авлага (`SKILL.md`), бүх функцийн жагсаалт (`INDEX.md`) болон бүрэн лавлах (`references/`)-тай.

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip)-г татаж аваад задлана уу. Танд `cove-sdk` нэртэй хавтас үүснэ.
2. Тухайн хавтсыг таны хэрэгсэл skill хайдаг газарт байрлуулна уу. Claude Code: төсөл дотор `.claude/skills/cove-sdk`, эсвэл бүх төсөлд зориулж `~/.claude/skills/cove-sdk`. Codex: төсөл дотор `.agents/skills/cove-sdk`, эсвэл `~/.agents/skills/cove-sdk`.
3. Жишээ нь "зурган дээрх текстийг уншдаг Cove скрипт" гэх мэтээр хүссэн зүйлээ асуугаарай. Даалгавар Cove-той холбоотой үед хэрэгсэл skill-ийг өөрөө нээнэ.

Cursor, GitHub Copilot болон skill уншдаггүй бусад хэрэгслүүд доорх тэмдэглэлийг ашигладаг.

## Аль ч хэрэгсэлд: AGENTS.md тэмдэглэл

Олон AI хэрэгсэл таны төслийн үндсэн хавтсанд байх `AGENTS.md` файлыг уншдаг. [Cove SDK тэмдэглэл](https://coveide.app/docs/skill/AGENTS.md)-ийг түүн рүү хуулна уу. Энэ нь товч бөгөөд Python, Node болон терминалын дүрэм, алдаа, зөвшөөрөл, файл болон бүх функцийг хаанаас олохыг агуулдаг.

Үүнтэй ижил текст `CLAUDE.md` (Claude Code) болон `.github/copilot-instructions.md` (GitHub Copilot) дээр ч ажиллана.

## Сайн үр дүн авах зөвлөмж

- Скрипт хаана ажиллахыг хэлээрэй: Python, Node эсвэл терминал дээр "iPhone дээрх Cove-д зориулсан скрипт".
- Цуцлах үйлдэл (Python дээр `None`, Node дээр `null`) болон `permission-denied` зэрэг засаж болох алдаануудыг зохицуулахыг хүсээрэй.
- iOS зөвшөөрөл асуух боломжтой байхын тулд шинэ скриптийг Cove апп нээлттэй байхад нэг удаа ажиллуулаарай.
- Хэрэв нэр байхгүй бол скрипт алдаа зааж зогсоно. Туслахаас `INDEX.md` доторх нэрийг шалгахыг хүсээрэй.

## Бүх файл

| Файл | Тайлбар |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | AI хэрэгслүүдэд зориулсан Cove-ийн вэб хуудас болон баримт бичгийн жагсаалт. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Зөвхөн баримт бичгийн хуудсуудын жагсаалт. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Бүх баримт бичиг нэг Markdown файлд. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Задлах боломжтой хавтас хэлбэрийн skill. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Skill-ийн гарын авлага, [INDEX.md](https://coveide.app/docs/skill/INDEX.md) болон `references/<namespace>.md`-ийн хамт. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Төслийн `AGENTS.md` файлд зориулсан тэмдэглэл. |

Эдгээр баримт бичгийн хуудас бүр нь сүүлийн налуу зураасны оронд `.md` тавьсан хаягаараа энгийн Markdown хэлбэрээр мөн байдаг, жишээ нь [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Эхлэх хуудас нь [docs/index.md](https://coveide.app/docs/index.md).
