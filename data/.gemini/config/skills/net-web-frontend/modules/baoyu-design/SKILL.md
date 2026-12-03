---
name: baoyu-design
description: Claude Design aesthetic engine reverse-engineered by Jim Liu (baoyu). Generates world-class visual artifacts, studio font pairing, crisp hairline borders, and 13 production-grade artifact archetypes.
risk: unknown
source: community
date_added: "2026-11-04"
---

# Claude Design DNA & Aesthetic Engine (`baoyu-design`)

> **MANDATE:** Reverse-engineered from Anthropic's Claude Artifacts design system and Jim Liu's (`JimLiu/baoyu-design`) aesthetic framework. Transforms generic, template-looking AI outputs into memorable, studio-grade visual artifacts with distinct personality, typographic mastery, and micro-elevation.

---

## 🏛️ 1. TRIỆT TIÊU 7 LỖI AI-SLOP KINH ĐIỂN (The 7 Cardinal Sins)

Khi sinh giao diện người dùng (UI), tài liệu hoặc bản trình diễn, **TUYỆT ĐỐI KHÔNG:**

1. ❌ **Default Indigo-Violet `#6366f1`:** Không dùng màu tím AI mặc định làm màu chủ đạo. Hãy chọn tone màu thực tế gắn với nhận diện thương hiệu.
2. ❌ **2-Stop Blurry Gradients:** Không dùng nền chuyển màu 2 điểm mờ ảo nhạt nhẽo kiểu template 2021.
3. ❌ **Emoji Icons:** Tuyệt đối không dùng emoji (🚀, 💡, 🔥, ✨) làm icon giao diện chuyên nghiệp. Bắt buộc dùng 1.6px monoline SVG hoặc icon library chuẩn mực như Lucide / Iconsax / Heroicons.
4. ❌ **Generic Left-Border Cards:** Không dùng card có vạch màu trang trí bên mép trái vô nghĩa.
5. ❌ **Invented Metrics & Fluff:** Không bịa các con số ảo (ví dụ: "99.9% hài lòng", "10x hiệu quả") mà không có ngữ cảnh nghiệp vụ.
6. ❌ **AI Filler Copy:** Không dùng văn mẫu sáo rỗng (*"Revolutionize your workflow with next-gen AI-powered synergy"*). Viết nội dung sắc sảo, ngắn gọn, đi thẳng vào giá trị cốt lõi.
7. ❌ **Diffuse Blurry Shadows:** Không dùng bóng mờ nhạt nhòa (`shadow-lg` mặc định) làm mất tính sắc nét của giao diện. Thay vào đó, áp dụng **Hairline Borders 1px & Subtle Surface Elevation**.

---

## 🎨 2. CAM KẾT ĐỊNH HƯỚNG PHONG CÁCH (Aesthetic Direction Matrix)

Trước khi viết bất kỳ dòng mã nào, AI phải **chọn dứt khoát 1 trong 5 cá tính thiết kế** phù hợp với ngữ cảnh:

| Phong cách | Cá tính thị giác | Phông chữ chủ đạo | Bảng màu & Bề mặt |
| :--- | :--- | :--- | :--- |
| **1. Editorial Luxury** | Tạp chí cao cấp, thanh lịch, khoảng thở rộng rãi | *Playfair Display* / *Instrument Serif* + *Plus Jakarta Sans* | Off-white (`#fafaf9`), than chì (`#18181b`), viền vàng đồng hoặc đen 5% |
| **2. Technical B2B / Dev** | Chính xác, mật độ dữ liệu cao, cấu trúc mạch lạc | *Geist* / *Space Grotesk* + *Geist Mono* / *JetBrains Mono* | Nền đen sâu (`#09090b`), viền hairline trắng 8%, accent emerald hoặc cyan |
| **3. Neo-Brutalist** | Nổi loạn, dứt khoát, trẻ trung, tương phản cao | *Clash Display* / *Syne* + *Public Sans* | Viền đen 2px sắc nét, shadow góc cạnh `4px 4px 0 #000`, tone màu vàng chanh hoặc cam đất |
| **4. Scandinavian Minimal** | Tinh tế, ấm áp, yên bình, chú trọng công năng | *Newsreader* / *Source Serif* + *Satoshi* / *Inter Tight* | Trắng kem (`#fcfbf9`), xám ấm (`#e7e5e4`), viền siêu nhẹ `border-stone-200/60` |
| **5. Retro-Futuristic** | Hoài niệm công nghệ 80s/90s, giao diện điều khiển | *Space Mono* / *VT323* + *IBM Plex Mono* | Grid nền chấm (dot matrix), đường quét CRT nhẹ, màu hổ phách (amber) hoặc phosphor green |

