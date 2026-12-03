# Antigravity System v2026 (13 Mạng Kỹ Năng / 1.424 Skill + Self-Learning Harness)

Kho lưu trữ hệ thống **Antigravity AI Agent** phiên bản sạch (không chứa token đăng nhập, lịch sử chat hay mã nguồn dự án cá nhân), hỗ trợ **cài đặt 1-Click trên máy Windows mới** và **đồng bộ nhanh từ máy hiện tại**.

---

## Cấu trúc kho lưu trữ

```text
antigravity-system/
├── CAI_DAT_MAY_MOI.bat        # Bộ cài đặt 1-Click cho máy mới (khớp 100% cấu trúc data/)
├── sync-and-push.ps1          # Đồng bộ thay đổi mới nhất từ máy hiện tại lên GitHub
└── data/
    ├── .gemini/               # Hiến pháp GEMINI.md, settings.json, hooks.json, mcp_config.json & 13 mạng net-*
    ├── .agents/skills/        # Kỹ năng mở rộng (agent-reach, reverse-engineer-anything)
    └── skill/                 # Self-Learning Harness, Knowledge Vault, scripts tiện ích, CLAUDE.md
```

---

## Cài đặt trên máy mới (2 bước)

1. Clone kho lưu trữ về máy:
   ```powershell
   git clone https://github.com/namkacode/antigravity-system.git
   ```
2. Mở thư mục `antigravity-system` và bấm đúp **`CAI_DAT_MAY_MOI.bat`**.
   - Tự động kiểm tra/cài Antigravity, Git, Python 3.12, Node.js LTS, `uv` (nếu máy chưa có).
   - Sao lưu cấu hình `.gemini` cũ (nếu có) trước khi đồng bộ 13 mạng kỹ năng + Hiến pháp + Hooks.
   - Khôi phục `harness/` và `knowledge-vault/` vào `D:\skill` (hoặc `%USERPROFILE%\Antigravity_Skill` nếu máy không có ổ `D:`).
   - Tự động cập nhật đường dẫn theo tên người dùng Windows và ổ đĩa của máy mới.
   - Nếu cần thêm 2 skill phụ trong `data\.agents\skills`, copy thư mục `data\.agents\skills` vào `%USERPROFILE%\.agents\skills`.

---

## Cập nhật từ máy hiện tại lên GitHub

Mỗi khi thêm/sửa skill, bài học (`LESSONS_LEARNED.md`) hoặc Hiến pháp (`GEMINI.md`), chỉ cần chạy:

```powershell
powershell -ExecutionPolicy Bypass -File "D:\skill\antigravity-system\sync-and-push.ps1" -Message "Cap nhat he thong"
```

Script sẽ tự động gom bản sạch mới nhất (loại bỏ `node_modules`, `__pycache__`, `.git` lồng nhau, `.env`, token), commit và đẩy lên nhánh `main`.
