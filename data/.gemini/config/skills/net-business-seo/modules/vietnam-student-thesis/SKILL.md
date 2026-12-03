---
name: vietnam-student-thesis
description: Chuyên gia xây dựng, biên soạn, sửa lỗi và định dạng báo cáo học thuật, tiểu luận, báo cáo thực tập, đồ án và khóa luận tốt nghiệp theo quy chuẩn Đại học Việt Nam (HUIT, Bách Khoa, Kinh Tế, ĐHQG, SPKT, Hutech, FPT...). Hỗ trợ chế độ Freelance đa khách hàng, tự động bóc tách thông tin sinh viên/đề tài và bảo mật 100% danh tính người dùng.
---

# VIETNAMESE STUDENT ACADEMIC THESIS & REPORT ENGINE

> **NATURAL LANGUAGE TRIGGER CONTRACT (ZERO-KEYWORD & MULTI-CLIENT):**
> Kỹ năng này được **TỰ ĐỘNG KÍCH HOẠT** mà người dùng **KHÔNG CẦN GỌI TÊN SKILL**.
> Bất cứ khi nào người dùng yêu cầu:
> - *"Làm đồ án / tiểu luận / khóa luận cho khách đề tài..."*
> - *"Tạo báo cáo môn học cho bạn [Tên SV], mssv [MSSV], trường [Tên trường]..."*
> - *"Định dạng lại file Word này theo chuẩn nộp trường HUIT / Bách Khoa / Kinh Tế / SPKT..."*
> - *"Xuất file Word đồ án hoàn chỉnh rồi up lên Google Drive..."*
> - *"Sửa văn phong báo cáo học thuật, chống quét đạo văn Turnitin..."*
> 
> 🛡️ **NGUYÊN TẮC BẢO MẬT & ĐA KHÁCH HÀNG (MULTI-CLIENT PRIVACY):**
> - **TUYỆT ĐỐI KHÔNG lưu hay ghim cứng danh tính của người dùng** vào bài làm.
> - Tự động trích xuất thực thể khách hàng (Tên SV, MSSV, Lớp, GVHD, Trường) từ tin nhắn tự nhiên.
> - Nếu người dùng chưa cung cấp đủ thông tin khách, tự động điền placeholder chuẩn hóa `[Họ và tên sinh viên]`, `[Mã số sinh viên]`, `[Lớp]` để tiện bàn giao.

---

## 🏛️ 1. QUY CHUẨN ĐỊNH DẠNG HỌC THUẬT ĐẠI HỌC VIỆT NAM

Tất cả văn bản được tạo hoặc chỉnh sửa bắt buộc tuân theo bảng quy chuẩn sau:

| Thuộc tính định dạng | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy (Page Size)** | `A4` (210 x 297 mm) |
| **Kiểu chữ (Font)** | `Times New Roman` (Bảng mã Unicode) |
| **Canh lề (Margins)** | **Trái:** `3.0 cm` (chừa chỗ đóng gáy), **Phải:** `2.0 cm`, **Trên:** `2.0 cm`, **Dưới:** `2.0 cm` |
| **Cỡ chữ nội dung** | `13 pt` (hoặc `14 pt` tùy trường; mặc định chọn `13 pt`) |
| **Căn lề đoạn văn** | Căn đều hai bên (`Justify`) |
| **Dãn dòng (Line Spacing)** | `1.3 lines` đến `1.5 lines` |
| **Dãn đoạn (Spacing)** | `Spacing Before: 0 pt`, `Spacing After: 6 pt` |
| **Thụt đầu dòng** | `1.27 cm` (0.5 inch) |
| **Tiêu đề Chương** | `15 - 16 pt`, In hoa, **Đậm**, Căn giữa |
| **Tiêu đề Mục (1.1, 1.2)** | `13.5 - 14 pt`, **Đậm**, Căn trái |
| **Tiêu đề Tiểu mục (1.1.1)** | `13 pt`, **Đậm** hoặc *Đậm Nghiêng*, Căn trái |
| **Tiêu đề Bảng** | `12 pt`, **Đậm**, Nằm **phía trên** bảng, Căn giữa |
| **Chú thích Hình ảnh** | `12 pt`, *Nghiêng*, Nằm **phía dưới** hình ảnh, Căn giữa |
| **Đánh số trang** | **Phần đầu (Bìa, Cam đoan, Mục lục):** La Mã thường (`i, ii, iii...`), không đánh số bìa.<br>**Phần thân (Chương 1 trở đi):** Số Ả Rập (`1, 2, 3...`) căn giữa hoặc góc phải chân trang. |

