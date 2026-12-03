---
name: agent-reach
description: "Đọc dữ liệu thời gian thực (chỉ đọc - read-only) từ toàn bộ Internet qua CLI chính chủ Agent Reach v1.6.1: YouTube (phụ đề/metadata), GitHub, Web (Exa/clean text), Reddit, LinkedIn, X/Twitter, Facebook, Instagram, Bilibili, V2EX, XiaoHongShu và TikTok — không tốn phí API."
risk: safe
source: "https://github.com/Panniantong/Agent-Reach"
metadata:
  homepage: "https://github.com/Panniantong/Agent-Reach"
  version: "1.6.1"
date_added: "2026-11-29"
---

# Agent Reach v1.6.1 — Unified Read-Only Internet Intelligence CLI

> **Chuẩn chính chủ:** `Panniantong/Agent-Reach` v1.6.1 (cài qua `uv` từ GitHub Releases tại `C:\Users\test123\.local\bin\agent-reach.exe`).  
> **⚠️ Cảnh báo bảo mật tuyệt đối:** Gói tên `agent-reach` trên PyPI **KHÔNG phải** dự án này — tuyệt đối không cài từ PyPI.

---

## 1. Quy tắc Đỏ (Red Lines — Bắt buộc tuân thủ)
1. **Chỉ đọc (100% Read-Only):** Tuyệt đối không đăng bài, bình luận, thả tim, nhắn tin hay thay đổi dữ liệu thay người dùng.
2. **Không tự đăng nhập hộ & Không đòi mật khẩu/cookie:** Khi kênh khóa yêu cầu xác thực (`NEED_LOGIN`), chỉ mở `agent-reach login <channel>` để **chính người dùng tự đăng nhập bằng tài khoản phụ** trong cửa sổ trình duyệt.
3. **Ưu tiên dữ liệu công khai trước:** Thử công cụ đọc công khai trước; chỉ dùng `agent-reach` để lấp khoảng trống (phụ đề YouTube, đọc repo/issues, Reddit, LinkedIn jobs...).
4. **Dừng ngay khi gặp tường chặn:** Nếu trả về `PLATFORM_BLOCKED`, `RATE_LIMITED`, `NEED_LOGIN` hoặc `BUSY` → dừng ngay, báo trung thực cho người dùng, không vòng lặp retry và không vượt CAPTCHA.
5. **Vệ sinh tệp tạm (CORE LAW 8):** Mọi script/file trích xuất tạm sinh ra phải được xóa ngay sau khi hoàn tất.

---

## 2. Bộ lệnh CLI chuẩn v1.6.1 (Xuất JSON chuẩn `schema_version: 1`)

```powershell
# Đọc nhanh tự động chọn kênh từ bất kỳ URL nào
agent-reach read "<URL>"

# Liệt kê toàn bộ kênh, hành động & tham số hợp lệ
agent-reach channels

# Gọi trực tiếp theo kênh & hành động
agent-reach youtube subtitle "<YOUTUBE_URL>"
agent-reach github read "https://github.com/<owner>/<repo>"
agent-reach web read "<URL>"
agent-reach web search "<từ khóa>"

# Quản trị kênh, đăng nhập phụ & kiểm tra sức khỏe
agent-reach doctor --text          # Kiểm tra trạng thái toàn bộ 14 kênh
agent-reach check <channel> --text # Kiểm thử thực tế 1 kênh
agent-reach add <channel>          # Bật kênh mở rộng (reddit, linkedin, twitter, facebook...)
agent-reach remove <channel>       # Tắt kênh không dùng
agent-reach login <channel>        # Mở cửa sổ cho người dùng tự đăng nhập tài khoản phụ
agent-reach logout <channel>       # Xóa phiên đăng nhập
agent-reach update                 # Nâng cấp chính chủ (chỉ chạy khi người dùng đồng ý)
```

---

## 3. Danh mục 14 kênh hỗ trợ

| Nhóm | Kênh (`channel`) | Hành động (`actions`) | Ghi chú xác thực |
| :--- | :--- | :--- | :--- |
| **Mặc định (Chạy ngay)** | `github`, `youtube`, `web`, `bilibili`, `v2ex` | `search`, `read`, `subtitle`, `transcribe`, `hot` | Không cần đăng nhập |
| **Mở rộng (`add`)** | `reddit`, `linkedin`, `xiaohongshu`, `boss`, `xueqiu`, `xiaoyuzhou` | `search`, `read`, `jobs`, `comments`, `transcribe` | `login` tài khoản phụ khi cần (hoặc Groq key cho `transcribe`) |
| **Thử nghiệm (`add`)** | `twitter`, `facebook`, `instagram` | `search`, `profile`, `tweets`, `thread`, `posts` | Cần `agent-reach login <channel>` bằng tài khoản phụ khi bị giới hạn |

*Mẹo nhanh cho Reddit & TikTok công khai:* Reddit hỗ trợ thêm đuôi `.json` vào URL bài viết công khai; TikTok có thể trích xuất metadata/audio hoặc dùng `yt-dlp` sẵn có trên máy.

---

## 4. Xử lý mã lỗi JSON (`ok: false`) & Tài liệu tham khảo sâu
- `NEED_SETUP` → Chạy `agent-reach add <channel>` (sau khi người dùng đồng ý).
- `NEED_LOGIN` → Giữ phần dữ liệu công khai đã có, hướng dẫn người dùng chạy `agent-reach login <channel>` bằng tài khoản phụ.
- `PLATFORM_BLOCKED` / `RATE_LIMITED` / `BUSY` → Dừng thử lại ngay và báo rõ cho người dùng.
- **Tài liệu chi tiết (Progressive Disclosure):**
  - Quản lý phiên & trình duyệt riêng: `references/sessions.md`
  - Giới hạn từng nền tảng: `references/capabilities.md`
  - Bảo trì, cập nhật & gỡ cài đặt: `references/maintenance.md`
