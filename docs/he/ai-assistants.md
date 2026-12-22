# שימוש עם עוזרי AI

עוזרי AI כמו ChatGPT,‏ Claude,‏ Codex,‏ Cursor ו-GitHub Copilot יכולים לכתוב עבורכם סקריפטים ל-Cove ברגע שהם מכירים את Cove SDK.‏ Cove מפרסמת את כל מה שהם צריכים: skill, הערה קצרה לפרויקט שלכם, ואת כל התיעוד בקובץ אחד.

## הדרך המהירה ביותר: קישור אחד

בעוזר צ'אט, התחילו את הבקשה בקישור לתיעוד המלא:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

אם העוזר לא יכול לפתוח קישורים, הורידו את הקובץ וצרפו אותו לצ'אט במקום זאת.

## בתוך Cove: פקודה אחת

פתחו את הפרויקט ב-Cove והריצו את **Cove SDK: Add Instructions for AI to This Project** מתפריט העזרה (Help) או מלוח הפקודות (Command Palette – הרשימה הניתנת לחיפוש של כל פקודות Cove;‏ ⇧⌘P במקלדת). הפקודה מוסיפה סעיף של Cove SDK לקובץ `AGENTS.md` של הפרויקט, ואת ה-skill בשם `cove-sdk` אל `.agents/skills/` ואל `.claude/skills/` (כעותקים, לא כקישורים).

הקבצים עוברים יחד עם הפרויקט דרך iCloud Drive או Git, כך שכלי ה-AI במחשב שלכם מוצא אותם, והסקריפטים שהוא כותב רצים ב-Cove.

Cove AI, הצ'אט המובנה של Cove עם מפתח ה-API שלכם, כבר מכיר את ה-SDK ויכול לבדוק פרמטרים מדויקים של מתודות ודוגמאות לפי הצורך. אין צורך להגדיר דבר.

Cove כוללת גם גרסת מפתח-משלכם (bring-your-own-key) של סוכן הקוד הפתוח **Cline** בסרגל הצד. הריצו את הפקודה שלמעלה בפרויקט כדי שגם Cline יקרא את `AGENTS.md` ואת ה-skill של `cove-sdk`.

## ידנית: ה-skill

skill הוא תיקיית הוראות שכלי AI קורא כאשר משימה דורשת זאת. ה-skill של Cove SDK כולל מדריך קצר (`SKILL.md`), רשימה של כל מתודה (`INDEX.md`) ואת המפרט המלא (`references/`).

1. הורידו את [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) וחלצו אותו. תקבלו תיקייה בשם `cove-sdk`.
2. שימו את התיקייה במקום שבו הכלי שלכם מחפש skills. עבור Claude Code:‏ `.claude/skills/cove-sdk` בפרויקט שלכם, או `~/.claude/skills/cove-sdk` עבור כל הפרויקטים. עבור Codex:‏ `.agents/skills/cove-sdk` בפרויקט שלכם, או `~/.agents/skills/cove-sdk`.
3. בקשו את מה שאתם צריכים, למשל "סקריפט ל-Cove שקורא טקסט מתוך תמונה". הכלי פותח את ה-skill בעצמו כשהמשימה קשורה ל-Cove.

Cursor,‏ GitHub Copilot וכלים אחרים שלא קוראים skills משתמשים בהערה שלמטה.

## לכל כלי: הערת AGENTS.md

כלי AI רבים קוראים קובץ בשם `AGENTS.md` בתיקייה הראשית של הפרויקט. העתיקו לתוכו את [ההערה של Cove SDK](https://coveide.app/docs/skill/AGENTS.md). היא קצרה: הכללים עבור Python,‏ Node והטרמינל, שגיאות, הרשאות, קבצים, והיכן למצוא כל מתודה.

אותו טקסט עובד גם ב-`CLAUDE.md` (עבור Claude Code) וב-`.github/copilot-instructions.md` (עבור GitHub Copilot).

## טיפים לתוצאות טובות

- ציינו היכן הסקריפט רץ: "סקריפט עבור Cove ב-iPhone", ב-Python,‏ Node או בטרמינל.
- בקשו מהעוזר לטפל בביטול (`None` ב-Python,‏ `null` ב-Node) ובשגיאות שניתן לתקן, כמו `permission-denied`.
- הריצו את הסקריפט החדש פעם אחת ב-Cove כשהאפליקציה פתוחה, כדי ש-iOS תוכל לבקש הרשאות.
- אם שם מסוים לא קיים, הסקריפט נעצר עם שגיאה. בקשו מהעוזר לבדוק את השם ב-`INDEX.md`.

## כל הקבצים

| קובץ | מהו |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | רשימת דפי האינטרנט והתיעוד של Cove, עבור כלי AI. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | רשימה של דפי התיעוד בלבד. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | כל התיעוד בקובץ Markdown אחד. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | ה-skill, כתיקייה לחילוץ. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | המדריך של ה-skill, יחד עם [INDEX.md](https://coveide.app/docs/skill/INDEX.md) ו-`references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | ההערה עבור קובץ `AGENTS.md` של הפרויקט. |

כל דף בתיעוד הזה זמין גם כ-Markdown פשוט, בכתובת שלו עם `.md` במקום הלוכסן האחרון, כמו [docs/getting-started.md](https://coveide.app/docs/getting-started.md). דף הפתיחה הוא [docs/index.md](https://coveide.app/docs/index.md).
