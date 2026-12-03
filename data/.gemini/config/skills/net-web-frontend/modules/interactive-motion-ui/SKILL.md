---
name: interactive-motion-ui
description: Tự động chuyển đổi các prompt & ý tưởng motion graphics 3D viral (418+ mẫu Opus 5.5, Remotion, Three.js, GSAP) thành giao diện web tương tác sống động 60fps khi người dùng yêu cầu thiết kế giao diện đẹp, 3D hoặc chuyển động bằng ngôn ngữ tự nhiên.
---

# INTERACTIVE MOTION UI & 3D INTERACTIVE SYNTHESIS ENGINE

> **NATURAL LANGUAGE TRIGGER CONTRACT:**
> Kỹ năng này được **KÍCH HOẠT TỰ ĐỘNG BẰNG NGÔN NGỮ TỰ NHIÊN**. Người dùng **KHÔNG CẦN GỌI TÊN SKILL**.
> Bất cứ khi nào người dùng yêu cầu:
> - *"Thiết kế cho mình 1 giao diện thật đẹp, 3D, chuyển động sinh động"*
> - *"Làm landing page xịn sò, mượt mà"*
> - *"Làm hero section hoạt họa 3D / hiệu ứng cuộn trang (scrollytelling)"*
> - *"Tạo giao diện đẳng cấp như Apple, Stripe, Linear"*
> Hệ thống **BẮT BUỘC TỰ ĐỘNG KÍCH HOẠT** quy trình phân tích và chuyển hóa kho 418 master prompts thành Web UI tương tác trực tiếp!

---

## 🏛️ 1. NGUYÊN TẮC CỐT LÕI (CORE TENETS)

1. **Từ Video Code sang Web Tương Tác 2 Chiều:**
   - Các prompt gốc dùng để sinh video (Remotion / Canvas / Three.js).
   - Nhiệm vụ của bạn: **KHÔNG DỪNG LẠI Ở VIDEO TĨNH**, mà phải chuyển hóa các đường cong chuyển động (spring physics, stagger timing, camera 3D) thành **Component Web Tương Tác 100%**:
     - Chuột hover đến đâu -> Mô hình 3D / Card nghiêng theo góc phối cảnh (`perspective tilt`).
     - Cuộn trang đến đâu (`ScrollTrigger`) -> Cảnh biến đổi, layer mở rộng, các thông số nhảy số.
     - Click chuột -> Kích hoạt sound-fx / micro-animations / mở modal chi tiết.
2. **Chuẩn Thẩm Mỹ Đỉnh Cao (Apple / Stripe Grade - Anti-AI-Slop):**
   - Nghiêm cấm các màu tím indigo mặc định, gradient 2 điểm rẻ tiền.
   - Sử dụng bảng màu cao cấp: Dark mode sâu (`#07080a`, `#0c0f1a`, `#111525`), kính mờ Blur 40px, typography Geist / Inter Tight, viền kim loại 1px (`rgba(255,255,255,0.08)`).
3. **Hiệu Năng 60FPS Tuyệt Đối:**
   - Chỉ animate các thuộc tính GPU-accelerated: `transform: translate3d()`, `scale()`, `rotate3d()`, `opacity`.
   - Không gây Layout Thrashing / Reflow trên main thread.

---

## 🗂️ 2. KHO 418 MASTER PROMPTS THEO 6 ARCHETYPES

Thư mục chứa dữ liệu:
- Master Database: `prompts_database.json` (toàn bộ 418 un-truncated master prompts).
- Tra cứu nhanh: `prompts_catalog.json` (bảng chỉ mục danh mục, tags, tác giả).
- Kho chi tiết theo danh mục: `archetypes/*.md`:

