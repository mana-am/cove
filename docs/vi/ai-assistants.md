# Dùng với trợ lý AI

Các trợ lý AI như ChatGPT, Claude, Codex, Cursor và GitHub Copilot có thể viết script Cove giúp bạn khi chúng biết về Cove SDK. Cove cung cấp sẵn những gì chúng cần: một skill, một ghi chú ngắn cho dự án của bạn và toàn bộ tài liệu trong một tệp.

## Cách nhanh nhất: một đường liên kết

Trong trợ lý chat, hãy bắt đầu yêu cầu bằng đường liên kết tới toàn bộ tài liệu:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Nếu trợ lý không mở được liên kết, bạn có thể tải tệp đó về và đính kèm vào đoạn chat.

## Trong Cove: một lệnh duy nhất

Mở dự án của bạn trong Cove và chạy **Cove SDK: Add Instructions for AI to This Project** từ menu Help hoặc Command Palette (danh sách có thể tìm kiếm của tất cả lệnh trong Cove; nhấn ⇧⌘P trên bàn phím). Lệnh này sẽ thêm một mục Cove SDK vào tệp `AGENTS.md` của dự án, đồng thời chép skill `cove-sdk` vào `.agents/skills/` và `.claude/skills/` (dưới dạng bản sao, không phải liên kết).

Các tệp này đồng bộ cùng dự án qua iCloud Drive hoặc Git, nên công cụ AI trên máy tính của bạn sẽ tìm thấy chúng, và các script do AI viết sẽ chạy được trong Cove.

Cove AI, tính năng chat tích hợp sẵn của Cove dùng API key của bạn, đã biết sẵn SDK và có thể tra cứu chính xác tham số phương thức cũng như ví dụ khi cần. Bạn không cần thiết lập gì thêm.

Cove cũng tích hợp sẵn bản dựng của agent mã nguồn mở **Cline** (dùng API key của riêng bạn) ở thanh bên. Hãy chạy lệnh trên trong dự án để Cline cũng đọc được `AGENTS.md` và skill `cove-sdk`.

## Làm thủ công: dùng skill

Skill là một thư mục chứa hướng dẫn để công cụ AI đọc khi tác vụ cần đến. Skill Cove SDK gồm một hướng dẫn ngắn (`SKILL.md`), danh sách mọi phương thức (`INDEX.md`) và tài liệu tham chiếu đầy đủ (`references/`).

1. Tải [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) về và giải nén. Bạn sẽ có một thư mục tên là `cove-sdk`.
2. Đặt thư mục đó vào nơi công cụ của bạn tìm skill. Với Claude Code: `.claude/skills/cove-sdk` trong dự án, hoặc `~/.claude/skills/cove-sdk` để dùng cho mọi dự án. Với Codex: `.agents/skills/cove-sdk` trong dự án, hoặc `~/.agents/skills/cove-sdk`.
3. Yêu cầu điều bạn muốn, chẳng hạn "a Cove script that reads the text in a photo". Công cụ sẽ tự mở skill khi tác vụ liên quan đến Cove.

Cursor, GitHub Copilot và các công cụ khác không đọc skill sẽ dùng ghi chú bên dưới.

## Mọi công cụ: ghi chú AGENTS.md

Nhiều công cụ AI đọc tệp có tên `AGENTS.md` ở thư mục gốc của dự án. Hãy chép [ghi chú Cove SDK](https://coveide.app/docs/skill/AGENTS.md) vào đó. Nội dung rất ngắn gọn: các quy tắc cho Python, Node và terminal, cách xử lý lỗi, quyền, tệp và nơi tra cứu mọi phương thức.

Nội dung tương tự cũng dùng được trong `CLAUDE.md` (Claude Code) và `.github/copilot-instructions.md` (GitHub Copilot).

## Mẹo để có kết quả tốt

- Nói rõ nơi script sẽ chạy: "a script for Cove on iPhone", bằng Python, Node hay trong terminal.
- Yêu cầu AI xử lý trường hợp hủy (`None` trong Python, `null` trong Node) và các lỗi bạn có thể khắc phục được, chẳng hạn `permission-denied`.
- Chạy thử script mới một lần trong Cove khi ứng dụng đang mở để iOS có thể hỏi cấp quyền.
- Nếu một tên không tồn tại, script sẽ dừng lại và báo lỗi. Hãy nhờ trợ lý kiểm tra lại tên đó trong `INDEX.md`.

## Danh sách các tệp

| Tệp | Mô tả |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Danh sách các trang web và tài liệu của Cove dành cho công cụ AI. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Danh sách chỉ gồm các trang tài liệu. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Toàn bộ tài liệu trong một tệp Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skill ở dạng thư mục nén để giải nén. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Hướng dẫn của skill, kèm [INDEX.md](https://coveide.app/docs/skill/INDEX.md) và `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Ghi chú để đưa vào tệp `AGENTS.md` của dự án. |

Mỗi trang trong bộ tài liệu này cũng có bản Markdown thuần tại chính địa chỉ của nó bằng cách thay dấu gạch chéo cuối cùng bằng `.md`, chẳng hạn [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Trang bắt đầu là [docs/index.md](https://coveide.app/docs/index.md).
