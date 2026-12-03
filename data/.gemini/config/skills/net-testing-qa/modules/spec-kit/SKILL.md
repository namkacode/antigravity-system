---
name: spec-kit
description: "Official GitHub Spec Kit framework for Spec-Driven Development (SDD). Orchestrates the 5-phase lifecycle: Constitution, Specify, Plan, Tasks, Implement, and Converge. Eliminates AI drift and hallucinations."
risk: safe
source: "https://github.com/github/spec-kit"
date_added: "2026-11-04"
---

# GitHub Spec Kit: Spec-Driven Development (SDD) Engine

> **MANDATE:** Based on GitHub's official `github/spec-kit` framework. Replaces aimless "vibe coding" with rigorous, human-reviewed specifications that drive every phase of implementation and verification.

---

## 🏛️ 1. TRIẾT LÝ PHÁT TRIỂN HƯỚNG ĐẶC TẢ (Spec-Driven Development - SDD)

Trong quy trình truyền thống hoặc vibe coding thông thường, con người thường prompt AI viết code ngay lập tức, dẫn đến:
* AI tự suy diễn yêu cầu, tự thêm code thừa hoặc chọn sai thư viện.
* Code trôi dạt (Architecture Drift), không nhất quán với quy chuẩn chung.
* Khó kiểm thử và khó chuyển giao cho thành viên khác.

**Quy chuẩn GitHub Spec Kit giải quyết triệt để vấn đề này:**
$$\text{Specification (Đặc tả)} \longrightarrow \text{Plan (Kế hoạch)} \longrightarrow \text{Tasks (Phân việc)} \longrightarrow \text{Code (Triển khai)} \longrightarrow \text{Converge (Hội tụ)}$$

> **NGUYÊN TẮC VÀNG:** *"Chưa rõ Đặc tả thì chưa gõ Code — Code xong phải Đối soát Hội tụ với Đặc tả."*

---

## 🔄 2. QUY TRÌNH 5 GIAI ĐOẠN CHUẨN MỰC (The 5-Phase Lifecycle)

Thư mục lưu trữ chuẩn mực của dự án là `.specify/`:
```text
.specify/
├── memory/
│   └── constitution.md        <-- Hiến pháp & quy tắc bất biến của dự án
└── specs/
    └── <feature-name>/
        ├── spec.md            <-- Giai đoạn 1: Đặc tả nghiệp vụ & User Stories
        ├── plan.md            <-- Giai đoạn 2: Thiết kế kỹ thuật & Kiến trúc
        ├── tasks.md           <-- Giai đoạn 3: Danh sách đầu việc bẻ nhỏ
        └── converge.md        <-- Giai đoạn 4: Báo cáo đối soát & nghiệm thu
```

---

### GIAI ĐOẠN 1: CONSTITUTION (Hiến pháp Dự án)
Lưu tại `.specify/memory/constitution.md` (hoặc kế thừa trực tiếp từ `GEMINI.md`):
* Xác định công nghệ bắt buộc, phong cách lập trình, quy chuẩn đặt tên.
* Ranh giới bảo mật, chính sách kiểm thử và các lệnh cấm tuyệt đối.

### GIAI ĐOẠN 2: SPECIFY (`spec.md`)
Tập trung 100% vào **Cái gì (WHAT)** và **Vì sao (WHY)**, tuyệt đối không bàn về code hay framework:
1. **User Scenarios:** Người dùng làm gì và mong đợi nhận được gì?
2. **Acceptance Criteria (Gherkin):**
   * *Given* (Trong điều kiện)
   * *When* (Khi thực hiện hành động)
   * *Then* (Kết quả bắt buộc xảy ra)
3. **Edge Cases & Out of Scope:** Liệt kê rõ các trường hợp biên và những gì **KHÔNG** làm trong tính năng này.

### GIAI ĐOẠN 3: PLAN (`plan.md`)
Chuyển hóa `spec.md` thành **Bản vẽ kỹ thuật chi tiết (HOW)**:
1. **Data Models / Schema:** Cấu trúc bảng SQL, Document DB, hoặc kiểu dữ liệu TypeScript/C#.
2. **API Contracts:** Endpoint URL, Method, Request Body, Response Schema, Error Codes.
3. **Architecture & Diagram:** Sơ đồ luồng (Sequence Diagram) hoặc Component Flow.
4. **Research & Dependencies:** Các thư viện cần dùng, đánh giá rủi ro khóa file hoặc tương thích.

### GIAI ĐOẠN 4: TASKS (`tasks.md`)
Bẻ nhỏ `plan.md` thành các tác vụ độc lập, nguyên tử (Atomic Tasks):
* Mỗi task có checklist rõ ràng `[ ]`.
* Phân định rõ thứ tự: Task nền móng (Schema/Migration) $\to$ Core Logic $\to$ API Endpoint $\to$ Giao diện UI $\to$ Unit Tests.
* Xác định rõ điều kiện hoàn thành (Definition of Done) của từng task.

### GIAI ĐOẠN 5: IMPLEMENT & CONVERGE (`converge.md`)
Thực thi code và chạy đối soát:
1. **Implement:** Tuân thủ chu trình TDD (Red $\to$ Green $\to$ Refactor) theo từng task.
2. **Converge Gate (Hội tụ Đặc tả):**
   * [ ] 100% Acceptance Criteria trong `spec.md` đã có code và test chứng minh?
   * [ ] 0% Code thừa ngoài phạm vi (Zero-bloat, Zero-drift)?
   * [ ] 100% Quality Gates đạt chuẩn (Build Gate 0 errors + Test Gate 0 failed)?

---

## ⚡ 3. NGUYÊN TẮC THÍCH ỨNG DỰ ÁN (Adaptive Execution)

Tuân thủ **CORE LAW 8 (Dual-Speed Execution)** và **CORE LAW 14 (Adaptive Clean Architecture)**:

| Loại công việc | Áp dụng quy chuẩn Spec Kit | Phương thức thực hiện |
| :--- | :--- | :--- |
| **Tính năng mới / Dự án lớn** | **Bắt buộc 100%** | Khởi tạo đầy đủ thư mục `.specify/specs/<feature-name>/` với `spec.md`, `plan.md`, `tasks.md`. |
| **Refactor kiến trúc quan trọng** | **Bắt buộc** | Lập `plan.md` và `tasks.md` đối soát rủi ro trước khi can thiệp code. |
| **Sửa lỗi khẩn cấp (Hotfix 1-5 dòng)** | **Làn Nhanh (Fast Lane)** | Áp dụng nhanh 3-Data Triad của CORE LAW 1, sửa trực tiếp, test ngay và báo cáo, không cần sinh cả thư mục `.specify`. |

---

## 🛠️ 4. TƯƠNG THÍCH LỆNH CLI (Specify CLI Integration)

Khi dự án có cài đặt CLI chính thức từ GitHub:
```powershell
# Cài đặt qua uv tool
uv tool install specify-cli --from git+https://github.com/github/spec-kit.git

# Khởi tạo dự án
specify init my-app --ai gemini
```

> **Ghi chú môi trường:** Nếu môi trường chưa cài đặt `specify-cli`, AI sẽ **tự động đóng vai trò là Specify Engine**, tự khởi tạo cấu trúc thư mục `.specify/` và soạn thảo các file Markdown chuẩn mực mà không phụ thuộc vào bất kỳ công cụ bên thứ ba nào!
