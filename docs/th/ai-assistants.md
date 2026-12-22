# ใช้งานร่วมกับผู้ช่วย AI

ผู้ช่วย AI อย่าง ChatGPT, Claude, Codex, Cursor และ GitHub Copilot สามารถเขียนสคริปต์ Cove ให้คุณได้ทันทีที่รู้จัก Cove SDK โดย Cove มีสิ่งที่ผู้ช่วยเหล่านี้ต้องการให้ครบ ทั้ง skill บันทึกย่อสำหรับโปรเจกต์ของคุณ และเอกสารทั้งหมดในไฟล์เดียว

## วิธีที่เร็วที่สุด: ใช้ลิงก์เดียว

ในแชทของผู้ช่วย AI ให้เริ่มคำสั่งของคุณด้วยลิงก์ไปยังเอกสารทั้งหมด:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

หากผู้ช่วยไม่สามารถเปิดลิงก์ได้ ให้ดาวน์โหลดไฟล์แล้วแนบเข้าไปในแชทแทน

## ใน Cove: คำสั่งเดียวจบ

เปิดโปรเจกต์ของคุณใน Cove แล้วเรียกใช้คำสั่ง **Cove SDK: Add Instructions for AI to This Project** จากเมนู Help หรือ Command Palette (รายการคำสั่งทั้งหมดของ Cove ที่ค้นหาได้ กด ⇧⌘P บนคีย์บอร์ด) คำสั่งนี้จะเพิ่มส่วนของ Cove SDK ลงในไฟล์ `AGENTS.md` ของโปรเจกต์ และคัดลอก `cove-sdk` skill ไปไว้ที่ `.agents/skills/` และ `.claude/skills/` (เป็นการคัดลอก ไม่ใช่ลิงก์)

ไฟล์เหล่านี้จะซิงค์ไปกับโปรเจกต์ผ่าน iCloud Drive หรือ Git เครื่องมือ AI บนคอมพิวเตอร์ของคุณจึงหาไฟล์เจอ และสคริปต์ที่เขียนขึ้นก็จะรันใน Cove ได้

Cove AI ซึ่งเป็นแชทในตัวของ Cove ที่ใช้ API key ของคุณเอง รู้จัก SDK นี้อยู่แล้ว และสามารถค้นหาพารามิเตอร์ของเมธอดและตัวอย่างที่ถูกต้องได้ทันทีเมื่อต้องการ โดยไม่ต้องตั้งค่าอะไรเพิ่มเติม

นอกจากนี้ Cove ยังมีเอเจนต์โอเพนซอร์ส **Cline** แบบใช้ API key ของคุณเองอยู่ในแถบด้านข้าง เพียงรันคำสั่งด้านบนในโปรเจกต์ของคุณ Cline ก็จะอ่าน `AGENTS.md` และ `cove-sdk` skill ด้วยเช่นกัน

## ทำด้วยตัวเอง: ใช้ skill

skill คือโฟลเดอร์คำแนะนำที่เครื่องมือ AI จะเปิดอ่านเมื่องานนั้นจำเป็นต้องใช้ โดย Cove SDK skill จะมีคู่มือฉบับย่อ (`SKILL.md`) รายการเมธอดทั้งหมด (`INDEX.md`) และเอกสารอ้างอิงฉบับเต็ม (`references/`)

1. ดาวน์โหลด [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) แล้วแตกไฟล์ คุณจะได้โฟลเดอร์ชื่อ `cove-sdk`
2. นำโฟลเดอร์นั้นไปวางในตำแหน่งที่เครื่องมือของคุณใช้ค้นหา skill สำหรับ Claude Code: `.claude/skills/cove-sdk` ในโปรเจกต์ของคุณ หรือ `~/.claude/skills/cove-sdk` สำหรับทุกโปรเจกต์ สำหรับ Codex: `.agents/skills/cove-sdk` ในโปรเจกต์ของคุณ หรือ `~/.agents/skills/cove-sdk`
3. สั่งงานที่คุณต้องการ เช่น "a Cove script that reads the text in a photo" ตัวเครื่องมือจะเปิดอ่าน skill เองโดยอัตโนมัติเมื่องานนั้นเกี่ยวกับ Cove

สำหรับ Cursor, GitHub Copilot และเครื่องมืออื่นๆ ที่ไม่อ่าน skill ให้ใช้บันทึกย่อด้านล่างนี้แทน

## ใช้ได้กับทุกเครื่องมือ: บันทึกย่อ AGENTS.md

เครื่องมือ AI จำนวนมากจะอ่านไฟล์ชื่อ `AGENTS.md` ที่อยู่บนสุดของโปรเจกต์คุณ ให้คัดลอก [บันทึกย่อ Cove SDK](https://coveide.app/docs/skill/AGENTS.md) ลงไปในไฟล์นั้น เนื้อหากระชับและครบถ้วน ทั้งกฎสำหรับ Python, Node และเทอร์มินัล การจัดการข้อผิดพลาด สิทธิ์การเข้าถึง ไฟล์ และตำแหน่งที่ค้นหาเมธอดทั้งหมด

ข้อความเดียวกันนี้ใช้ได้กับ `CLAUDE.md` (Claude Code) และ `.github/copilot-instructions.md` (GitHub Copilot) ด้วย

## เคล็ดลับเพื่อผลลัพธ์ที่ดี

- ระบุให้ชัดว่าสคริปต์จะรันที่ไหน เช่น "สคริปต์สำหรับ Cove บน iPhone" ด้วย Python, Node หรือเทอร์มินัล
- สั่งให้จัดการกรณีผู้ใช้กดยกเลิก (`None` ใน Python, `null` ใน Node) และข้อผิดพลาดที่คุณแก้ไขได้ เช่น `permission-denied`
- รันสคริปต์ใหม่ครั้งแรกใน Cove ขณะที่เปิดแอปอยู่ เพื่อให้ iOS ขออนุญาตสิทธิ์ต่างๆ ได้
- หากชื่อเมธอดไม่มีอยู่จริง สคริปต์จะหยุดทำงานพร้อมข้อผิดพลาด ให้บอกผู้ช่วย AI ช่วยตรวจสอบชื่อใน `INDEX.md`

## ไฟล์ทั้งหมด

| ไฟล์ | คำอธิบาย |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | รายการหน้าเว็บและเอกสารของ Cove สำหรับเครื่องมือ AI |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | รายการเฉพาะหน้าเอกสารเท่านั้น |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | เอกสารทั้งหมดรวมอยู่ในไฟล์ Markdown เดียว |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | ตัว skill ในรูปแบบโฟลเดอร์สำหรับแตกไฟล์ |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | คู่มือของ skill พร้อม [INDEX.md](https://coveide.app/docs/skill/INDEX.md) และ `references/<namespace>.md` |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | บันทึกย่อสำหรับใส่ใน `AGENTS.md` ของโปรเจกต์ |

เอกสารทุกหน้าในชุดนี้ยังมีให้ในรูปแบบ Markdown ล้วนด้วย โดยใช้ที่อยู่เดิมแล้วเติม `.md` แทนเครื่องหมายทับตัวสุดท้าย เช่น [docs/getting-started.md](https://coveide.app/docs/getting-started.md) ส่วนหน้าเริ่มต้นคือ [docs/index.md](https://coveide.app/docs/index.md)
