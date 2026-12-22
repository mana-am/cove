# AI ಸಹಾಯಕರೊಂದಿಗೆ ಬಳಸಿ

ChatGPT, Claude, Codex, Cursor ಮತ್ತು GitHub Copilot ನಂತಹ AI ಸಹಾಯಕರು ಒಮ್ಮೆ Cove SDK ಅನ್ನು ತಿಳಿದುಕೊಂಡರೆ, ನಿಮಗಾಗಿ Cove ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ಬರೆಯಬಲ್ಲವು. ಅವುಗಳಿಗೆ ಅಗತ್ಯವಿರುವುದನ್ನು Cove ಪ್ರಕಟಿಸುತ್ತದೆ: ಒಂದು skill, ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್‌ಗಾಗಿ ಒಂದು ಚಿಕ್ಕ ಟಿಪ್ಪಣಿ, ಮತ್ತು ಒಂದೇ ಫೈಲ್‌ನಲ್ಲಿ ಸಂಪೂರ್ಣ ದಾಖಲೆ.

## ಅತ್ಯಂತ ವೇಗದ ಮಾರ್ಗ: ಒಂದು ಲಿಂಕ್

ಚಾಟ್ ಸಹಾಯಕದಲ್ಲಿ, ಸಂಪೂರ್ಣ ದಾಖಲೆಯ ಲಿಂಕ್‌ನೊಂದಿಗೆ ನಿಮ್ಮ ವಿನಂತಿಯನ್ನು ಪ್ರಾರಂಭಿಸಿ:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

ಸಹಾಯಕಕ್ಕೆ ಲಿಂಕ್‌ಗಳನ್ನು ತೆರೆಯಲು ಸಾಧ್ಯವಾಗದಿದ್ದರೆ, ಬದಲಿಗೆ ಫೈಲ್ ಅನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ ಮತ್ತು ಅದನ್ನು ಚಾಟ್‌ಗೆ ಲಗತ್ತಿಸಿ.

## Cove ನಲ್ಲಿ: ಒಂದು ಕಮಾಂಡ್

Cove ನಲ್ಲಿ ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್ ಅನ್ನು ತೆರೆಯಿರಿ ಮತ್ತು Help ಮೆನುವಿನಿಂದ ಅಥವಾ Command Palette (Cove ನ ಎಲ್ಲಾ ಕಮಾಂಡ್‌ಗಳ ಹುಡುಕಬಹುದಾದ ಪಟ್ಟಿ; ಕೀಬೋರ್ಡ್‌ನಲ್ಲಿ ⇧⌘P) ನಿಂದ **Cove SDK: Add Instructions for AI to This Project** ಅನ್ನು ರನ್ ಮಾಡಿ. ಇದು ಪ್ರಾಜೆಕ್ಟ್‌ನ `AGENTS.md` ಗೆ Cove SDK ವಿಭಾಗವನ್ನು ಸೇರಿಸುತ್ತದೆ, ಮತ್ತು `cove-sdk` skill ಅನ್ನು `.agents/skills/` ಹಾಗೂ `.claude/skills/` ಗೆ (ಲಿಂಕ್‌ಗಳಾಗಿ ಅಲ್ಲ, ಪ್ರತಿಗಳಾಗಿ) ಸೇರಿಸುತ್ತದೆ.

ಈ ಫೈಲ್‌ಗಳು iCloud Drive ಅಥವಾ Git ಮೂಲಕ ಪ್ರಾಜೆಕ್ಟ್‌ನೊಂದಿಗೆ ಪ್ರಯಾಣಿಸುತ್ತವೆ, ಆದ್ದರಿಂದ ನಿಮ್ಮ ಕಂಪ್ಯೂಟರ್‌ನಲ್ಲಿರುವ AI ಟೂಲ್ ಅವುಗಳನ್ನು ಹುಡುಕುತ್ತದೆ ಮತ್ತು ಅದು ಬರೆಯುವ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು Cove ನಲ್ಲಿ ರನ್ ಆಗುತ್ತವೆ.

ನಿಮ್ಮ API ಕೀಲಿಯೊಂದಿಗೆ Cove ನ ಸ್ವಂತ ಚಾಟ್ ಆದ Cove AI ಗೆ ಈಗಾಗಲೇ SDK ತಿಳಿದಿದೆ ಮತ್ತು ಅಗತ್ಯವಿದ್ದಾಗ ನಿಖರವಾದ ಮೆಥಡ್ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳು ಮತ್ತು ಉದಾಹರಣೆಗಳನ್ನು ಹುಡುಕಬಲ್ಲದು. ಇದರಲ್ಲಿ ಸೆಟ್ ಅಪ್ ಮಾಡಲು ಏನೂ ಇಲ್ಲ.

