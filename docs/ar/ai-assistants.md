# الاستخدام مع مساعدي الذكاء الاصطناعي

يمكن لمساعدي الذكاء الاصطناعي مثل ChatGPT وClaude وCodex وCursor وGitHub Copilot كتابة نصوص برمجية لتطبيق Cove نيابةً عنك بمجرد معرفتهم بـ Cove SDK. ينشر Cove ما يحتاجون إليه: مهارة، وملاحظة قصيرة لمشروعك، والوثائق كاملةً في ملف واحد.

## أسرع طريقة: رابط واحد

في مساعد الدردشة، ابدأ طلبك برابط الوثائق الكاملة:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

إذا لم يتمكن المساعد من فتح الروابط، فقم بتنزيل الملف وإرفاقه في الدردشة بدلاً من ذلك.

## داخل Cove: أمر واحد

افتح مشروعك في Cove وشغّل **Cove SDK: Add Instructions for AI to This Project** من قائمة المساعدة أو لوحة الأوامر (القائمة القابلة للبحث لجميع أوامر Cove؛ ⇧⌘P على لوحة المفاتيح). يضيف هذا الأمر قسم Cove SDK إلى ملف `AGENTS.md` الخاص بالمشروع، ومهارة `cove-sdk` إلى `.agents/skills/` و`.claude/skills/` (كنسخ، وليس كروابط).

تنتقل الملفات مع المشروع عبر iCloud Drive أو Git، بحيث تعثر عليها أداة الذكاء الاصطناعي على جهازك، وتعمل النصوص البرمجية التي تكتبها داخل Cove.

يعرف Cove AI، وهو محادثة Cove الخاصة باستخدام مفتاح API الخاص بك، حزمة SDK بالفعل ويمكنه البحث عن معاملات الطرق الدقيقة والأمثلة عند الطلب. لا يوجد شيء يتعين إعداده.

يتضمن Cove أيضًا نسخة مفتوحة المصدر من وكيل **Cline** في الشريط الجانبي باستخدام مفتاحك الخاص. شغّل الأمر أعلاه في مشروعك حتى يقرأ Cline ملف `AGENTS.md` ومهارة `cove-sdk` أيضًا.

## يدويًا: المهارة

المهارة هي مجلد من التعليمات تقرأه أداة الذكاء الاصطناعي عندما تتطلب المهمة ذلك. تحتوي مهارة Cove SDK على دليل قصير (`SKILL.md`)، وقائمة بكل طريقة (`INDEX.md`)، والمرجع الكامل (`references/`).

1. نزّل [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) وفك ضغطه. ستحصل على مجلد باسم `cove-sdk`.
2. ضع ذلك المجلد في المكان الذي تبحث فيه أداتك عن المهارات. Claude Code: `.claude/skills/cove-sdk` في مشروعك، أو `~/.claude/skills/cove-sdk` لكل مشروع. Codex: `.agents/skills/cove-sdk` في مشروعك، أو `~/.agents/skills/cove-sdk`.
3. اطلب ما تريد، مثل «نص برمجي لتطبيق Cove يقرأ النص في صورة». تفتح الأداة المهارة من تلقاء نفسها عندما تتعلق المهمة بتطبيق Cove.

تستخدم Cursor وGitHub Copilot والأدوات الأخرى التي لا تقرأ المهارات الملاحظة أدناه.

## أي أداة: ملاحظة AGENTS.md

تقرأ العديد من أدوات الذكاء الاصطناعي ملفًا باسم `AGENTS.md` في أعلى مشروعك. انسخ [ملاحظة Cove SDK](https://coveide.app/docs/skill/AGENTS.md) إليه. إنها قصيرة: قواعد Python وNode والطرفية، والأخطاء، والأذونات، والملفات، وأين تجد كل طريقة.

يعمل النص نفسه في `CLAUDE.md` (لـ Claude Code) و`.github/copilot-instructions.md` (لـ GitHub Copilot).

## نصائح لنتائج جيدة

- حدد مكان تشغيل النص البرمجي: «نص برمجي لتطبيق Cove على iPhone»، بلغة Python أو Node أو الطرفية.
- اطلب منه معالجة الإلغاء (`None` في Python، و`null` في Node) والأخطاء التي يمكنك إصلاحها، مثل `permission-denied`.
- شغّل النص البرمجي الجديد مرة واحدة في Cove أثناء فتح التطبيق، حتى يتمكن iOS من طلب الأذونات.
- إذا لم يكن الاسم موجودًا، يتوقف النص البرمجي مع ظهور خطأ. اطلب من المساعد التحقق من الاسم في `INDEX.md`.

## كل ملف

| الملف | ما هو |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | قائمة بصفحات الويب ووثائق Cove، لأدوات الذكاء الاصطناعي. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | قائمة بصفحات الوثائق فقط. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | الوثائق كاملةً في ملف Markdown واحد. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | المهارة، كمجلد لفك ضغطه. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | دليل المهارة، مع [INDEX.md](https://coveide.app/docs/skill/INDEX.md) و`references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | الملاحظة الخاصة بملف `AGENTS.md` للمشروع. |

كل صفحة من هذه الوثائق هي أيضًا نص Markdown عادي، على عنوانها مع `.md` بدلاً من الشرطة المائلة الأخيرة، مثل [docs/getting-started.md](https://coveide.app/docs/getting-started.md). صفحة البداية هي [docs/index.md](https://coveide.app/docs/index.md).
