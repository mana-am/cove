# ໃຊ້ກັບຜູ້ຊ່ວຍ AI

ຜູ້ຊ່ວຍ AI ເຊັ່ນ ChatGPT, Claude, Codex, Cursor ແລະ GitHub Copilot ສາມາດຂຽນສະຄຣິບ Cove ໃຫ້ທ່ານໄດ້, ເມື່ອພວກມັນຮູ້ຈັກ Cove SDK. Cove ໄດ້ເຜີຍແຜ່ສິ່ງທີ່ພວກມັນຕ້ອງການຄື: skill, ບັນທຶກສັ້ນໆສຳລັບໂປຣເຈັກຂອງທ່ານ, ແລະ ເອກະສານທັງໝົດໃນໄຟລ໌ດຽວ.

## ວິທີທີ່ໄວທີ່ສຸດ: ລິ້ງດຽວ

ໃນຜູ້ຊ່ວຍແຊັດ, ໃຫ້ເລີ່ມຄຳຂໍຂອງທ່ານດ້ວຍລິ້ງໄປຫາເອກະສານທັງໝົດ:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

ຖ້າຜູ້ຊ່ວຍບໍ່ສາມາດເປີດລິ້ງໄດ້, ໃຫ້ດາວໂຫຼດໄຟລ໌ແລ້ວແນບໃສ່ໃນແຊັດແທນ.

## ໃນ Cove: ຄຳສັ່ງດຽວ

ເປີດໂປຣເຈັກຂອງທ່ານໃນ Cove ແລ້ວເອີ້ນໃຊ້ **Cove SDK: Add Instructions for AI to This Project** ຈາກເມນູ Help ຫຼື Command Palette (ລາຍການຄຳສັ່ງທັງໝົດຂອງ Cove ທີ່ຄົ້ນຫາໄດ້; ⇧⌘P ເທິງແປ້ນພິມ). ມັນຈະເພີ່ມພາກສ່ວນ Cove SDK ໃສ່ `AGENTS.md` ຂອງໂປຣເຈັກ, ແລະ ເພີ່ມ `cove-sdk` skill ໃສ່ `.agents/skills/` ແລະ `.claude/skills/` (ເປັນສຳເນົາ, ບໍ່ແມ່ນລິ້ງ).

ໄຟລ໌ເຫຼົ່ານີ້ຈະເດີນທາງໄປກັບໂປຣເຈັກຜ່ານ iCloud Drive ຫຼື Git, ດັ່ງນັ້ນເຄື່ອງມື AI ໃນຄອມພິວເຕີຂອງທ່ານຈະຊອກຫາພວກມັນພົບ, ແລະ ສະຄຣິບທີ່ມັນຂຽນກໍຈະແລ່ນໃນ Cove ໄດ້.

Cove AI, ແຊັດຂອງ Cove ເອງທີ່ໃຊ້ API key ຂອງທ່ານ, ຮູ້ຈັກ SDK ຢູ່ແລ້ວ ແລະ ສາມາດຄົ້ນຫາພາຣາມິເຕີຂອງເມທອດ ແລະ ຕົວຢ່າງທີ່ແນ່ນອນໄດ້ຕາມຄວາມຕ້ອງການ. ບໍ່ຈຳເປັນຕ້ອງຕັ້ງຄ່າຫຍັງເລີຍ.

Cove ຍັງລວມເອົາຕົວແທນ **Cline** ແບບໂອເພັນຊອສທີ່ໃຊ້ API key ຂອງທ່ານເອງຢູ່ໃນແຖບດ້ານຂ້າງ. ໃຫ້ເອີ້ນໃຊ້ຄຳສັ່ງຂ້າງເທິງໃນໂປຣເຈັກຂອງທ່ານ ເພື່ອໃຫ້ Cline ອ່ານ `AGENTS.md` ແລະ `cove-sdk` skill ນຳ.

## ດ້ວຍຕົນເອງ: skill

skill ແມ່ນໂຟນເດີຂອງຄຳແນະນຳທີ່ເຄື່ອງມື AI ຈະອ່ານເມື່ອໜ້າວຽກຕ້ອງການ. Cove SDK skill ມີຄູ່ມືສັ້ນໆ (`SKILL.md`), ລາຍການຂອງທຸກເມທອດ (`INDEX.md`) ແລະ ເອກະສານອ້າງອີງສະບັບເຕັມ (`references/`).