Cove ಸೈಡ್‌ಬಾರ್‌ನಲ್ಲಿ ಓಪನ್-ಸೋರ್ಸ್ **Cline** ಏಜೆಂಟ್‌ನ ನಿಮ್ಮದೇ ಕೀಲಿ ತರುವ (bring-your-own-key) ಆವೃತ್ತಿಯನ್ನೂ ಒಳಗೊಂಡಿದೆ. Cline ಕೂಡ `AGENTS.md` ಮತ್ತು `cove-sdk` skill ಅನ್ನು ಓದುವಂತೆ ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ ಮೇಲಿನ ಕಮಾಂಡ್ ಅನ್ನು ರನ್ ಮಾಡಿ.

## ಕೈಯಾರೆ: skill

skill ಎಂದರೆ ಒಂದು ಕೆಲಸಕ್ಕೆ ಅಗತ್ಯವಿದ್ದಾಗ AI ಟೂಲ್ ಓದುವ ಸೂಚನೆಗಳ ಫೋಲ್ಡರ್ ಆಗಿದೆ. Cove SDK skill ಒಂದು ಚಿಕ್ಕ ಮಾರ್ಗದರ್ಶಿ (`SKILL.md`), ಪ್ರತಿ ಮೆಥಡ್‌ನ ಪಟ್ಟಿ (`INDEX.md`) ಮತ್ತು ಸಂಪೂರ್ಣ ಉಲ್ಲೇಖವನ್ನು (`references/`) ಹೊಂದಿದೆ.

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) ಅನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ ಮತ್ತು ಅನ್‌ಜಿಪ್ ಮಾಡಿ. ನಿಮಗೆ `cove-sdk` ಎಂಬ ಫೋಲ್ಡರ್ ಸಿಗುತ್ತದೆ.
2. ನಿಮ್ಮ ಟೂಲ್ skill ಗಳನ್ನು ಹುಡುಕುವ ಜಾಗದಲ್ಲಿ ಆ ಫೋಲ್ಡರ್ ಅನ್ನು ಇರಿಸಿ. Claude Code: ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ `.claude/skills/cove-sdk`, ಅಥವಾ ಪ್ರತಿ ಪ್ರಾಜೆಕ್ಟ್‌ಗಾಗಿ `~/.claude/skills/cove-sdk`. Codex: ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ `.agents/skills/cove-sdk`, ಅಥವಾ `~/.agents/skills/cove-sdk`.
3. ನಿಮಗೆ ಬೇಕಾದುದನ್ನು ಕೇಳಿ, ಉದಾಹರಣೆಗೆ "ಫೋಟೋದಲ್ಲಿರುವ ಪಠ್ಯವನ್ನು ಓದುವ Cove ಸ್ಕ್ರಿಪ್ಟ್". ಕೆಲಸವು Cove ಕುರಿತಾಗಿದ್ದಾಗ ಟೂಲ್ ತಾನಾಗಿಯೇ skill ಅನ್ನು ತೆರೆಯುತ್ತದೆ.

Cursor, GitHub Copilot ಮತ್ತು skill ಗಳನ್ನು ಓದದ ಇತರ ಟೂಲ್‌ಗಳು ಕೆಳಗಿನ ಟಿಪ್ಪಣಿಯನ್ನು ಬಳಸುತ್ತವೆ.

## ಯಾವುದೇ ಟೂಲ್: AGENTS.md ಟಿಪ್ಪಣಿ

