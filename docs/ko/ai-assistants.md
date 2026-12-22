# AI 어시스턴트와 함께 사용

ChatGPT, Claude, Codex, Cursor, GitHub Copilot 같은 AI 어시스턴트가 Cove SDK를 알게 되면 Cove 스크립트를 대신 작성해 줄 수 있습니다. Cove는 이에 필요한 스킬, 프로젝트용 짧은 안내, 그리고 전체 문서를 한 파일에 담아 제공합니다.

## 가장 빠른 방법: 링크 하나

채팅 어시스턴트에서 전체 문서 링크로 요청을 시작하세요:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

어시스턴트가 링크를 열 수 없다면, 파일을 다운로드해 채팅에 대신 첨부하세요.

## Cove에서: 명령 하나

Cove에서 프로젝트를 열고 도움말 메뉴 또는 명령 팔레트(Cove의 모든 명령을 검색할 수 있는 목록, 키보드에서는 ⇧⌘P)에서 **Cove SDK: Add Instructions for AI to This Project**를 실행하세요. 그러면 프로젝트의 `AGENTS.md`에 Cove SDK 섹션이 추가되고, `.agents/skills/`와 `.claude/skills/`에 `cove-sdk` 스킬이(링크가 아닌 복사본으로) 추가됩니다.

이 파일들은 iCloud Drive나 Git을 통해 프로젝트와 함께 이동하므로, 컴퓨터의 AI 도구가 이를 찾을 수 있고, 작성한 스크립트도 Cove에서 실행됩니다.

사용자 API 키를 사용하는 Cove 자체 채팅인 Cove AI는 이미 SDK를 알고 있어 필요할 때 정확한 메서드 매개변수와 예제를 바로 찾아볼 수 있습니다. 별도로 설정할 것이 없습니다.

또한 Cove는 사이드바에 오픈 소스 **Cline** 에이전트의 사용자 키 직접 입력(BYOK) 빌드도 포함하고 있습니다. 프로젝트에서 위 명령을 실행하면 Cline도 `AGENTS.md`와 `cove-sdk` 스킬을 읽습니다.

## 직접 설정: 스킬

스킬은 작업에 필요할 때 AI 도구가 읽는 지침 폴더입니다. Cove SDK 스킬에는 짧은 가이드(`SKILL.md`), 모든 메서드 목록(`INDEX.md`), 전체 레퍼런스(`references/`)가 들어 있습니다.

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip)을 다운로드해 압축을 풉니다. `cove-sdk`라는 폴더가 생깁니다.
2. 도구가 스킬을 찾는 위치에 해당 폴더를 넣으세요. Claude Code: 프로젝트의 `.claude/skills/cove-sdk`, 또는 모든 프로젝트에 적용하려면 `~/.claude/skills/cove-sdk`. Codex: 프로젝트의 `.agents/skills/cove-sdk`, 또는 `~/.agents/skills/cove-sdk`.
3. "사진 속 텍스트를 읽는 Cove 스크립트"처럼 원하는 내용을 요청하세요. Cove 관련 작업일 때 도구가 알아서 스킬을 엽니다.

Cursor, GitHub Copilot처럼 스킬을 읽지 않는 도구는 아래 안내를 사용하세요.

## 모든 도구에서: AGENTS.md 안내

많은 AI 도구가 프로젝트 최상단의 `AGENTS.md` 파일을 읽습니다. 여기에 [Cove SDK 안내](https://coveide.app/docs/skill/AGENTS.md)를 복사해 넣으세요. Python, Node, 터미널 규칙, 오류, 권한, 파일, 그리고 모든 메서드를 찾을 수 있는 위치가 짧게 정리되어 있습니다.

같은 내용을 `CLAUDE.md`(Claude Code)와 `.github/copilot-instructions.md`(GitHub Copilot)에서도 그대로 사용할 수 있습니다.

## 좋은 결과를 얻기 위한 팁

- 스크립트가 실행될 위치를 알려주세요: Python, Node 또는 터미널에서 실행되는 "iPhone용 Cove 스크립트".
- 취소(Python의 `None`, Node의 `null`)와 `permission-denied`처럼 직접 해결할 수 있는 오류를 처리해 달라고 요청하세요.
- iOS가 권한을 요청할 수 있도록, 새 스크립트를 앱이 열린 상태에서 Cove에서 한 번 실행하세요.
- 존재하지 않는 이름이면 스크립트가 오류와 함께 멈춥니다. 어시스턴트에게 `INDEX.md`에서 이름을 확인해 달라고 요청하세요.

## 모든 파일

| 파일 | 설명 |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | AI 도구를 위한 Cove 웹 페이지 및 문서 목록입니다. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | 문서 페이지들만의 목록입니다. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | 전체 문서를 하나의 Markdown 파일에 담은 것입니다. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | 압축을 풀어 사용하는 폴더 형태의 스킬입니다. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | [INDEX.md](https://coveide.app/docs/skill/INDEX.md) 및 `references/<namespace>.md`와 함께 제공되는 스킬 가이드입니다. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | 프로젝트의 `AGENTS.md`용 안내입니다. |

이 문서의 모든 페이지는 주소의 마지막 슬래시를 `.md`로 바꾼 일반 Markdown으로도 제공됩니다. 예를 들어 [docs/getting-started.md](https://coveide.app/docs/getting-started.md)와 같습니다. 시작 페이지는 [docs/index.md](https://coveide.app/docs/index.md)입니다.