1. ດາວໂຫຼດ [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) ແລ້ວແຕກໄຟລ໌ອອກ. ທ່ານຈະໄດ້ໂຟນເດີທີ່ຊື່ວ່າ `cove-sdk`.
2. ວາງໂຟນເດີນັ້ນໄວ້ໃນບ່ອນທີ່ເຄື່ອງມືຂອງທ່ານຊອກຫາ skill. Claude Code: `.claude/skills/cove-sdk` ໃນໂປຣເຈັກຂອງທ່ານ, ຫຼື `~/.claude/skills/cove-sdk` ສຳລັບທຸກໂປຣເຈັກ. Codex: `.agents/skills/cove-sdk` ໃນໂປຣເຈັກຂອງທ່ານ, ຫຼື `~/.agents/skills/cove-sdk`.
3. ຂໍສິ່ງທີ່ທ່ານຕ້ອງການ, ເຊັ່ນ "a Cove script that reads the text in a photo". ເຄື່ອງມືຈະເປີດ skill ຂຶ້ນມາເອງເມື່ອໜ້າວຽກກ່ຽວກັບ Cove.

Cursor, GitHub Copilot ແລະ ເຄື່ອງມືອື່ນໆທີ່ບໍ່ອ່ານ skill ໃຫ້ໃຊ້ບັນທຶກຂ້າງລຸ່ມນີ້.

## ເຄື່ອງມືໃດກໍໄດ້: ບັນທຶກ AGENTS.md

ເຄື່ອງມື AI ຫຼາຍຕົວຈະອ່ານໄຟລ໌ທີ່ຊື່ວ່າ `AGENTS.md` ຢູ່ເທິງສຸດຂອງໂປຣເຈັກທ່ານ. ໃຫ້ສຳເນົາ [ບັນທຶກ Cove SDK](https://coveide.app/docs/skill/AGENTS.md) ໃສ່ໃນນັ້ນ. ມັນສັ້ນໆ: ກົດລະບຽບສຳລັບ Python, Node ແລະ ເທີມິນອລ, ຂໍ້ຜິດພາດ, ສິດການອະນຸຍາດ, ໄຟລ໌, ແລະ ບ່ອນຊອກຫາທຸກເມທອດ.

ຂໍ້ຄວາມດຽວກັນນີ້ໃຊ້ໄດ້ໃນ `CLAUDE.md` (Claude Code) ແລະ `.github/copilot-instructions.md` (GitHub Copilot).

## ເຄັດລັບເພື່ອໃຫ້ໄດ້ຜົນດີ

- ບອກວ່າສະຄຣິບຈະແລ່ນຢູ່ໃສ: "a script for Cove on iPhone", ໃນ Python, Node ຫຼື ເທີມິນອລ.
- ຂໍໃຫ້ມັນຈັດການການຍົກເລີກ (`None` ໃນ Python, `null` ໃນ Node) ແລະ ຂໍ້ຜິດພາດທີ່ທ່ານສາມາດແກ້ໄຂໄດ້, ເຊັ່ນ `permission-denied`.
- ແລ່ນສະຄຣິບໃໝ່ໜຶ່ງຄັ້ງໃນ Cove ໂດຍເປີດແອັບໄວ້, ເພື່ອໃຫ້ iOS ສາມາດຂໍສິດອະນຸຍາດໄດ້.
- ຖ້າຊື່ໃດໜຶ່ງບໍ່ມີຢູ່, ສະຄຣິບຈະຢຸດພ້ອມຂໍ້ຜິດພາດ. ໃຫ້ຂໍໃຫ້ຜູ້ຊ່ວຍກວດສອບຊື່ໃນ `INDEX.md`.

## ທຸກໄຟລ໌

| ໄຟລ໌ | ມັນແມ່ນຫຍັງ |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | ລາຍການໜ້າເວັບ ແລະ ເອກະສານຂອງ Cove, ສຳລັບເຄື່ອງມື AI. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | ລາຍການສະເພາະໜ້າເອກະສານເທົ່ານັ້ນ. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | ເອກະສານທັງໝົດໃນໄຟລ໌ Markdown ດຽວ. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | skill, ເປັນໂຟນເດີສຳລັບແຕກໄຟລ໌. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | ຄູ່ມືຂອງ skill, ພ້ອມດ້ວຍ [INDEX.md](https://coveide.app/docs/skill/INDEX.md) ແລະ `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | ບັນທຶກສຳລັບ `AGENTS.md` ຂອງໂປຣເຈັກ. |

ທຸກໜ້າຂອງເອກະສານເຫຼົ່ານີ້ຍັງເປັນ Markdown ທຳມະດາ, ຢູ່ທີ່ຢູ່ຂອງມັນໂດຍໃຊ້ `.md` ແທນເຄື່ອງໝາຍທັບສຸດທ້າຍ, ເຊັ່ນ [docs/getting-started.md](https://coveide.app/docs/getting-started.md). ໜ້າເລີ່ມຕົ້ນແມ່ນ [docs/index.md](https://coveide.app/docs/index.md).
