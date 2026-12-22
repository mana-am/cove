# Használat AI-asszisztensekkel

Az olyan AI-asszisztensek, mint a ChatGPT, a Claude, a Codex, a Cursor és a GitHub Copilot, képesek Cove-szkripteket írni neked, amint megismerik a Cove SDK-t. A Cove mindent közzétesz, amire szükségük van: egy skillt, egy rövid jegyzetet a projektedhez, valamint a teljes dokumentációt egyetlen fájlban.

## A leggyorsabb út: egyetlen link

Egy chat-asszisztensben kezdd a kérésedet a teljes dokumentációra mutató linkkel:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Ha az asszisztens nem tudja megnyitni a linkeket, töltsd le a fájlt, és csatold a beszélgetéshez.

## A Cove-ban: egyetlen parancs

Nyisd meg a projektedet a Cove-ban, és futtasd a **Cove SDK: Add Instructions for AI to This Project** parancsot a Súgó menüből vagy a parancspalettáról (a Cove összes parancsának kereshető listája; billentyűzeten ⇧⌘P). Ez hozzáad egy Cove SDK szakaszt a projekt `AGENTS.md` fájljához, valamint a `cove-sdk` skillt a `.agents/skills/` és a `.claude/skills/` mappákba (másolatként, nem linkként).

A fájlok az iCloud Drive-on vagy a Git-en keresztül együtt utaznak a projekttel, így a számítógépeden lévő AI-eszköz megtalálja őket, az általa írt szkriptek pedig futnak a Cove-ban.

A Cove AI, a Cove saját, a te API-kulcsoddal működő chatje már eleve ismeri az SDK-t, és kérésre meg tudja keresni a pontos metódusparamétereket és példákat. Semmit sem kell beállítani.

A Cove az oldalsávban tartalmazza a nyílt forráskódú **Cline** ügynök saját API-kulccsal használható változatát is. Futtasd a fenti parancsot a projektedben, hogy a Cline is beolvassa az `AGENTS.md` fájlt és a `cove-sdk` skillt.

## Kézzel: a skill

A skill egy utasításokat tartalmazó mappa, amelyet az AI-eszköz akkor olvas be, amikor egy feladathoz szüksége van rá. A Cove SDK skill tartalmaz egy rövid útmutatót (`SKILL.md`), az összes metódus listáját (`INDEX.md`) és a teljes referenciát (`references/`).

1. Töltsd le a [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) fájlt, és csomagold ki. Egy `cove-sdk` nevű mappát kapsz.
2. Helyezd ezt a mappát oda, ahol az eszközöd a skilleket keresi. Claude Code: `.claude/skills/cove-sdk` a projektedben, vagy `~/.claude/skills/cove-sdk` minden projekthez. Codex: `.agents/skills/cove-sdk` a projektedben, vagy `~/.agents/skills/cove-sdk`.
3. Kérd, amit szeretnél, például: „egy Cove-szkript, ami kiolvassa a szöveget egy fotóból”. Az eszköz magától megnyitja a skillt, ha a feladat a Cove-val kapcsolatos.

A Cursor, a GitHub Copilot és más, skilleket nem olvasó eszközök az alábbi jegyzetet használják.

## Bármely eszközhöz: az AGENTS.md jegyzet

Sok AI-eszköz beolvassa a projekted gyökerében található `AGENTS.md` fájlt. Másold bele [a Cove SDK-jegyzetet](https://coveide.app/docs/skill/AGENTS.md). Rövid: tartalmazza a Pythonra, a Node-ra és a terminálra vonatkozó szabályokat, a hibákat, az engedélyeket, a fájlokat, valamint azt, hol található az összes metódus.

Ugyanez a szöveg működik a `CLAUDE.md` (Claude Code) és a `.github/copilot-instructions.md` (GitHub Copilot) fájlokban is.

## Tippek a jó eredményhez

- Mondd meg, hol fut a szkript: „egy szkript a Cove-hoz iPhone-on”, Pythonban, Node-ban vagy a terminálban.
- Kérd meg, hogy kezelje a mégsem műveletet (`None` Pythonban, `null` Node-ban) és a javítható hibákat, például a `permission-denied` hibát.
- Futtasd le az új szkriptet egyszer a Cove-ban nyitott alkalmazás mellett, hogy az iOS elkérhesse az engedélyeket.
- Ha egy név nem létezik, a szkript hibával leáll. Kérd meg az asszisztenst, hogy ellenőrizze a nevet az `INDEX.md` fájlban.

## Minden fájl

| Fájl | Mi ez |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | A Cove weboldalainak és dokumentációjának listája AI-eszközök számára. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Csak a dokumentációs oldalak listája. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | A teljes dokumentáció egyetlen Markdown-fájlban. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | A skill, kicsomagolható mappaként. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | A skill útmutatója, az [INDEX.md](https://coveide.app/docs/skill/INDEX.md) és a `references/<namespace>.md` fájlokkal. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | A projekt `AGENTS.md` fájljába szánt jegyzet. |

A dokumentáció minden oldala elérhető egyszerű Markdownként is, ha a címében az utolsó perjel helyére `.md` kerül, például: [docs/getting-started.md](https://coveide.app/docs/getting-started.md). A kezdőlap a [docs/index.md](https://coveide.app/docs/index.md).