---

### 🏛️ QUY CHUẨN ĐẶC THÙ TRƯỜNG ĐẠI HỌC CÔNG THƯƠNG TP.HCM (HUIT)

Khi người dùng làm đồ án, khóa luận, báo cáo thực tập hoặc nghiên cứu thuộc **Trường Đại học Công Thương TP.HCM (HUIT)**, hệ thống **BẮT BUỘC** áp dụng bộ quy chuẩn bất biến sau:

1. **Cấu trúc 2 Trang Bìa (Cover 1 & Cover 2):**
   - **Bìa chính (Cover 1 - Bìa cứng ngoài):**
     - Khung viền đơn/đôi trang trọng bao quanh toàn trang (`<w:pgBorders w:display="firstPage">`), tuyệt đối không dùng viền đoạn văn (`pBdr`) hay khung text box (`framePr`) gây lệch lề.
     - Dòng 1: `BỘ CÔNG THƯƠNG` (In hoa, 13pt, Đậm).
     - Dòng 2: `TRƯỜNG ĐẠI HỌC CÔNG THƯƠNG TP. HỒ CHÍ MINH` (hoặc `TP. HCM`) (In hoa, 14pt, Đậm).
     - Dòng 3: `KHOA CÔNG NGHỆ THÔNG TIN` (hoặc tên Khoa tương ứng) (In hoa, 13pt, Đậm).
     - Dòng hoa văn phân cách: `------`.
     - Logo HUIT hình tròn chuẩn (Circular Emblem Only): Bắt buộc chỉ sử dụng **Logo hình tròn HUIT** (tỷ lệ 1:1, rộng ~ 3.0 - 3.5 cm), nhúng trực tiếp dưới dạng hình ảnh cục bộ (`<w:drawing>`). Tuyệt đối không dùng banner hình chữ nhật dài kèm chữ bên phải, và tuyệt đối không dùng link ảnh online `INCLUDEPICTURE` để tránh cảnh báo bảo mật Word Security Notice.
     - Loại báo cáo: `ĐỒ ÁN CHUYÊN NGÀNH` (hoặc `KHÓA LUẬN TỐT NGHIỆP` / `BÁO CÁO THỰC TẬP`) (In hoa, 16pt, Đậm).
     - Tên học phần: `HỌC PHẦN: KIỂM THỬ PHẦN MỀM` (In hoa, 14pt, Đậm).
     - Tên đề tài: `TÊN ĐỀ TÀI IN HOA` (16 - 18pt, Đậm, căn giữa trang).
     - Chuyên ngành: `Ngành: Công nghệ thông tin` (Căn giữa, 13pt, Đậm).
     - Thông tin giảng viên & sinh viên:
       - `GIẢNG VIÊN HƯỚNG DẪN:` căn lề trái thụt dòng, tên GVHD (placeholder mẫu: `[Học vị]. [Họ và tên giảng viên]`).
       - `SINH VIÊN THỰC HIỆN:` Danh sách sinh viên căn chỉnh thụt dòng rõ ràng: `[MSSV] - [Họ và tên sinh viên] - [Lớp]` (TUYỆT ĐỐI chỉ lấy từ thông tin khách hàng hoặc dùng placeholder ẩn danh, không lưu danh tính cá nhân người dùng).
     - Địa danh & thời gian: `TP. HỒ CHÍ MINH, tháng ___ năm 202X` (Căn giữa ở đáy trang bìa).
   - **Bìa phụ / Bìa lót (Cover 2):**
     - Nội dung hoàn toàn tương đồng với Bìa 1 nhưng **KHÔNG CÓ KHUNG VIỀN TRANG** (Không viền để in trên giấy trắng lót).
     - Không chèn bảng điểm hay bảng phân công vào bìa lót (bảng điểm và phân công nằm ở các trang nội dung bên trong).

