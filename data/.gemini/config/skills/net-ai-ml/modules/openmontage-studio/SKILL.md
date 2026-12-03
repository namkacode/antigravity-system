---
name: openmontage-studio
description: "Cầu nối điều phối studio sản xuất video tự động mã nguồn mở OpenMontage (12 quy trình: Explainer, Cinematic, Marketing sản phẩm, Clip Factory, Avatar, Lồng tiếng đa ngôn ngữ). Hỗ trợ chạy miễn phí 0 API key với kho stock mở + FFmpeg/Remotion, luôn dừng báo giá và hỏi duyệt trước khi render AI có phí."
risk: safe
source: "https://github.com/OpenMontageInc/OpenMontage"
metadata:
  homepage: "https://github.com/OpenMontageInc/OpenMontage"
  license: "AGPL-3.0"
date_added: "2026-11-29"
---

# OpenMontage — Agentic Video Production Studio Bridge (`openmontage-studio`)

> **Kiến trúc chuẩn (Zero-Bloat):** `OpenMontage` là một dự án ứng dụng Python/Remotion độc lập (700+ tệp). Module này giữ vai trò cầu nối siêu gọn trong mạng `net-ai-ml` — **không trộn 700+ tệp của repo vào thư mục `skills/`**.

---

## 1. Khi nào kích hoạt
- Khi người dùng yêu cầu dựng video hoàn chỉnh tự động: video marketing giới thiệu sản phẩm, Animated Explainer, phim ngắn Cinematic, cắt clip ngắn hàng loạt (*Clip Factory*), lồng tiếng đa ngôn ngữ (*Localise & Dub*), hoặc biến kịch bản từ bộ `yt-*` (`net-business-seo`) thành video thành phẩm.

---

## 2. Thiết lập Studio Độc Lập (Cài theo nhu cầu — On-Demand)
Yêu cầu môi trường: **Python 3.10+**, **Node.js 20+**, **FFmpeg** *(tất cả đã sẵn trên máy)*.

```powershell
# Clone thành dự án studio độc lập khi bắt đầu sản xuất video
git clone https://github.com/OpenMontageInc/OpenMontage.git D:\skill\projects\OpenMontage
cd D:\skill\projects\OpenMontage
# Đọc AGENT_GUIDE.md và PROJECT_CONTEXT.md trong repo trước khi chạy pipeline
```

---

## 3. 12 Quy trình sản xuất chính (Pipelines)
- **Miễn phí 0 API key (Stock + FFmpeg + Remotion):** *Documentary Montage*, *Clip Factory* (cắt clip hàng loạt), *Animated Explainer* (Remotion), lấy video/ảnh mở từ Pexels, Archive.org, NASA, Wikimedia, Unsplash.
- **Tạo cảnh AI nâng cao (Có phí API, ~$1.33 / phim 60s):** *Cinematic*, *Animation* (Kling/Veo qua fal.ai), *Avatar Spokesperson*, *Hybrid*, *Localise & Dub* (Chirp3-HD / ElevenLabs).

---

## 4. Quy tắc Kiểm soát Ngân sách & Phê duyệt (Bắt buộc)
1. **Dừng hỏi duyệt trước mọi bước tốn phí:** Luôn ước tính chi phí trước khi render AI (ngưỡng mặc định `$0.50`/hành động, trần tổng `$10`).
2. **Không tự render ngầm:** Khi chưa có khóa API trả phí, ưu tiên luồng dựng video hoàn toàn miễn phí bằng stock mở + FFmpeg + Remotion.
3. **Phối hợp đa mạng:** Dùng `net-business-seo/modules/yt-script` để viết & chấm điểm hook (`hookscore.py`) trước khi đưa kịch bản sang `OpenMontage` dựng phim.
4. **Giấy phép:** Lưu ý `OpenMontage` dùng giấy phép **GNU AGPLv3** nếu đóng gói làm dịch vụ SaaS thương mại.
