# Mit KI-Assistenten nutzen

KI-Assistenten wie ChatGPT, Claude, Codex, Cursor und GitHub Copilot können Cove-Skripte für dich schreiben, sobald sie das Cove SDK kennen. Cove stellt dafür alles Nötige bereit: einen Skill, einen kurzen Hinweis für dein Projekt und die gesamte Dokumentation in einer Datei.

## Der schnellste Weg: ein Link

Beginne deine Anfrage in einem Chat-Assistenten mit dem Link zur gesamten Dokumentation:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Falls der Assistent keine Links öffnen kann, lade die Datei herunter und hänge sie stattdessen an den Chat an.

## In Cove: ein Befehl

Öffne dein Projekt in Cove und führe **Cove SDK: Add Instructions for AI to This Project** über das Hilfemenü oder die Befehlspalette aus (die durchsuchbare Liste aller Befehle von Cove; ⇧⌘P auf einer Tastatur). Dadurch wird ein Abschnitt zum Cove SDK zur `AGENTS.md` des Projekts hinzugefügt sowie der Skill `cove-sdk` in `.agents/skills/` und `.claude/skills/` abgelegt (als Kopien, nicht als Links).

Die Dateien wandern über iCloud Drive oder Git mit dem Projekt mit, sodass das KI-Tool auf deinem Computer sie findet und die geschriebenen Skripte in Cove laufen.

Cove AI, der eigene Chat von Cove mit deinem API-Schlüssel, kennt das SDK bereits und kann bei Bedarf genaue Methodenparameter und Beispiele nachschlagen. Du musst nichts einrichten.

Cove enthält außerdem eine Bring-your-own-Key-Version des Open-Source-Agenten **Cline** in der Seitenleiste. Führe den obigen Befehl in deinem Projekt aus, damit Cline ebenfalls `AGENTS.md` und den Skill `cove-sdk` liest.

## Manuell: der Skill

Ein Skill ist ein Ordner mit Anweisungen, den ein KI-Tool liest, wenn eine Aufgabe es erfordert. Der Cove SDK-Skill enthält eine kurze Anleitung (`SKILL.md`), eine Liste aller Methoden (`INDEX.md`) und die vollständige Referenz (`references/`).

1. Lade [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) herunter und entpacke das Archiv. Du erhältst einen Ordner namens `cove-sdk`.
2. Lege diesen Ordner dort ab, wo dein Tool nach Skills sucht. Claude Code: `.claude/skills/cove-sdk` in deinem Projekt oder `~/.claude/skills/cove-sdk` für alle Projekte. Codex: `.agents/skills/cove-sdk` in deinem Projekt oder `~/.agents/skills/cove-sdk`.
3. Frage nach dem, was du brauchst, etwa „ein Cove-Skript, das den Text in einem Foto liest“. Das Tool öffnet den Skill von selbst, wenn es in der Aufgabe um Cove geht.

Cursor, GitHub Copilot und andere Tools, die keine Skills lesen, nutzen den Hinweis unten.

## Jedes Tool: der AGENTS.md-Hinweis

Viele KI-Tools lesen eine Datei namens `AGENTS.md` im Stammverzeichnis deines Projekts. Kopiere [den Cove SDK-Hinweis](https://coveide.app/docs/skill/AGENTS.md) hinein. Er ist kurz: die Regeln für Python, Node und das Terminal, Fehler, Berechtigungen, Dateien und wo jede Methode zu finden ist.

Derselbe Text funktioniert auch in `CLAUDE.md` (Claude Code) und `.github/copilot-instructions.md` (GitHub Copilot).

## Tipps für gute Ergebnisse

- Gib an, wo das Skript läuft: „ein Skript für Cove auf dem iPhone“, in Python, Node oder im Terminal.
- Bitte darum, Abbrüche (`None` in Python, `null` in Node) und behebbare Fehler wie `permission-denied` abzufangen.
- Führe das neue Skript einmal bei geöffneter App in Cove aus, damit iOS nach Berechtigungen fragen kann.
- Wenn ein Name nicht existiert, bricht das Skript mit einem Fehler ab. Bitte den Assistenten, den Namen in `INDEX.md` zu prüfen.

## Alle Dateien

| Datei | Was sie enthält |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Eine Liste der Webseiten und Dokumentationen von Cove für KI-Tools. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Eine Liste nur der Dokumentationsseiten. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Die gesamte Dokumentation in einer einzigen Markdown-Datei. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Der Skill als Ordner zum Entpacken. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Die Anleitung des Skills mit [INDEX.md](https://coveide.app/docs/skill/INDEX.md) und `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Der Hinweis für die `AGENTS.md` eines Projekts. |

Jede Seite dieser Dokumentation liegt auch als reines Markdown vor – unter ihrer Adresse mit `.md` anstelle des letzten Schrägstrichs, zum Beispiel [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Die Startseite ist [docs/index.md](https://coveide.app/docs/index.md).
