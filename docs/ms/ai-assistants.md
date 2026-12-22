# Gunakan dengan pembantu AI

Pembantu AI seperti ChatGPT, Claude, Codex, Cursor dan GitHub Copilot boleh menulis skrip Cove untuk anda sebaik sahaja ia mengenali Cove SDK. Cove menerbitkan semua yang diperlukan: satu skill, satu nota ringkas untuk projek anda, dan keseluruhan dokumentasi dalam satu fail.

## Cara paling pantas: satu pautan

Dalam pembantu sembang, mulakan permintaan anda dengan pautan ke keseluruhan dokumentasi:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Jika pembantu tidak dapat membuka pautan, muat turun fail tersebut dan lampirkannya ke dalam sembang.

## Dalam Cove: satu perintah

Buka projek anda dalam Cove dan jalankan **Cove SDK: Add Instructions for AI to This Project** daripada menu Help atau Command Palette (senarai boleh cari bagi semua perintah Cove; ⇧⌘P pada papan kekunci). Ia menambah bahagian Cove SDK ke dalam `AGENTS.md` projek, dan skill `cove-sdk` ke `.agents/skills/` serta `.claude/skills/` (sebagai salinan, bukan pautan).

Fail-fail ini bergerak bersama projek melalui iCloud Drive atau Git, jadi alat AI pada komputer anda dapat menemuinya, dan skrip yang ditulisnya boleh dijalankan dalam Cove.

Cove AI, sembang terbina dalam Cove menggunakan kunci API anda sendiri, sudah mengenali SDK ini dan boleh mencari parameter kaedah serta contoh yang tepat mengikut keperluan. Tiada apa-apa yang perlu disediakan.

Cove turut menyertakan binaan bawa-kunci-sendiri bagi ejen sumber terbuka **Cline** di bar sisi. Jalankan perintah di atas dalam projek anda supaya Cline turut membaca `AGENTS.md` dan skill `cove-sdk`.

## Secara manual: skill

Skill ialah folder arahan yang dibaca oleh alat AI apabila sesuatu tugasan memerlukannya. Skill Cove SDK mempunyai panduan ringkas (`SKILL.md`), senarai setiap kaedah (`INDEX.md`) dan rujukan penuh (`references/`).

1. Muat turun [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) dan nyahzipkannya. Anda akan mendapat folder bernama `cove-sdk`.
2. Letakkan folder itu di tempat alat anda mencari skill. Claude Code: `.claude/skills/cove-sdk` dalam projek anda, atau `~/.claude/skills/cove-sdk` untuk setiap projek. Codex: `.agents/skills/cove-sdk` dalam projek anda, atau `~/.agents/skills/cove-sdk`.
3. Minta apa yang anda mahu, seperti "skrip Cove yang membaca teks dalam foto". Alat tersebut akan membuka skill itu dengan sendirinya apabila tugasan berkaitan dengan Cove.

Cursor, GitHub Copilot dan alat lain yang tidak membaca skill menggunakan nota di bawah.

## Mana-mana alat: nota AGENTS.md

Banyak alat AI membaca fail bernama `AGENTS.md` di bahagian atas projek anda. Salin [nota Cove SDK](https://coveide.app/docs/skill/AGENTS.md) ke dalamnya. Ia ringkas: peraturan untuk Python, Node dan terminal, ralat, keizinan, fail, serta tempat untuk mencari setiap kaedah.

Teks yang sama berfungsi dalam `CLAUDE.md` (Claude Code) dan `.github/copilot-instructions.md` (GitHub Copilot).

## Petua untuk hasil yang baik

- Nyatakan tempat skrip dijalankan: "skrip untuk Cove di iPhone", dalam Python, Node atau terminal.
- Minta ia mengendalikan Cancel (`None` dalam Python, `null` dalam Node) dan ralat yang boleh anda betulkan, seperti `permission-denied`.
- Jalankan skrip baharu itu sekali dalam Cove dengan aplikasi terbuka, supaya iOS boleh meminta keizinan.
- Jika sesuatu nama tidak wujud, skrip akan berhenti dengan ralat. Minta pembantu menyemak nama tersebut dalam `INDEX.md`.

## Setiap fail

| Fail | Apa itu |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Senarai halaman web dan dokumen Cove, untuk alat AI. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Senarai halaman dokumentasi sahaja. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Keseluruhan dokumentasi dalam satu fail Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skill, sebagai folder untuk dinyahzip. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Panduan skill, bersama [INDEX.md](https://coveide.app/docs/skill/INDEX.md) dan `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Nota untuk `AGENTS.md` projek. |

Setiap halaman dokumen ini juga tersedia dalam format Markdown biasa, pada alamatnya dengan `.md` menggantikan garis miring terakhir, seperti [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Halaman permulaan ialah [docs/index.md](https://coveide.app/docs/index.md).
