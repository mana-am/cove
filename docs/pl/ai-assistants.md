# Używanie z asystentami AI

Asystenci AI, tacy jak ChatGPT, Claude, Codex, Cursor i GitHub Copilot, mogą pisać dla Ciebie skrypty Cove, gdy poznają Cove SDK. Cove udostępnia wszystko, czego potrzebują: skill, krótką notatkę do projektu oraz całą dokumentację w jednym pliku.

## Najszybszy sposób: jeden link

W asystencie czatowym rozpocznij prośbę od linku do całej dokumentacji:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Jeśli asystent nie może otwierać linków, pobierz plik i załącz go w czacie.

## W Cove: jedno polecenie

Otwórz swój projekt w Cove i uruchom **Cove SDK: Add Instructions for AI to This Project** z menu Pomoc lub Palety poleceń (przeszukiwalnej listy wszystkich poleceń Cove; ⇧⌘P na klawiaturze). Doda to sekcję Cove SDK do pliku `AGENTS.md` projektu oraz skill `cove-sdk` do `.agents/skills/` i `.claude/skills/` (jako kopie, nie linki).

Pliki podróżują z projektem przez iCloud Drive lub Git, więc narzędzie AI na Twoim komputerze je znajdzie, a napisane przez nie skrypty zadziałają w Cove.

Cove AI, własny czat Cove z Twoim kluczem API, już zna SDK i potrafi na żądanie sprawdzić dokładne parametry metod oraz przykłady. Nie trzeba niczego konfigurować.

Cove zawiera także wbudowaną w pasku bocznym wersję agenta open-source **Cline** działającą z Twoim własnym kluczem. Uruchom powyższe polecenie w swoim projekcie, aby Cline również odczytywał `AGENTS.md` oraz skill `cove-sdk`.

## Ręcznie: skill

Skill to folder z instrukcjami, który narzędzie AI odczytuje, gdy wymaga tego zadanie. Skill Cove SDK zawiera krótki przewodnik (`SKILL.md`), listę wszystkich metod (`INDEX.md`) oraz pełną dokumentację referencyjną (`references/`).

1. Pobierz [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) i rozpakuj archiwum. Otrzymasz folder o nazwie `cove-sdk`.
2. Umieść ten folder tam, gdzie Twoje narzędzie szuka skilli. Claude Code: `.claude/skills/cove-sdk` w projekcie lub `~/.claude/skills/cove-sdk` dla wszystkich projektów. Codex: `.agents/skills/cove-sdk` w projekcie lub `~/.agents/skills/cove-sdk`.
3. Poproś o to, czego potrzebujesz, na przykład „skrypt Cove, który odczytuje tekst ze zdjęcia”. Narzędzie samo otworzy skill, gdy zadanie będzie dotyczyć Cove.

Cursor, GitHub Copilot i inne narzędzia, które nie odczytują skilli, korzystają z poniższej notatki.

## Dowolne narzędzie: notatka AGENTS.md

Wiele narzędzi AI odczytuje plik `AGENTS.md` w głównym katalogu projektu. Skopiuj do niego [notatkę Cove SDK](https://coveide.app/docs/skill/AGENTS.md). Jest krótka: zawiera zasady dla Python, Node i terminala, obsługę błędów, uprawnienia, pliki oraz informacje, gdzie znaleźć każdą metodę.

Ten sam tekst działa w plikach `CLAUDE.md` (Claude Code) oraz `.github/copilot-instructions.md` (GitHub Copilot).

## Wskazówki zapewniające dobre wyniki

- Określ, gdzie skrypt ma działać: „skrypt dla Cove na iPhone”, w języku Python, Node lub w terminalu.
- Poproś o obsługę anulowania (`None` w Python, `null` w Node) oraz błędów, które możesz naprawić, takich jak `permission-denied`.
- Uruchom nowy skrypt raz w Cove przy otwartej aplikacji, aby iOS mógł poprosić o uprawnienia.
- Jeśli jakaś nazwa nie istnieje, skrypt zatrzyma się z błędem. Poproś asystenta o sprawdzenie nazwy w pliku `INDEX.md`.

## Wszystkie pliki

| Plik | Co to jest |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Lista stron internetowych i dokumentacji Cove dla narzędzi AI. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Lista samych stron dokumentacji. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Cała dokumentacja w jednym pliku Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skill jako folder do rozpakowania. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Przewodnik skilla wraz z [INDEX.md](https://coveide.app/docs/skill/INDEX.md) i `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Notatka do pliku `AGENTS.md` projektu. |

Każda strona tej dokumentacji jest również dostępna jako zwykły plik Markdown pod swoim adresem z `.md` zamiast ostatniego ukośnika, na przykład [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Strona startowa to [docs/index.md](https://coveide.app/docs/index.md).
