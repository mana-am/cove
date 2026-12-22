# استفاده با دستیارهای هوش مصنوعی

دستیارهای هوش مصنوعی مانند ChatGPT، Claude، Codex، Cursor و GitHub Copilot پس از آشنایی با Cove SDK می‌توانند برای شما اسکریپت‌های Cove بنویسند. Cove هر آنچه نیاز دارند منتشر می‌کند: یک مهارت (skill)، یک یادداشت کوتاه برای پروژه شما، و کل مستندات در یک فایل.

## سریع‌ترین روش: یک لینک

در یک دستیار گفتگو، درخواست خود را با لینک کل مستندات شروع کنید:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

اگر دستیار نمی‌تواند لینک‌ها را باز کند، فایل را دانلود کرده و به جای آن در گفتگو پیوست کنید.

## در Cove: یک دستور

پروژه خود را در Cove باز کنید و دستور **Cove SDK: Add Instructions for AI to This Project** را از منوی Help یا Command Palette (فهرست قابل جستجوی همه دستورات Cove؛ کلیدهای ⇧⌘P روی صفحه‌کلید) اجرا کنید. این کار یک بخش Cove SDK به فایل `AGENTS.md` پروژه و مهارت `cove-sdk` را به `.agents/skills/` و `.claude/skills/` (به صورت کپی، نه لینک) اضافه می‌کند.

این فایل‌ها از طریق iCloud Drive یا Git همراه پروژه جابه‌جا می‌شوند، بنابراین ابزار هوش مصنوعی روی کامپیوتر شما آن‌ها را پیدا می‌کند و اسکریپت‌هایی که می‌نویسد در Cove اجرا می‌شوند.

Cove AI، گفتگوی اختصاصی Cove با کلید API شما، از قبل SDK را می‌شناسد و می‌تواند در صورت نیاز پارامترهای دقیق متدها و مثال‌ها را جستجو کند. نیازی به هیچ تنظیمی نیست.

Cove همچنین یک نسخه با کلید API شخصی (bring-your-own-key) از عامل متن‌باز **Cline** را در نوار کناری دارد. دستور بالا را در پروژه خود اجرا کنید تا Cline هم فایل `AGENTS.md` و مهارت `cove-sdk` را بخواند.

## به صورت دستی: مهارت (skill)

مهارت یک پوشه از دستورالعمل‌هاست که ابزار هوش مصنوعی هنگام نیاز در یک کار آن را می‌خواند. مهارت Cove SDK شامل یک راهنمای کوتاه (`SKILL.md`)، فهرست همه متدها (`INDEX.md`) و مرجع کامل (`references/`) است.

1. فایل [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) را دانلود و از حالت فشرده خارج کنید. پوشه‌ای به نام `cove-sdk` دریافت می‌کنید.
2. آن پوشه را در جایی قرار دهید که ابزار شما به دنبال مهارت‌ها می‌گردد. برای Claude Code: مسیر `.claude/skills/cove-sdk` در پروژه شما، یا `~/.claude/skills/cove-sdk` برای همه پروژه‌ها. برای Codex: مسیر `.agents/skills/cove-sdk` در پروژه شما، یا `~/.agents/skills/cove-sdk`.
3. آنچه می‌خواهید را درخواست کنید، مثلاً «یک اسکریپت Cove که متن داخل یک عکس را می‌خواند». وقتی کار مربوط به Cove باشد، ابزار خودش مهارت را باز می‌کند.

Cursor، GitHub Copilot و سایر ابزارهایی که مهارت‌ها را نمی‌خوانند از یادداشت زیر استفاده می‌کنند.

## هر ابزاری: یادداشت AGENTS.md

بسیاری از ابزارهای هوش مصنوعی فایلی به نام `AGENTS.md` را در ریشه پروژه شما می‌خوانند. [یادداشت Cove SDK](https://coveide.app/docs/skill/AGENTS.md) را در آن کپی کنید. این یادداشت کوتاه است: قوانین مربوط به Python، Node و ترمینال، خطاها، مجوزها، فایل‌ها و محل یافتن هر متد.

همین متن در `CLAUDE.md` (برای Claude Code) و `.github/copilot-instructions.md` (برای GitHub Copilot) نیز کار می‌کند.

## نکاتی برای نتایج بهتر

- بگویید اسکریپت کجا اجرا می‌شود: «یک اسکریپت برای Cove روی iPhone»، به زبان Python، Node یا در ترمینال.
- از آن بخواهید لغو شدن (`None` در Python، `null` در Node) و خطاهایی را که می‌توانید برطرف کنید، مانند `permission-denied`، مدیریت کند.
- اسکریپت جدید را یک بار در Cove و در حالی که برنامه باز است اجرا کنید تا iOS بتواند مجوزها را درخواست کند.
- اگر نامی وجود نداشته باشد، اسکریپت با خطا متوقف می‌شود. از دستیار بخواهید نام را در `INDEX.md` بررسی کند.

## همه فایل‌ها

| فایل | چیست |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | فهرستی از صفحات وب و مستندات Cove، برای ابزارهای هوش مصنوعی. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | فهرست صفحات مستندات فقط. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | کل مستندات در یک فایل Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | مهارت، به صورت یک پوشه برای خارج کردن از حالت فشرده. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | راهنمای مهارت، همراه با [INDEX.md](https://coveide.app/docs/skill/INDEX.md) و `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | یادداشت برای فایل `AGENTS.md` یک پروژه. |

هر صفحه از این مستندات به صورت Markdown ساده نیز در دسترس است؛ کافی است در نشانی آن به جای آخرین اسلش، `.md` بگذارید، مانند [docs/getting-started.md](https://coveide.app/docs/getting-started.md). صفحه شروع [docs/index.md](https://coveide.app/docs/index.md) است.
