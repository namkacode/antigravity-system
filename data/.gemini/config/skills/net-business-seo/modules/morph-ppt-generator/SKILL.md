---
name: morph-ppt-generator
description: Tự động kích hoạt bất cứ khi nào người dùng yêu cầu tạo file PP, PowerPoint, Slide thuyết trình từ file Word, PDF hoặc nội dung báo cáo. Sử dụng kỹ thuật Morph Transition, Named Shapes (!!ShapeName), Hyperlinks nút bấm tương tác và Quy tắc bố cục lề an toàn chống đè chữ tuyệt đối (Safe-Zone Margin Clearance).
---

# Morph PPT Generator Skill 🚀🎬 (Phiên bản Nâng cấp 3.6 - Complete Master)

Skill này dùng để tự động tạo file PowerPoint (`.pptx`) từ nội dung báo cáo, tài liệu Word (`.docx`), PDF hoặc ý tưởng của người dùng với các hiệu ứng chuyển cảnh **Morph Transition** cao cấp (Zoom, Pan, Tab Morphing, Diagram Morph), nút bấm tương tác nhảy chương và **Quy tắc bố cục khoanh vùng an toàn lề chống đè chữ 100%**.

---

## ⛔ 1. QUY TẮC BẮT BUỘC: CHỐNG ĐÈ CHỨC & KHÓA LỀ AN TOÀN (Zero-Overlap Rules)

Để đảm bảo không bao giờ xảy ra lỗi sticker/nhãn dán đè dính lên chữ khi thiết kế và trình chiếu:

1. **Khung Giới Hạn Tiêu Đề Trung Tâm (Slide 1 & Slide 20)**:
   - Khung chữ tiêu đề chính (`MainTitle`) và thông tin phụ (`SubInfo`) ở trung tâm **tối đa `width = 8.5 inches`** (đặt tại `left = 1.846 inches`, kết thúc tại `10.346 inches`).
   - Cỡ chữ tiêu đề tối đa `Pt(32)` để tự động ngắt dòng cân đối.
2. **Khung Tiêu Đề Chi Tiết (Slide 2 đến Slide 19)**:
   - Khung chữ tiêu đề trang (`HeaderBox`) đặt tại `left = 1.4 inches`, **tối đa `width = 9.392 inches`** (kết thúc tại `10.792 inches`).
3. **Vị Trí Sticker / Badges An Toàn tuyệt đối (Far Corner Margins)**:
   - Sticker lề trái (`!!Sticker1`, `!!Sticker3`): Đặt tại `left = 0.4` đến `0.5 inches` (kết thúc tại `1.2 - 1.3 inches`).
   - Sticker lề phải (`!!Sticker2`, `!!Sticker4`): Đặt tại `left = 10.7` đến `11.0 inches` (kết thúc tại `11.8 inches`).
   - **Khoảng cách giữa Sticker và Chữ luôn cách xa tối thiểu `0.5 inches` (hơn 1.5 cm) trên mọi slide!**
4. **Quỹ Đạo Morph Của Sticker**:
   - Khi chuyển slide Morph, sticker lề trái giữ nguyên lề trái, sticker lề phải giữ nguyên lề phải. **Không bao giờ đặt quỹ đạo sticker trượt cắt ngang qua vùng chữ trung tâm**.

---

## 🎨 2. Phối Màu Tự Động Theo Chủ Đề (Topic-Aware Color Matching)

- **Chủ đề Mẹ & Bé / Gia Đình / Giáo Dục / Y Tế**:
  - Nền slide: **Pastel Pink Phấn Hồng (`RGB(255, 241, 245)`)**
  - Thẻ bài: **Trắng Tinh Khôi (`RGB(255, 255, 255)`)**
  - Tiêu đề: **Rose Magenta (`RGB(159, 18, 57)`)**
  - Accent: Hot Pink (`RGB(236, 72, 153)`), Amber Gold (`RGB(217, 119, 6)`), Soft Purple (`RGB(168, 85, 247)`).
  - Sticker phù hợp: 👶, 🍼, 🧸, 🤱, 🎀, 📦, 🛒, 💎, 🎈, 👑.

- **Chủ đề Doanh Nghiệp / Tài Chính / Báo Cáo Tuần**:
  - Nền slide: **Light Corporate Slate (`RGB(248, 250, 252)`)**
  - Thẻ bài: **Trắng Tinh Khôi (`RGB(255, 255, 255)`)**
  - Tiêu đề: **Deep Navy Blue (`RGB(30, 58, 138)`)**
  - Sticker phù hợp: 📈, 💼, 🏆, 📊, 🎯, 🤝.

- **Chủ đề Công Nghệ / AI / Phần Mềm / IT**:
  - Nền slide: **Cyberpunk Dark Slate (`RGB(15, 23, 42)`)**
  - Thẻ bài: **Dark Slate Card (`RGB(30, 41, 59)`)**
  - Tiêu đề: **Sky Blue (`RGB(56, 189, 248)`)**
  - Sticker phù hợp: 💻, ⚡, 🗄️, 🛡️, 🤖, 🚀, ⚙️.

---

## 🖱️ 3. Nút Bấm Chuyển Chương Tương Tác (Clickable Navigation Bar)

Tất cả các slide bài thuyết trình phải luôn được trang bị thanh 4 Nút điều hướng ở chân slide (`1. Khảo Sát`, `2. Phân Tích`, `3. Thiết Kế`, `4. Cài Đặt & Đánh Giá`):

```python
# Tự động gán Action Hyperlink trong python-pptx
tab_shape.click_action.target_slide = ch_targets[i+1]
```
Giúp người dùng khi trình chiếu (F5) có thể rê chuột và BẤM TRỰC TIẾP vào bất kỳ nút chương nào để nhảy ngay tới slide tương ứng.

---

## 🎬 4. Kỹ Thuật Morph Transition & Named Shapes (`!!ShapeName`)

1. **`!!Gateway` (Zoom In/Out Camera)**: Phóng to bao phủ toàn màn hình tạo hiệu ứng camera lao xuyên cổng.
2. **`!!Card1`, `!!Card2`, `!!Card3` (Pan Horizontal / Vertical)**: Trượt thẻ nội dung mượt mà.
3. **`!!Tab_1` .. `!!Tab_4` (Morph Thanh Điều Hướng Tab)**: Khối nút chương đổi màu và di chuyển viền mượt giữa các chương.
4. **`!!Sticker1` .. `!!Sticker4` (Morph Badge Biểu Tượng)**: Huy hiệu tròn pastel chứa sticker xoay góc và đổi icon khớp nội dung.

---

## 🔢 5. Đánh Số Trang Tự Động (Bắt Đầu Từ Slide 2 Trở Đi)

- Bỏ qua Slide 1 (Trang bìa / Title slide).
- Đánh số bắt đầu từ Slide 2 trở đi với vị trí góc trên lề phải hoặc góc dưới an toàn (không đè nội dung):

```python
total_slides = len(slides)
for idx in range(1, total_slides):  # Bắt đầu từ index 1 (Slide 2)
    s = slides[idx]
    page_badge = s.shapes.add_shape(5, Inches(11.2), Inches(0.4), Inches(0.8), Inches(0.35))
    page_badge.name = f"!!PageNum_{idx+1}"
    page_badge.fill.solid()
    page_badge.fill.fore_color.rgb = accent_pink
    
    p = page_badge.text_frame.paragraphs[0]
    p.text = f"{idx+1}/{total_slides}"  # Hiển thị dạng: 2/20, 3/20...
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER
```