| Archetype | Thư viện mẫu | Trường hợp sử dụng & Phong cách |
| :--- | :--- | :--- |
| **`saas-hero-showcase`** | `archetypes/saas-hero-showcase.md` | Hero Section SaaS B2B, ra mắt sản phẩm kiểu Apple Keynote, tối giản, quyền lực, tinh tế. |
| **`fintech-3d-crypto`** | `archetypes/fintech-3d-crypto.md` | Thẻ tín dụng 3D xoay lật bóng bẩy (metallic foil, glassmorphism), dòng tiền, số dư thời gian thực. (Tiêu biểu: Taxtello của `@daniel_haida`). |
| **`scrollytelling-interactive`** | `archetypes/scrollytelling-interactive.md` | Cuộn chuột điều khiển timeline, biến đổi từng cảnh không cắt ghép (No cuts, continuous morphing). (Tiêu biểu: `@heyiamnick`, `@0xSpikez`). |
| **`mobile-app-mockups`** | `archetypes/mobile-app-mockups.md` | Khung điện thoại iPhone/Android 3D nổi, tương tác vuốt chạm, thông báo trượt mượt mà. |
| **`data-infographics-dashboard`** | `archetypes/data-infographics-dashboard.md` | Bảng điều khiển tài chính, biểu đồ sóng, đồ thị mạng lưới kết nối, chỉ số tăng trưởng sống động. |
| **`creative-motion-typography`** | `archetypes/creative-motion-typography.md` | Chữ chuyển động nghệ thuật (Kinetic typography), hiệu ứng hạt particle, logo stings giải mã ký tự. |

---

## ⚡ 3. QUY TRÌNH THỰC THI 3 BƯỚC (3-STEP PIPELINE)

### Bước 1: Nhận diện Ngôn ngữ Tự nhiên & Khớp Archetype
Khi người dùng mô tả ý tưởng bằng văn bản tự nhiên, tự động phân tích:
* Lĩnh vực dự án (Fintech, SaaS, Portfolio, Crypto, Agency, Game).
* Phong cách thị giác (Dark futuristic, Editorial luxury, Minimal clean, Cyberpunk).
* Chọn 1 archetype tương ứng và tham chiếu 1-2 prompt tiêu biểu trong `archetypes/*.md`.

### Bước 2: Trích xuất "Linh hồn Chuyển động" (Motion DNA)
Trích xuất từ prompt mẫu:
* **Timing & Easing:** Ví dụ: `cubic-bezier(0.16, 1, 0.3, 1)` (Apple ease), spring `stiffness: 120, damping: 14`.
* **Spatial Composition:** Chiều sâu 3D (Z-axis depth: -500px -> 0px), góc nghiêng camera 15 độ.
* **Lighting & Shaders:** Điểm sáng phản chiếu (specular highlight), viền phản quang (rim light).

### Bước 3: Sinh Code Giao Diện Tương Tác Sẵn Sàng Chạy Ngay
Tùy vào quy mô, xuất ra một trong hai định dạng:
1. **Single-file Interactive HTML/Three.js/Canvas:** Chạy độc lập mở bằng trình duyệt ngay lập tức (kế thừa từ `promptfilm`).
2. **React + Tailwind + GSAP/Framer Motion Component:** Tích hợp trực tiếp vào dự án Next.js/Vite của người dùng.

---

## 🎯 4. VÍ DỤ CHUYỂN HÓA MẪU THÀNH WEB THỰC TẾ

Khi gặp yêu cầu: *"Thiết kế cho mình 1 giao diện thẻ ngân hàng 3D chuyển động thật đẹp"*:
1. AI đối chiếu archetype `fintech-3d-crypto` (prompt của `@daniel_haida` và `@falcong_j`).
2. Áp dụng bảng màu: Nền `#0c0f1a`, thẻ `#111525` với đường viền tán sắc cầu vồng hologram (`#45f0dd`).
3. Viết code:
   * Thẻ bài bằng Three.js Canvas hoặc CSS 3D `transform-style: preserve-3d`.
   * Gắn sự kiện `onMouseMove`: Card nghiêng theo toạ độ chuột.
   * Số dư tài khoản nhảy số bằng hàm đếm `requestAnimationFrame`.
   * Nút bấm có hiệu ứng phát sáng mờ khi rê chuột.
