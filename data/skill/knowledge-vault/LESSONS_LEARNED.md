# SỔ LỖI CẤM TÁI PHẠM & BÀI HỌC TỰ HỌC (LESSONS LEARNED LEDGER)

> **Cơ chế Harness chủ động chống phình token:**
> - Hook `SessionStart` (`d:\skill\harness\session_start.py`) tự động đọc `workspacePaths` để **chỉ nạp bài học đúng phạm vi dự án (`@scope`)** và giữ tổng dung lượng nạp nóng dưới **3.200 ký tự (~800 token)**.
> - Bài học đã có cảm biến code chặn (`@status: GRADUATED`) chỉ nạp 1 dòng lệnh Gate gọn, chi tiết lịch sử chuyển sang kho lạnh [LESSONS_ARCHIVE.md](file:///d:/skill/knowledge-vault/LESSONS_ARCHIVE.md) bằng `python d:\skill\harness\compact_lessons.py`.
> - Ghi bài mới: `python d:\skill\harness\record_lesson.py --scope <global|docx|dotnet|web|python> --title "..." --incident "..." --rule "..." --gate "..."`.

---

## 🔴 NHÓM 1: BÁO CÁO WORD & QUY CHUẨN ĐẠI HỌC HUIT (`@scope: docx`)

### [L-001] Cấm để lỗi kéo giãn khoảng trắng chữ khi căn đều (`Justify`)
- **@scope:** `docx`
- **@status:** `GRADUATED`
- **Sự cố cũ (phiên `ee325c2b`):** Đoạn văn căn đều hai bên (`w:jc w:val="both"`) bị kéo giãn khoảng trống do chứa `<w:br/>` (Shift+Enter) hoặc URL dài không bẻ dòng.
- **Luật cấm tái phạm:** Tuyệt đối không dùng `<w:br/>` trong đoạn `Justify`; mọi dòng chứa URL dài, đường dẫn, tài liệu tham khảo hoặc code phải căn trái (`left`).
- **Cảm biến chặn cơ học:** `python D:\skill\harness\check_docx_huit.py "<file.docx>"` (`JUSTIFY_STRETCH`).

### [L-002] Mục lục, Danh mục hình ảnh & Danh mục bảng biểu BẮT BUỘC tự động bấm `Ctrl+Click` nhảy trang
- **@scope:** `docx`
- **@status:** `GRADUATED`
- **Sự cố cũ (phiên `ee325c2b`):** Mục lục/danh mục dùng chữ tĩnh hoặc dấu chấm thủ công không nhảy trang được khi bấm `Ctrl+Click`.
- **Luật cấm tái phạm:** Bắt buộc dùng Word Field thật (`TOC`, `PAGEREF <bookmark> \h`) + `<w:hyperlink w:anchor=...>` và chạy Word COM `Fields.Update()` + `Repaginate()`. Cấm gõ chấm thủ công ` .  .  . `.
- **Cảm biến chặn cơ học:** `python D:\skill\harness\check_docx_huit.py "<file.docx>"` (`TOC_HYPERLINK`, `FAKE_DOT_LEADER`).

### [L-003] Tài liệu tham khảo BẮT BUỘC là nguồn trực tuyến truy cập được trên trình duyệt
- **@scope:** `docx`
- **@status:** `GRADUATED`
- **Sự cố cũ (phiên `ee325c2b`):** Ghi nhầm đường dẫn cục bộ trên máy (`C:\`, `D:\`, `file:///`) vào Tài liệu tham khảo.
- **Luật cấm tái phạm:** 100% link trong Tài liệu tham khảo phải là URL `https://` mở được trên trình duyệt hoặc sách/giáo trình xuất bản thật.
- **Cảm biến chặn cơ học:** `python D:\skill\harness\check_docx_huit.py "<file.docx>"` (`LOCAL_REF_LEAK`).

### [L-004] Kiểm tra khóa tệp Word trước khi báo đã cập nhật bản Desktop / ZIP
- **@scope:** `docx`
- **@status:** `ACTIVE`
- **Sự cố cũ (phiên `ee325c2b`):** File `.docx` đang mở trong Word nên bản build mới kẹt ở thư mục tạm chưa ghi đè được lên tệp chính.
- **Luật cấm tái phạm:** Luôn xác minh `LastWriteTime` + dung lượng tệp đích sau khi ghi đè và đồng bộ lại `.zip`; nếu bị khóa bởi `WINWORD.EXE`, báo rõ cho người dùng đóng Word trước.

### [L-008] Bảo mật danh tính Freelance tuyệt đối trên mẫu & tệp giao khách
- **@scope:** `docx`
- **@status:** `ACTIVE`
- **Sự cố cũ (`step 2100`):** Sót thông tin cá nhân mẫu trong `vietnam-student-thesis/SKILL.md` dù người dùng đi làm đồ án thuê.
- **Luật cấm tái phạm:** Tuyệt đối cấm lưu hay chèn tên thật, MSSV, lớp hay GVHD cá nhân của người dùng vào skill hay bài làm giao khách; chỉ lấy thông tin khách từ tin nhắn hoặc dùng placeholder `[MSSV] - [Họ tên] - [Lớp]`.

---

## 🟠 NHÓM 2: QUY TẮC TOÀN CỤC & MÔI TRƯỜNG WINDOWS (`@scope: global`)

### [L-005] Cấm đọc bản skill cũ trùng lặp trong `d:\skill\<tên-skill>\` (Split-Brain)
- **@scope:** `global`
- **@status:** `GRADUATED`
- **Sự cố cũ (phiên `ee325c2b`, step `549`):** AI đọc nhầm bản cũ `d:\skill\vietnam-student-thesis\SKILL.md` (6.9 KB) thay vì bản chuẩn trong `net-business-seo/modules/`.
- **Luật cấm tái phạm:** Nguồn chân lý DUY NHẤT của mọi skill nằm tại `C:\Users\test123\.gemini\config\skills\net-*\modules\<skill>\SKILL.md`.
- **Cảm biến chặn cơ học:** Hook `PreToolUse` (`D:\skill\harness\pre_tool_guard.py`) chặn `deny` tự động.

### [L-006] Quy chuẩn PowerShell Windows & UTF-8 không BOM
- **@scope:** `global`
- **@status:** `ACTIVE`
- **Sự cố cũ:** Dùng `python -c "... \"...\" ..."` hoặc `Get-Content` mặc định Windows-1252 gây mất biến `$var`, lỗi thoát chuỗi hoặc hỏng dấu tiếng Việt.
- **Luật cấm tái phạm:** Dùng file `.py` tạm (xóa ngay sau khi chạy theo Core Law 8) cho script nhiều dòng; luôn đọc/ghi UTF-8 không BOM và kiểm chứng lại bằng `read_file`.

### [L-007] Cấm đặt tiếng Việt có dấu bên trong công thức `$$ LaTeX / KaTeX $$`
- **@scope:** `global`
- **@status:** `ACTIVE`
- **Sự cố cũ (`step 686`):** Đặt chữ tiếng Việt có dấu trong khối `$$...$$` khiến giao diện chat vỡ chữ đỏ lỗi render KaTeX.
- **Luật cấm tái phạm:** Không bao giờ viết tiếng Việt có dấu trong khối `$...$` hoặc `$$...$$`; dùng Markdown/Unicode thường cho sơ đồ mũi tên chữ tiếng Việt, chỉ dùng LaTeX cho công thức toán thuần ASCII.

### [L-009] Cấm để lộ nguồn 'video/tên thư mục cục bộ' và sai style Caption ở Phụ lục báo cáo học thuật (2026-12-03)
- **@scope:** `docx`
- **@status:** `ACTIVE`
- **Sự cố cũ:** Báo cáo đồ án HUIT ghi 'trích xuất từ video thực nghiệm (76 giây)', 'code (1)/main.c', 'Thời điểm video' và đặt Bảng E.1/E.2 bằng chữ Bold đứng thay vì Italic 12pt đồng bộ style Caption của mẫu.
- **Luật cấm tái phạm:** Viết 100% theo ngôi sinh viên tự đo đạc thực nghiệm; tuyệt đối không nhắc 'trích xuất từ video', 'ghi hình N giây' hay tên thư mục Windows ('code (1)', 'mophong.pdsprj') trong báo cáo/đồ thị; đồng bộ 100% style tiêu đề bảng/hình Phụ lục theo đúng chuẩn mẫu trường.
- **Cảm biến chặn cơ học:** Quét regex cấm ('video', 'code (1)', 'ghi hình', '.pdsprj') trên toàn bộ text + tiêu đề ảnh biểu đồ trước khi bàn giao.

### [L-010] Bắt buộc xác minh trực tiếp sách giáo trình và test HTTP 200 cho mọi URL Tài liệu tham khảo (2026-12-03)
- **@scope:** `docx`
- **@status:** `ACTIVE`
- **Sự cố cũ:** Nhầm tên sách của Nguyễn Tăng Cường & Phan Quốc Thắng (8051 thay vì PIC), ghi lệch mã revision DS41291G với file PDF 41291d.pdf (DS41291D) và đưa link analog.com bị timeout.
- **Luật cấm tái phạm:** Trước khi chèn Tài liệu tham khảo vào báo cáo học thuật, BẮT BUỘC tra cứu xác nhận đúng tên tác giả/sách/năm xuất bản và chạy kiểm tra HTTP 200 (đúng Content-Type PDF/HTML + đúng mã phiên bản bên trong file) cho 100% URL.
- **Cảm biến chặn cơ học:** Kiểm tra search_web + urllib HTTP 200 + đọc trang 1 PDF cho toàn bộ danh mục trước khi bàn giao.

### [L-011] Xóa run <w:tab/> có dot leader trước khi điền chữ vào dòng biểu mẫu Word (2026-12-03)
- **@scope:** `docx`
- **@status:** `ACTIVE`
- **Sự cố cũ:** Điền tên GVHD vào dòng 'Giảng viên hướng dẫn: \t' bằng add_run() khiến chữ bị đẩy sang sát lề phải sau hàng dấu chấm (......... [Tên GVHD]).
- **Luật cấm tái phạm:** Khi điền nội dung vào dòng biểu mẫu (Phiếu giao nhiệm vụ, Nhận xét GVHD/GVPB) của mẫu Word có sẵn, BẮT BUỘC kiểm tra và xóa bỏ run chứa <w:tab/> dot-leader thừa trước khi chèn text để chữ nằm ngay sau dấu hai chấm.
- **Cảm biến chặn cơ học:** Kiểm tra XML paragraph có text sau <w:tab/> trong các style biểu mẫu ('Dong dien thong tin') và kiểm tra ảnh PDF trang biểu mẫu.
