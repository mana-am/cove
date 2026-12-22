# Gunakan dengan asisten AI

Asisten AI seperti ChatGPT, Claude, Codex, Cursor, dan GitHub Copilot dapat menulis skrip Cove untuk Anda, setelah mereka mengenal Cove SDK. Cove menyediakan apa yang mereka butuhkan: sebuah skill, catatan singkat untuk proyek Anda, dan seluruh dokumentasi dalam satu file.

## Cara tercepat: satu tautan

Di asisten obrolan, awali permintaan Anda dengan tautan ke seluruh dokumentasi:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Jika asisten tidak dapat membuka tautan, unduh file tersebut dan lampirkan ke obrolan sebagai gantinya.

## Di Cove: satu perintah

Buka proyek Anda di Cove dan jalankan **Cove SDK: Add Instructions for AI to This Project** dari menu Help atau Command Palette (daftar semua perintah Cove yang dapat dicari; ⇧⌘P di papan ketik). Ini menambahkan bagian Cove SDK ke `AGENTS.md` proyek, dan skill `cove-sdk` ke `.agents/skills/` serta `.claude/skills/` (sebagai salinan, bukan tautan).

File-file tersebut ikut terbawa bersama proyek melalui iCloud Drive atau Git, sehingga alat AI di komputer Anda menemukannya, dan skrip yang ditulisnya berjalan di Cove.

Cove AI, obrolan bawaan Cove dengan kunci API Anda sendiri, sudah mengenal SDK dan dapat mencari parameter metode serta contoh yang tepat sesuai permintaan. Tidak ada yang perlu diatur.

Cove juga menyertakan versi bawaan dari agen sumber terbuka **Cline** dengan kunci API Anda sendiri di bar samping. Jalankan perintah di atas di proyek Anda agar Cline juga membaca `AGENTS.md` dan skill `cove-sdk`.

## Secara manual: skill

Skill adalah folder berisi instruksi yang dibaca alat AI saat tugas membutuhkannya. Skill Cove SDK memiliki panduan singkat (`SKILL.md`), daftar setiap metode (`INDEX.md`), dan referensi lengkap (`references/`).

1. Unduh [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) dan ekstrak. Anda akan mendapatkan folder bernama `cove-sdk`.
2. Letakkan folder tersebut di tempat alat Anda mencari skill. Claude Code: `.claude/skills/cove-sdk` di proyek Anda, atau `~/.claude/skills/cove-sdk` untuk setiap proyek. Codex: `.agents/skills/cove-sdk` di proyek Anda, atau `~/.agents/skills/cove-sdk`.
3. Minta apa yang Anda inginkan, misalnya "a Cove script that reads the text in a photo". Alat tersebut akan membuka skill dengan sendirinya saat tugas berkaitan dengan Cove.

Cursor, GitHub Copilot, dan alat lain yang tidak membaca skill menggunakan catatan di bawah ini.

## Alat apa pun: catatan AGENTS.md

Banyak alat AI membaca file bernama `AGENTS.md` di bagian atas proyek Anda. Salin [catatan Cove SDK](https://coveide.app/docs/skill/AGENTS.md) ke dalamnya. Isinya singkat: aturan untuk Python, Node, dan terminal, kesalahan, izin, file, serta tempat menemukan setiap metode.

Teks yang sama berfungsi di `CLAUDE.md` (Claude Code) dan `.github/copilot-instructions.md` (GitHub Copilot).

## Tips untuk hasil terbaik

- Sebutkan di mana skrip berjalan: "a script for Cove on iPhone", dalam Python, Node, atau terminal.
- Minta untuk menangani Batal (`None` di Python, `null` di Node) dan kesalahan yang dapat Anda perbaiki, seperti `permission-denied`.
- Jalankan skrip baru sekali di Cove dengan aplikasi terbuka, agar iOS dapat meminta izin.
- Jika suatu nama tidak ada, skrip berhenti dengan kesalahan. Minta asisten untuk memeriksa nama tersebut di `INDEX.md`.

## Semua file

| File | Penjelasan |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Daftar halaman web dan dokumentasi Cove, untuk alat AI. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Daftar halaman dokumentasi saja. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Seluruh dokumentasi dalam satu file Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skill, sebagai folder untuk diekstrak. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Panduan skill, dengan [INDEX.md](https://coveide.app/docs/skill/INDEX.md) dan `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Catatan untuk `AGENTS.md` proyek. |

Setiap halaman dokumentasi ini juga tersedia sebagai Markdown biasa, pada alamatnya dengan `.md` menggantikan garis miring terakhir, seperti [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Halaman awal adalah [docs/index.md](https://coveide.app/docs/index.md).
