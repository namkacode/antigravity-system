---
name: SPDD
description: "Spec-Driven Development (SPDD) workflow: 3-phase disciplined development cycle covering Research (Codebase cartography), Specification (Technical planning and validation), and Implementation (Surgical step-by-step execution)."
risk: none
source: community
date_added: "2026-11-20"
---

# SPEC-DRIVEN DEVELOPMENT (SPDD)

> **Phương pháp luận:** Phát triển phần mềm theo quy chuẩn 3 bước khép kín: Nghiên cứu mã nguồn hiện hữu -> Lập hồ sơ kỹ thuật (Spec/Plan) -> Triển khai mã nguồn chính xác từng bước.

---

## 3 GIAI ĐOẠN CỐT LÕI (3 PHASES)

1. **Giai đoạn 1: Khảo sát mã nguồn (Research - `1-research.md`)**
   - Đọc và lập bản đồ các thành phần hiện có trong codebase trước khi viết code.
   - Không tự ý phán xét hay đề xuất sửa đổi khi chưa nắm rõ luồng vận hành gốc.

2. **Giai đoạn 2: Lập đặc tả kỹ thuật (Specification / Planning - `2-spec.md`)**
   - Chuyển hóa yêu cầu thành kế hoạch thực thi từng bước (Atomic tasks).
   - Xác định rõ các quyết định kiến trúc, loại bỏ 100% các câu hỏi mở trước khi triển khai.

3. **Giai đoạn 3: Thực thi mã nguồn (Implementation - `3-implementation.md`)**
   - Triển khai chính xác theo bản đặc tả đã duyệt.
   - Dừng lại và báo cáo ngay nếu phát hiện xung đột mã nguồn hoặc điểm bất thường (Stop & Think).
