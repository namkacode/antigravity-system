---
name: session-handoff
description: "Chuyên gia quản lý bối cảnh phiên làm việc và bàn giao tri thức tự động (Multi-Session Context Handoff & Knowledge Continuity). Tự động ghi nhớ giải pháp kỹ thuật, bài học dự án vào kho tri thức trung tâm mà không cần người dùng thao tác thủ công."
risk: none
source: custom
date_added: "2026-11-07"
---

# MULTI-SESSION CONTEXT HANDOFF & KNOWLEDGE CONTINUITY (`session-handoff`)

> **Mục tiêu:** Đảm bảo liền mạch ngữ cảnh tuyệt đối khi người dùng mở phiên làm việc mới hoặc chuyển đổi giữa các dự án mà không tốn công sức copy/paste hay giải thích lại từ đầu.

---

## 1. HAI CHẾ ĐỘ VẬN HÀNH (DUAL MODES)

### Chế độ 1: Tự động ghi nhớ tri thức (Zero-Friction Knowledge Vault)
- Khi kết thúc bất kỳ tính năng hoặc sửa lỗi thành công trong một dự án:
  - Hệ thống tự động trích xuất bài học kỹ thuật (Ví dụ: cú pháp Next.js 16, bẫy lỗi Zod, giải pháp CORS, webhook ngân hàng).
  - Tự động ghi vào file tri thức vĩnh viễn: `d:\skill\knowledge-vault\MASTER_KNOWLEDGE_BASE.md`.
  - Mọi phiên làm việc tiếp theo ở bất cứ đâu đều tự động kế thừa tri thức này.

### Chế độ 2: Bàn giao bối cảnh nhanh sang phiên chat mới (Fast Context Prompt)
- Khi người dùng cần chuyển sang phiên chat mới để giảm tải độ dài cuộc trò chuyện, hệ thống tạo 1 bản tóm tắt siêu gọn (dưới 50 dòng) gồm:
  1. **Mục tiêu dự án:** Sản phẩm đang làm, công nghệ đang dùng.
  2. **Tiến độ hiện tại:** Các tính năng đã hoàn thành và đã kiểm chứng.
  3. **Việc cần làm tiếp theo (Immediate Next Steps):** File cụ thể, hàm cụ thể cần làm.
  4. **Lệnh khởi động nhanh:** Lệnh verify và test mã nguồn.

---

## 2. QUY CHUẨN ĐỊNH DẠNG BẢN BÀN GIAO NHANH

```markdown
# 📋 PROJECT SESSION HANDOFF: [TÊN DỰ ÁN]

- **Workspace Path:** `d:\skill\...`
- **Tech Stack:** Next.js 16 (App Router), TypeScript, Tailwind CSS, SQLite/Prisma.
- **Trạng thái:** Build pass 100%, 0 warning, 0 error.

### Việc đã hoàn thành:
1. Giao diện trang chủ và chi tiết sản phẩm.
2. Tích hợp module VietQR tạo mã thanh toán tự động.

### Việc cần làm tiếp theo ngay khi mở chat mới:
- Viết API route nhận Webhook ngân hàng tại `app/api/webhook/route.ts`.
- Chạy lệnh kiểm thử: `npm run build`
```