ಅನೇಕ AI ಟೂಲ್‌ಗಳು ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್‌ನ ಮೇಲ್ಭಾಗದಲ್ಲಿ `AGENTS.md` ಎಂಬ ಫೈಲ್ ಅನ್ನು ಓದುತ್ತವೆ. ಅದರಲ್ಲಿ [Cove SDK ಟಿಪ್ಪಣಿ](https://coveide.app/docs/skill/AGENTS.md) ಯನ್ನು ಕಾಪಿ ಮಾಡಿ. ಇದು ಚಿಕ್ಕದಾಗಿದೆ: Python, Node ಮತ್ತು ಟರ್ಮಿನಲ್‌ಗಾಗಿ ನಿಯಮಗಳು, ದೋಷಗಳು, ಅನುಮತಿಗಳು, ಫೈಲ್‌ಗಳು ಮತ್ತು ಪ್ರತಿ ಮೆಥಡ್ ಅನ್ನು ಎಲ್ಲಿ ಹುಡುಕಬೇಕು ಎಂಬುದನ್ನು ಒಳಗೊಂಡಿದೆ.

ಇದೇ ಪಠ್ಯವು `CLAUDE.md` (Claude Code) ಮತ್ತು `.github/copilot-instructions.md` (GitHub Copilot) ನಲ್ಲಿಯೂ ಕೆಲಸ ಮಾಡುತ್ತದೆ.

## ಉತ್ತಮ ಫಲಿತಾಂಶಗಳಿಗಾಗಿ ಸಲಹೆಗಳು

- ಸ್ಕ್ರಿಪ್ಟ್ ಎಲ್ಲಿ ರನ್ ಆಗುತ್ತದೆ ಎಂಬುದನ್ನು ತಿಳಿಸಿ: Python, Node ಅಥವಾ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ "iPhone ನಲ್ಲಿ Cove ಗಾಗಿ ಸ್ಕ್ರಿಪ್ಟ್".
- ರದ್ದುಗೊಳಿಸುವಿಕೆಯನ್ನು (Python ನಲ್ಲಿ `None`, Node ನಲ್ಲಿ `null`) ಮತ್ತು `permission-denied` ನಂತಹ ನೀವು ಸರಿಪಡಿಸಬಹುದಾದ ದೋಷಗಳನ್ನು ನಿರ್ವಹಿಸಲು ಅದಕ್ಕೆ ಹೇಳಿ.
- ಆ್ಯಪ್ ತೆರೆದಿರುವಾಗ Cove ನಲ್ಲಿ ಹೊಸ ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು ಒಮ್ಮೆ ರನ್ ಮಾಡಿ, ಇದರಿಂದ iOS ಅನುಮತಿಗಳನ್ನು ಕೇಳಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ.
- ಒಂದು ಹೆಸರು ಅಸ್ತಿತ್ವದಲ್ಲಿಲ್ಲದಿದ್ದರೆ, ಸ್ಕ್ರಿಪ್ಟ್ ದೋಷದೊಂದಿಗೆ ನಿಲ್ಲುತ್ತದೆ. `INDEX.md` ನಲ್ಲಿ ಹೆಸರನ್ನು ಪರಿಶೀಲಿಸಲು ಸಹಾಯಕರಿಗೆ ಕೇಳಿ.

## ಪ್ರತಿಯೊಂದು ಫೈಲ್

| ಫೈಲ್ | ಅದು ಏನು |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | AI ಟೂಲ್‌ಗಳಿಗಾಗಿ Cove ನ ವೆಬ್ ಪುಟಗಳು ಮತ್ತು ದಾಖಲೆಗಳ ಪಟ್ಟಿ. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | ದಾಖಲೆ ಪುಟಗಳ ಪಟ್ಟಿ ಮಾತ್ರ. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | ಒಂದೇ Markdown ಫೈಲ್‌ನಲ್ಲಿ ಸಂಪೂರ್ಣ ದಾಖಲೆ. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | ಅನ್‌ಜಿಪ್ ಮಾಡಲು ಫೋಲ್ಡರ್ ರೂಪದಲ್ಲಿರುವ skill. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | [INDEX.md](https://coveide.app/docs/skill/INDEX.md) ಮತ್ತು `references/<namespace>.md` ನೊಂದಿಗೆ skill ನ ಮಾರ್ಗದರ್ಶಿ. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | ಪ್ರಾಜೆಕ್ಟ್‌ನ `AGENTS.md` ಗಾಗಿ ಟಿಪ್ಪಣಿ. |

ಈ ದಾಖಲೆಗಳ ಪ್ರತಿಯೊಂದು ಪುಟವೂ ಸರಳ Markdown ಆಗಿದೆ, ಅದರ ವಿಳಾಸದಲ್ಲಿ ಕೊನೆಯ ಸ್ಲ್ಯಾಶ್ ಬದಲಿಗೆ `.md` ಇರುತ್ತದೆ, ಉದಾಹರಣೆಗೆ [docs/getting-started.md](https://coveide.app/docs/getting-started.md). ಆರಂಭಿಕ ಪುಟವು [docs/index.md](https://coveide.app/docs/index.md) ಆಗಿದೆ.