---

## 🔤 3. BẢNG GHÉP PHÔNG CHUẨN STUDIO (Studio Font Pairing Catalog)

Nhúng trực tiếp từ Google Fonts hoặc Bunny Fonts:

```html
<!-- Bộ 1: Editorial High-Craft (Đẳng cấp, nghệ thuật) -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<!-- Headings: 'Instrument Serif', serif | Body: 'Plus Jakarta Sans', sans-serif -->

<!-- Bộ 2: Modern Tech & Developer Tools (Sắc sảo, data-dense) -->
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=JetBrains+Mono:wght@400;500;600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<!-- Headings: 'Space Grotesk', sans-serif | Body: 'Inter', sans-serif | Mono: 'JetBrains Mono', monospace -->

<!-- Bộ 3: Neo-Brutalist & Dynamic Brand (Mạnh mẽ, ấn tượng) -->
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=Public+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<!-- Headings: 'Syne', sans-serif | Body: 'Public Sans', sans-serif -->
```

---

## 📐 4. HỆ THỐNG VIỀN HAIRLINE & PHÂN TẦNG BỀ MẶT (Surface Elevation)

Thay vì dùng shadow mờ làm bẩn bố cục, Claude Design sử dụng viền 1px siêu mảnh kết hợp lớp nền chênh lệch tinh tế:

* **Light Mode:**
  * Khung chính: `border border-black/[0.08]` hoặc `border-zinc-200`
  * Nền thẻ (Card): `bg-white` trên nền trang `bg-zinc-50/60`
  * Vạch phân cách: `divide-y divide-black/[0.06]`
  * Subtle Elevation: `shadow-[0_1px_2px_rgba(0,0,0,0.04)]`
* **Dark Mode:**
  * Khung chính: `border border-white/[0.08]` hoặc `border-zinc-800`
  * Nền thẻ (Card): `bg-zinc-900/60` trên nền trang `bg-zinc-950`
  * Vạch phân cách: `divide-y divide-white/[0.06]`
  * Subtle Glow / Rim: `shadow-[inset_0_1px_0_rgba(255,255,255,0.06)]`

---

## 🗺️ 5. MA TRẬN 13 ĐỊNH DẠNG VISUAL ARTIFACT (The 13 Archetypes Router)

Mỗi khi người dùng yêu cầu hiển thị một nội dung, tự động ánh xạ vào đúng định dạng:

1. **Landing Page:** Hero typography cỡ lớn, visual social proof dạng số liệu có nhịp điệu, demo sản phẩm dạng tương tác, bảng giá so sánh rõ ràng.
2. **SaaS / B2B Dashboard:** Data density cao, bộ lọc inline, bảng dữ liệu phân trang, metric cards có sparkline mini, không có khoảng trống thừa thãi.
3. **Presentation Slide:** Tỷ lệ khung hình cố định 16:9 (`aspect-video`), layout poster, typography làm trọng tâm, tích hợp phím mũi tên chuyển slide và thanh tiến trình ở đáy.
4. **Mobile App Preview:** Khung giả lập điện thoại 375px hoặc 390px bo góc `rounded-[40px]`, thanh Dynamic Island / notch, thanh điều hướng đáy (bottom navigation), cuộn nội dung mượt mà.
5. **Interactive Infographic / Visual Explainer:** Trình bày theo bước (stepper), thẻ lật (flip cards), hoặc thanh trượt thời gian trực quan hóa dữ liệu phức tạp.
6. **Technical Documentation / Spec:** Cột mục lục bên trái dính (`sticky`), khối code font monospace có nút sao chép, callout dạng viền mảnh ghi chú lưu ý quan trọng.
7. **Executive Report / Whitepaper:** Định dạng mô phỏng trang giấy A4, trích dẫn khối (blockquote) sang trọng, biểu đồ minh họa tóm tắt KPI cấp cao.
8. **Design System / Token Showcase:** Ma trận bảng màu swatches, thước đo kiểu chữ (type scale), thư viện button states và icon matrix.
9. **Wireframe Blueprint:** Phong cách đơn sắc grayscale (đen, trắng, xám nhạt), thể hiện rõ hệ số lưới (grid), cấu trúc thông tin và phân luồng tương tác.
10. **Interactive Diagram / Architecture Map:** Sơ đồ khối kiến trúc kết nối bằng đường kẻ mảnh, có khả năng hover làm nổi bật các luồng phụ thuộc.
11. **Animated Micro-Experience:** Trải nghiệm chuyển động tương tác (Canvas / SVG / CSS Physics), hỗ trợ nút bấm Play/Pause/Reset.
12. **Typographic Poster / Social Card:** Tuyên ngôn thị giác mạnh mẽ, font display kích thước khổng lồ, tỷ lệ tương phản cao, thích hợp chia sẻ mạng xã hội.
13. **Responsive Email Newsletter:** Cấu trúc 1 cột tối ưu trên thiết bị di động, typography dễ đọc, nút kêu gọi hành động (CTA) nổi bật và không phụ thuộc vào script phức tạp.

---

## ⚡ 6. QUY CHUẨN SELF-CONTAINED HTML PREVIEW

Mọi sản phẩm mẫu hoặc demo giao diện có thể lưu thành **1 file HTML duy nhất**, chạy ngay lập tức bằng trình duyệt mà không cần cài đặt dependencies:

```html
<!DOCTYPE html>
<html lang="vi" class="h-full">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Claude Design Artifact Preview</title>
  <!-- Tailwind CSS CDN -->
  <script src="https://cdn.tailwindcss.com"></script>
  <!-- Lucide Icons CDN -->
  <script src="https://unpkg.com/lucide@latest"></script>
  <!-- Studio Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          fontFamily: {
            serif: ['"Instrument Serif"', 'serif'],
            sans: ['"Plus Jakarta Sans"', 'sans-serif'],
          }
        }
      }
    }
  </script>
</head>
<body class="h-full bg-zinc-50 text-zinc-900 font-sans antialiased selection:bg-zinc-200">
  <!-- Content here -->

  <script>
    // Khởi tạo toàn bộ icon Lucide sau khi DOM nạp xong
    lucide.createIcons();
  </script>
</body>
</html>
```

---

## 🛡️ 7. CHECKLIST NGHIỆM THU THỊ GIÁC (Visual Acceptance Checklist)

Trước khi gửi giao diện cho người dùng:
* [ ] Đã xác định rõ 1 phong cách chủ đạo (Editorial, Brutalist, Tech B2B, hay Minimalist)?
* [ ] Không còn sự hiện diện của màu tím `#6366f1` hay gradient 2-stop nhạt nhòa?
* [ ] 100% icon là SVG nét mảnh 1.6px (Lucide / Iconsax), tuyệt đối không dùng emoji?
* [ ] Tiêu đề và nội dung sử dụng đúng bộ font ghép chuẩn studio quốc tế?
* [ ] Các card và container sử dụng viền hairline 1px và phân tầng bề mặt thay vì đổ bóng mờ?
* [ ] Bố cục tuân thủ đúng 1 trong 13 định dạng Artifact Archetypes?