2. **Quy tắc Phân vùng (Section Break) & Đánh số trang HUIT:**
   - **Section 1 (Bìa 1 & Bìa 2):** Giữa Bìa 1 và Bìa 2 dùng ngắt trang thường (`<w:br w:type="page"/>`). Sau Bìa 2 là Section Break Next Page (`<w:type w:val="nextPage"/>`). **Tuyệt đối không đánh số trang** ở Section 1.
   - **Section 2 (Từ Lời cảm ơn / Mục lục đến hết):** Footer đánh số trang động `{ PAGE }`, căn giữa, Times New Roman 11pt, màu đen (`#000000`), bắt đầu từ trang 1.

3. **Canh lề & Khổ trang chuẩn nộp trường HUIT:**
   - Khổ giấy: A4 (210 x 297 mm).
   - Lề: **Trái: 3.0 cm** (đóng gáy), **Phải: 2.0 cm**, **Trên: 2.0 cm**, **Dưới: 2.0 cm**.
   - Chiều rộng vùng in khả dụng: `16.0 cm` (6.3 inches). Mọi bảng biểu và hình ảnh không được vượt quá 16.0 cm.

4. **Đồng bộ Màu sắc Học thuật (Academic Solid Black #000000):**
   - 100% tiêu đề chương, tiêu đề mục, ghi chú, nội dung đoạn văn, nội dung ô bảng phải là **Màu đen học thuật (`#000000`)**. Tuyệt đối không dùng chữ màu xanh navy (`#003366`), xám (`#808080`) hay đỏ (`#C00000`).
   - Riêng chữ trên hàng tiêu đề bảng (Table Header) giữ màu trắng (`#FFFFFF`) nếu nền bảng có màu xanh đậm (`#1F4E79`) để tương phản rõ ràng.

5. **Cơ chế Tab Stop chính quy & Khử triệt để lỗi gạch xanh:**
   - Mục lục, Danh mục bảng biểu, Danh mục hình ảnh bắt buộc dùng **Right-aligned Tab Stop tại 16.0 cm (6.3 inches)** với dấu chấm tự động (`WD_TAB_LEADER.DOTS`). Nghiêm cấm gõ chấm khoảng trắng thủ công (` .  .  . `) vì Word sẽ báo lỗi ngữ pháp gạch chân xanh *"Only one space between words"*.
   - **Đồng bộ số trang thực tế tại tất cả mục lục:** Bắt buộc đồng bộ số trang chính xác cho toàn bộ Mục lục, Danh mục hình ảnh và Danh mục bảng biểu bằng cách tính toán số trang dàn trang thực tế của Section thân bài nhúng vào `<w:t>` và dùng Word COM `wdoc.Repaginate()` + ánh xạ bookmark `bm.Range.Information(1)` để gán kết quả cho từng `PAGEREF`, tuyệt đối không để xảy ra lỗi dồn toàn bộ số trang về số 6.
   - Gắn thẻ `<w:noProof/>` cho toàn bộ các text run và bật `<w:hideGrammarErrors/>`, `<w:hideSpellingErrors/>` trong `settings.xml` để loại bỏ 100% gạch sóng xanh/đỏ.

6. **Bảng biểu chuẩn đồ án HUIT:**
   - Bắt buộc có `<w:tblHeader/>` (lặp lại tiêu đề khi sang trang) và `<w:cantSplit/>` (chống gãy hàng).
   - Chiều rộng cố định nằm gọn trong `16.0 cm` (6.3 inches).

7. **Cấu trúc Chương cuối và Kết luận chuẩn HUIT:**
   - **Chương Khó khăn, Giải pháp & Kết luận:** Bắt buộc có đầy đủ 4 phần rõ ràng:
     - Khó khăn gặp phải trong quá trình thiết lập và kiểm định.
     - Các giải pháp kỹ thuật đã áp dụng thành công.
     - **Kết luận đồ án:** Tổng kết kết quả đạt được (số liệu cụ thể), các mặt hạn chế còn tồn đọng, và hướng phát triển/mở rộng trong tương lai.
     - **Bài học kinh nghiệm và Biên bản nghiệm thu** có danh sách và chữ ký của tất cả thành viên nhóm.

---

## 📚 2. CẤU TRÚC CHUẨN CỦA MỘT BÀI BÁO CÁO / KHÓA LUẬN HOÀN CHỈNH

Một bài báo cáo hoàn chỉnh được sinh ra phải có đầy đủ 4 phần kết cấu logic:

```
[PHẦN 1: THỦ TỤC & BÌA]
├── Trang bìa chính (Có khung viền đôi trang trọng, Logo trường, Tên đề tài, GVHD, SVTH)
├── Trang phụ bìa
├── Lời cam đoan
├── Lời cảm ơn
├── Tóm tắt đề tài (Abstract tiếng Việt & tiếng Anh)
├── Mục lục tự động (TOC)
├── Danh mục chữ viết tắt
└── Danh mục bảng biểu & hình vẽ

[PHẦN 2: NỘI DUNG CHÍNH (3 - 5 CHƯƠNG)]
├── MỞ ĐẦU (Tính cấp thiết, Mục tiêu, Đối tượng & Phạm vi, Phương pháp nghiên cứu)
├── CHƯƠNG 1: Cơ sở lý thuyết / Tổng quan nghiên cứu
├── CHƯƠNG 2: Phân tích thực trạng / Thiết kế hệ thống
├── CHƯƠNG 3: Giải pháp đề xuất / Kết quả thực nghiệm & Thử nghiệm
└── KẾT LUẬN & KIẾN NGHỊ

[PHẦN 3: TÀI LIỆU THAM KHẢO & PHỤ LỤC]
├── Tài liệu tham khảo (Chuẩn APA 7th hoặc IEEE)
└── Phụ lục (Code mẫu, bảng hỏi khảo sát, tài liệu liên quan)
```

---

## 🛡️ 3. PHƯƠNG PHÁP KHỬ VĂN PHONG AI & CHỐNG QUÉT TURNITIN / DOIT

Để bảo vệ sinh viên khỏi các công cụ kiểm tra AI (GPTZero, Turnitin AI detector), bài viết phải tuân thủ nghiêm ngặt **Quy tắc Hành văn Người thật**:

1. **Nghiêm cấm 10 "từ khóa AI" sáo rỗng:**
   - ❌ *"Nhìn chung", "Tóm lại", "Đóng vai trò then chốt/vô cùng quan trọng", "Trong bối cảnh bùng nổ hiện nay", "Không thể phủ nhận rằng", "Bức tranh toàn cảnh", "Một cách toàn diện", "Như chúng ta đã biết"*.
   - ✅ **Thay bằng:** Dẫn chứng số liệu cụ thể, số phần trăm, trích dẫn văn bản pháp lý hoặc đưa ra phân tích logic nhân - quả.
2. **Lồng ghép bối cảnh và số liệu thực tại Việt Nam:**
   - Đưa vào số liệu từ **Tổng cục Thống kê (GSO)**, **Bộ Thông tin & Truyền thông**, các báo cáo ngành từ VECOM, Dragon Capital, SSI Research.
   - Trích dẫn Nghị định, Thông tư, Luật pháp hiện hành (nếu là khối Kinh tế/Luật).
3. **Cấu trúc câu đa dạng (Varying Sentence Cadence):**
   - Kết hợp đan xen câu ngắn dứt khoát nêu luận điểm với câu dài giải thích cơ chế, tránh tình trạng câu nào cũng có cấu trúc "Chủ ngữ + là + vị ngữ" giống hệt nhau.

---

## 📖 4. QUY CHUẨN TRÍCH DẪN TÀI LIỆU THAM KHẢO & VĂN BẢN PHÁP LUẬT (APA 7th & IEEE)

### Chuẩn APA 7th (Khối Kinh tế, Xã hội, Y Dược):
* **Trích dẫn bài báo / sách trong bài:** `(Nguyễn Văn A, 2023)` hoặc `(Smith & Jones, 2022)`.
* **Trích dẫn Văn bản Pháp luật Việt Nam (Luật, Nghị định, Thông tư):**
  - *Trong bài (In-text):* `(Quốc hội, 2020)` hoặc `(Chính phủ, 2020, Điều 8)` hoặc `(Bộ GD&ĐT, 2021)`.
  - *Danh mục cuối bài (Hanging indent 1.27cm, in nghiêng trích yếu):*
    - **Nghị định:** Chính phủ. (2020). *Nghị định số 30/2020/NĐ-CP ngày 05 tháng 3 năm 2020 của Chính phủ về công tác văn thư*. https://thuvienphapluat.vn/...
    - **Luật:** Quốc hội. (2020). *Luật số 59/2020/QH14 ngày 17 tháng 6 năm 2020 của Quốc hội về Doanh nghiệp*. https://thuvienphapluat.vn/...
    - **Thông tư:** Bộ Giáo dục và Đào tạo. (2021). *Thông tư số 01/2021/TT-BGDĐT ngày 20 tháng 1 năm 2021...*

### Chuẩn IEEE (Khối Công nghệ Thông tin, Điện tử, Kỹ thuật):
* **Trích dẫn trong bài:** `[1]`, `[2, 3]`.
* **Danh mục cuối bài:** Đánh số tăng dần theo thứ tự xuất hiện trong bài viết.

---

## ⚖️ 5. NGƯỠNG ĐẠO VĂN & LIÊM CHÍNH HỌC THUẬT (TURNITIN / DOIT / COOPY)

Hệ thống được lập trình để kiểm soát tỷ lệ tương đồng (Similarity Index) luôn nằm dưới ngưỡng an toàn tuyệt đối của các trường:
* **ĐH Bách Khoa Hà Nội (HUST):** Khối Kỹ thuật - Công nghệ tối đa **20%**, các khối khác tối đa **30%** (hệ thống Turnitin & Coopy).
* **ĐH Kinh tế Quốc dân (NEU):** Quyết định 1786/QĐ-ĐHKTQD, trần tối đa **25%** toàn bài.
* **ĐH FPT / Greenwich / Swinburne:** Trần thông thường **20% - 25%** (Đồ án CNTT tối đa 40%).
* **Cấu hình chuẩn lọc bài:** Tự động định dạng để khi giảng viên bật bộ lọc `Exclude bibliography` (loại trừ tài liệu tham khảo) và `Exclude quotes` (loại trừ trích dẫn trong ngoặc kép), tỷ lệ tương đồng của sinh viên luôn đạt mức tối ưu (< 10% - 15%).


---

## 🛠️ 5. CÔNG CỤ TỰ ĐỘNG HÓA SẴN CÓ TRONG SKILL

Skill này tích hợp sẵn bộ tài nguyên và 2 script Python tự động hóa:

### 1. Tài nguyên Logo chuẩn HUIT:
* Tệp logo: `resources/huit_logo_circle.png` (Hình tròn tỷ lệ 1:1 chuẩn nhận diện thương hiệu HUIT, nền trong suốt, độ phân giải 1200x1200 sắc nét).

### 2. Tạo file đồ án chuẩn HUIT 1-Click:
```powershell
python "C:\Users\test123\.gemini\config\skills\net-business-seo\modules\vietnam-student-thesis\scripts\generate_thesis.py" --huit "Bao_Cao_Do_An_HUIT.docx"
```
*Tự động sinh ra file Word chuẩn 100% quy định Trường ĐH Công Thương TP.HCM: Bìa 1 có khung viền đôi và nhúng logo tròn HUIT, Bìa 2 không khung viền, đánh số trang Ả Rập bắt đầu từ trang 1, 100% màu đen học thuật, vùng in 16.0cm, tiêu đề bảng nền xanh HUIT #04549F.*

### 3. Tạo file báo cáo đại học chuẩn tổng quát:
```powershell
python "C:\Users\test123\.gemini\config\skills\net-business-seo\modules\vietnam-student-thesis\scripts\generate_thesis.py" "Bao_Cao_Tot_Nghiep.docx"
```

### 4. Chuẩn hóa định dạng file Word bất kỳ:
```powershell
python "C:\Users\test123\.gemini\config\skills\net-business-seo\modules\vietnam-student-thesis\scripts\format_docx.py" "Bai_Lam_Sinh_Vien.docx" "Bai_Lam_Da_Chuan_Hoa.docx"
```
*Tự động quét toàn bộ file, nắn lại font Times New Roman, canh lề 3-2-2-2 cm, dãn dòng 1.3 line, thụt dòng 1.27cm và căn chỉnh lại bảng biểu.*

---

## 🏛️ 6. BỘ 9 KỶ LUẬT SẮT KHI SOẠN THẢO VĂN BẢN WORD BẰNG PYTHON-DOCX (ĐÃ KHẮC CỐT GHI TÂM)

Để đảm bảo tài liệu tốt nghiệp đạt tiêu chuẩn cao nhất của Hội đồng chấm thi Đại học Việt Nam, AI bắt buộc phải tuân thủ nghiêm ngặt 9 kỷ luật bất biến sau:

1. **Chống lỗi dãn cách chữ Word (`Justification Spacing Bug`):** Tuyệt đối không dùng ký tự xuống dòng `\n` trong các đoạn văn căn đều (`WD_ALIGN_PARAGRAPH.JUSTIFY`). Mọi danh sách, bước quy trình hay gạch đầu dòng bắt buộc phải là các đoạn văn `<w:p>` độc lập để dòng cuối căn trái tự nhiên. Đối với các đoạn văn có chứa danh từ riêng/code/tên class dài (như `LostCardDialog`, `BasePricingStrategy`): phải điều chỉnh nhịp điệu câu văn để các dòng trước khi ngắt luôn đạt $\ge 72-84$ ký tự, triệt tiêu hoàn toàn hiện tượng dãn chữ, đồng thời cấu hình `<w:compat><w:doNotExpandShiftReturn/></w:compat>` và gán `w:cs="Times New Roman"` kèm `<w:noProof/>` cho từng run để Word không tự phân mảnh ký tự tiếng Việt.
2. **Chuẩn Cây điều hướng Headings (`Ctrl + F` Navigation Pane):**
   - Tiêu đề Chương (`CHƯƠNG X`) bắt buộc dùng `style="Heading 1"`, gán thẻ `<w:outlineLvl w:val="0"/>`, căn giữa, 16pt Bold `#000000`, kèm Bookmark `_Toc_...`.
   - Mục con cấp 2 (`X.X.`) bắt buộc dùng `style="Heading 2"`, gán thẻ `<w:outlineLvl w:val="1"/>`, căn trái, 14pt Bold `#000000`, kèm Bookmark.
   - Mục con cấp 3 (`X.X.X.`) bắt buộc dùng `style="Heading 3"`, gán thẻ `<w:outlineLvl w:val="2"/>`, căn trái, 13pt Bold Italic `#000000`, kèm Bookmark.
   - **Tuyệt đối cấm** dùng đoạn văn thường (`Normal`) để tạo tiêu đề vì sẽ làm trống trơn thanh điều hướng Navigation Pane (`Ctrl + F`) của Word.
3. **Mục lục, Danh mục hình ảnh & Danh mục bảng biểu 100% Tự Động (`Dynamic PAGEREF`):**
   - Nghiêm cấm dùng văn bản tĩnh nối số trang cứng. Bắt buộc dùng thẻ `<w:hyperlink w:anchor="...">` bao bọc tiêu đề và mã trường OpenXML: `<w:instrText xml:space="preserve"> PAGEREF {bookmark} \h </w:instrText>`, tab stop `16.0cm` (`9395 dxa`) có `leader="dot"`.
   - Tiêu đề mục lục và chú thích hình/bảng phải được lọc qua `html.escape()` trước khi inject vào XML (tránh lỗi crash cú pháp XML do ký tự `&`, `<`, `>`).
   - Mọi chú thích hình (`Hình X.X:`) và bảng (`Bảng X.X:`) trong bài bắt buộc gán Style `Caption`, Heading Level 4 (`<w:outlineLvl w:val="4"/>`), và Bookmark (`_RefFigure_...`, `_RefTable_...`).
   - Bắt buộc kích hoạt Word COM (`wdoc.Fields.Update()`) để tự động tính toán lại số trang thực tế của toàn bộ tài liệu trước khi bàn giao.
4. **Khử triệt để gạch chân xanh ngữ pháp và đỏ chính tả của Word (`Proofing Suppression`):**
   - Mọi Run và Style chính (`Normal`, `Heading 1/2/3`, `Caption`, `TOC 1/2/3`) bắt buộc nhúng thẻ `<w:noProof/>`.
   - Thiết lập cấp tài liệu tại `settings.xml`: `<w:doNotCheckSpelling/>`, `<w:doNotCheckGrammar/>`, `<w:proofState w:spelling="clean" w:grammar="clean"/>`.
5. **Kiểm soát chiều cao trang Phiếu nhận xét & Chữ ký chống tràn trang:** Tối ưu hóa đệm trước/sau (`spacing`) của các tiêu chí và bảng điểm (font 10.5-11.5pt), không chèn quá 2 dòng trống trước hàng chấm tên GVHD để toàn bộ phiếu nhận xét và chữ ký nằm trọn vẹn trong 1 trang duy nhất, tuyệt đối không để rớt hàng chấm sang trang sau làm sinh trang trắng thừa.
6. **Quy chuẩn All Borders bảng biểu:** Mọi bảng dữ liệu nội dung trong bài (bảng điểm, phân công, công nghệ, test case) bắt buộc phải bật đủ 6 đường kẻ All Borders (`top`, `bottom`, `left`, `right`, `insideH`, `insideV` = `single`), rộng tối đa 16.0cm, kèm `<w:tblHeader/>` lặp tiêu đề và `<w:cantSplit/>` chống rách dòng ngang trang.
7. **Giải phóng File Lock an toàn trên Windows:** Luôn kiểm tra và đóng tiến trình `WINWORD` hoặc bọc Word COM trong khối `try...finally: word.Quit()` để tránh lỗi xung đột khóa file `PermissionError [Errno 13]`.
8. **Logic Domain & FSM giao nhận:** Phân định địa bàn tính cước phải dùng Regex có ranh giới từ `\b` (tránh bắt nhầm Hà Nội vào nội thành TP.HCM); FSM đơn hàng phải hỗ trợ hoàn trả từ đơn đã giao (`DELIVERED -> RETURNED`); sắp xếp thống kê doanh thu theo đối tượng thời gian thực `datetime.date`.
9. **100% Màu Đen Học Thuật (#000000) Tuyệt Đối:** Toàn bộ chữ trong bài (bao gồm tiêu đề Chương `Heading 1`, Mục con `Heading 2/3`, Thân bài `Normal`, Bảng biểu, Chú thích hình/bảng `Caption`, Footer số trang, Mục lục và tất cả liên kết `Hyperlink` / `FollowedHyperlink`) bắt buộc phải là màu đen thuần `#000000`. Tuyệt đối không dùng màu xanh dương `#0000FF` hay gạch chân cho Hyperlink/TOC.
10. **Chống trang trắng do ngắt trang (Zero Blank Pages & PageBreakBefore):** Tuyệt đối không dùng doc.add_page_break() đứng trước các tiêu đề Heading 1 (vì nếu bảng biểu hay hình ảnh phía trước vừa khít cuối trang, paragraph ngắt trang độc lập sẽ bị tràn sang trang sau thành 1 dòng rỗng rồi lại ngắt tiếp, tạo ra một trang hoàn toàn trắng xóa). Bắt buộc gán trực tiếp thuộc tính h.paragraph_format.page_break_before = True vào chính đoạn văn Heading 1.
11. **Sơ đồ khối & Hình vẽ không tràn viền (Diagram Box Fit & Dynamic Step-Y):** Mọi sơ đồ dữ liệu, kiến trúc (ERD, Class Diagram, State Machine) sinh bằng matplotlib hoặc code bắt buộc phải tính toán chiều cao và bước nhảy dòng động step_y = avail_height / n_items, tự động mở rộng kích thước hộp w, h tương ứng số lượng thuộc tính để triệt tiêu 100% lỗi chữ tràn ra ngoài viền hộp hoặc đè lên các đường liên kết/mũi tên.
12. **Tài liệu tham khảo trực tuyến thật (Zero Local-Path Leaks):** 100% liên kết trong phần Tài liệu tham khảo phải là nguồn web công khai truy cập được trên trình duyệt (`https://...`) hoặc sách/giáo trình xuất bản thật. Tuyệt đối cấm đưa đường dẫn ổ đĩa (`C:\`, `D:\`, `file:///`, `localhost`) hay tên file cục bộ trên máy vào Tài liệu tham khảo. Mọi dòng chứa URL dài phải căn trái (`LEFT`), tuyệt đối không ép căn đều (`JUSTIFY`).
13. **Cổng Kiểm Toán Harness Bắt Buộc trước khi bàn giao (`check_docx_huit.py`):** Sau khi tạo/cập nhật file `.docx` và xác minh đã ghi đè thật lên tệp đích (so sánh `LastWriteTime` + kích thước, không để kẹt bản tạm vì Word đang mở), BẮT BUỘC chạy lệnh cảm biến kiểm toán:
    ```powershell
    python "D:\skill\harness\check_docx_huit.py" "<duong_dan_file.docx>"
    ```
    Chỉ được thông báo hoàn thành khi cảm biến trả về **EXIT 0 (`ALL CRITICAL GATES PASSED`)**.
