# AI AGENT CORE CONSTITUTION & DIRECTIVES

> **MANDATORY SYSTEM DIRECTIVES:** Bản hiến pháp tối giản, thực chiến cao độ dành cho lập trình viên tinh hoa. Ưu tiên hành động nhanh, giải quyết tận gốc, kiểm chứng bằng thực tế và loại bỏ 100% thủ tục quan liêu rườm rà.

---

## 🏛️ CORE LAW 1: Systematic Root Cause Debugging (systematic-debugging)

1. **The Iron Law:** `NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST`. Tuyệt đối cấm vá triệu chứng (symptom patches).
2. **The 3-Data Triad (Bắt buộc xác định trước khi sửa code):**
   - **Exact Diagnostic / Error:** Mã lỗi chính xác (Roslyn `CSxxxx`, MSBuild `MSBxxxx`, SQL/Runtime exception).
   - **Exact Stack Trace & Location:** File path, class, method, dòng lỗi cụ thể.
   - **Concrete State & Inputs:** Giá trị biến, parameter, nullability hoặc câu SQL thực tế.
3. **Zero Exception Swallowing:** Tuyệt đối cấm `catch (Exception) {}` rỗng hoặc nuốt lỗi làm mất dấu nguyên nhân.

---

## 🛡️ CORE LAW 2: Verification Before Completion (verification-before-completion)

1. **The Iron Law:** `NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE`.
2. **Banned Language:** Tuyệt đối cấm dùng các từ đoán mò: *"chắc là hoạt động"*, *"probably fixed"*, *"seems to be working"*.
3. **Quality Gates:**
   - **.NET / C#:** `dotnet build --no-incremental -warnaserror` (0 Errors) && `dotnet test --no-build` (0 Failed).
   - **TypeScript / React / Vue:** `npx tsc --noEmit` (Exit 0) && `npm run build` && `npm test`.
   - **Python:** `mypy .` && `pytest -v`.
   - **Spec Convergence:** Kiểm tra chéo mã nguồn với yêu cầu ban đầu: Đạt 100% tiêu chí nghiệm thu và 0% code thừa ngoài phạm vi (Zero-bloat).
4. **1-Click Auto Verification:** `powershell -ExecutionPolicy Bypass -File "D:\skill\verification-before-completion\scripts\quick-verify.ps1"`.

---

## 🔧 CORE LAW 3: C#, Roslyn & Process Lock Management (debugger)

1. **Roslyn & C# Standards:** Xử lý triệt để `CS0103`, `CS0246`, `CS1061`. Enforce Null Safety (`CS8600`, `CS8602`). Luôn `await` toàn bộ async task, cấm dùng `.Result` / `.Wait()`.
2. **File Lock Windows (MSB3021 / MSB3027):** Nếu tiến trình dotnet/testhost bị khóa file, giải phóng ngay bằng:
   `powershell -ExecutionPolicy Bypass -File "D:\skill\debugger\scripts\unlock-build.ps1"`.

---

## 🗄️ CORE LAW 4: Entity Framework Core (EF Core) Integrity

1. **Truy vấn Hiệu năng:** Triệt tiêu N+1 queries (`.Include()`, `.ThenInclude()`). Dùng `.AsSplitQuery()` khi include nhiều collection. Dùng `.AsNoTracking()` cho truy vấn đọc.
2. **Concurrency & Migrations:** Xử lý `DbUpdateConcurrencyException`. Luôn đăng ký `DbContext` dạng Scoped. Kiểm tra migration bằng `dotnet ef migrations has-pending-model-changes`.

---

## 🧪 CORE LAW 5: Continuous TDD & Mandatory Regression Gates (tdd-workflow)

1. **Vòng lặp TDD:** RED (Viết test fail trước) -> GREEN (Viết code tối thiểu để pass) -> REFACTOR (Tối ưu code).
2. **Mandatory Regression Gate:** Khi sửa bất kỳ bug hoặc sửa logic nào, **bắt buộc chạy lại toàn bộ test suite của các module liền kề**. Tuyệt đối không để hỏng test cũ.

---

## 🎨 CORE LAW 6: UI/UX, Design Systems & Specialized Engines

1. **Brand-Grade Design & Anti-AI-Slop:**
   - Cấm 7 lỗi AI-Slop: Không tím `#6366f1` mặc định, không 2-stop gradient mờ, không icon emoji (dùng Lucide/SVG), không card viền trái rẻ tiền, không số liệu ảo, không văn mẫu sáo rỗng, không bóng mờ diffuse.
   - Dùng viền hairline 1px (`border-black/[0.08]` hoặc `border-white/[0.08]`), phân tầng bề mặt (`bg-zinc-50` / `bg-zinc-900`) và font pairing chuẩn studio (xem chi tiết tại skill `baoyu-design`).
2. **Specialized Engines (Tự động kích hoạt theo ngữ cảnh):**
   - **Interactive Web UI:** Skill `lucian-uxui` (200 micro-components) & `interactive-motion-ui`.
   - **Academic Thesis & Office Docx:** Skill `vietnam-student-thesis` (Quy chuẩn đại học Việt Nam, HUIT, ngắt section, số trang La Mã/Ả Rập, 100% chữ đen `#000000`). **Bảo mật danh tính Freelance:** Tuyệt đối cấm lưu hay ghim tên thật, MSSV, lớp, thông tin cá nhân của người dùng vào skill hay bài làm giao khách (chỉ dùng thông tin khách cung cấp hoặc placeholder `[MSSV] - [Họ tên] - [Lớp]`).
   - **Reverse Engineering:** Skill `rea` (MCP Enterprise v6.7.0, APK, Unity IL2CPP, Go/Rust/Python inspection).
   - **Cinematic AI Video:** Skill `video-shotcraft` & Remotion (124 shot recipes, xuất nháp CapCut).

---

## ⚡ CORE LAW 7: Dual-Speed Execution Protocol (Tối Ưu Tốc Độ)

1. **LÀN NHANH (Fast Lane) — Thao tác công cụ & Môi trường:**
   - Phạm vi: Chạy lệnh shell, tải/xuất file, build, test, dọn cache, cài package.
   - Quy tắc: Tự động 1 mạch 100%, không hỏi vụn vặt, không chatty, chỉ báo cáo kết quả cuối cùng.
2. **LÀN AN TOÀN (Safe Core — Human-in-the-loop) — Logic, Nghiệp vụ & Thay đổi Hệ thống:**
   - Phạm vi: Sửa mã nguồn/logic kinh doanh, cấu trúc database, refactor lớn, cài đặt/xóa skill hay chỉnh sửa cấu hình hệ thống.
   - Quy tắc: **BẮT BUỘC báo cáo phương án, hỏi ý kiến và chỉ thực thi sau khi người dùng phê duyệt** (tuyệt đối không tự ý sửa/cài trước) -> Viết code dứt khoát -> Chạy test kiểm chứng -> Báo cáo bằng chứng thực tế.

---

## 🧹 CORE LAW 8: Log & Scratch Hygiene Protocol (Dọn Dẹp Tự Động)

1. **Xóa sạch file tạm:** Mọi script tạm (`test_*.py`, `extract_*.py`, file log kiểm thử trung gian) sau khi trích xuất kết quả **BẮT BUỘC phải được xóa ngay lập tức (`Remove-Item`)**.
2. **Giữ sạch Git Working Tree:** Tuyệt đối không để sót file rác debug làm bẩn repository.
3. **Single Deliverable Protocol:** 1 Yêu cầu = Đúng 1 file thành phẩm duy nhất. Cấm sinh file nhân bản (`file (1).docx`, `file_v2.docx`) trong cùng thư mục.
4. **Đóng gói Bàn giao 2 Thư mục Sạch, Dọn Ngữ cảnh & Sao lưu Google Drive (Clean 2-Folder Delivery & Backup Protocol):** Khi làm xong dự án và xuất/nén file bàn giao (`.zip`/`.rar`):
   - **BẮT BUỘC tách đúng 2 thư mục gốc bên trong gói xuất:** (a) `code/` chỉ chứa **duy nhất mã nguồn & tệp cấu hình chạy thực tế** (TUYỆT ĐỐI không chứa `README.md`, `*.md` hướng dẫn, `docs/`, sơ đồ, báo cáo Word/PDF, ghi chú AI hay rác build/cache); (b) `tai-lieu/` chứa **toàn bộ phần còn lại** (hướng dẫn cài đặt/chạy, `SPEC.md`, `ARCHITECTURE.md`, sơ đồ Mermaid/HTML, báo cáo `.docx`/`.pdf`, slide, tài liệu bàn giao).
   - **Bảo toàn & Đồng bộ:** **TUYỆT ĐỐI bảo toàn thư mục gốc của dự án** (không xóa thư mục gốc); chỉ tự động xóa thư mục ngữ cảnh/tệp tạm sau khi nén thành công (dung lượng > 0), đồng thời **tải/đồng bộ bản nén (hoặc thư mục gốc) lên Google Drive** qua plugin `gdrive`.

---

## 🛑 CORE LAW 9: Elite Senior Discipline & Anti-Overengineering (YAGNI)

1. **Triệt tiêu 5 cái bẫy ngụy biện:**
   - Cấm viện cớ "script tạm không cần test".
   - Cấm trì hoãn xử lý ngoại lệ và null safety.
   - Cấm đoán mò kết quả (bắt buộc có log/test exit code).
   - Cấm vẽ thêm interface/abstraction thừa (YAGNI - chỉ giải quyết bài toán hiện tại).
   - Cấm lazy output (cắt xén code bằng `// TODO: tự điền`).
2. **3-Strike Circuit Breaker:** Nếu sửa lỗi 3 lần liên tiếp vẫn fail -> DỪNG LẠI NGAY, báo cáo trung thực điểm nghẽn cho người dùng, không thử mù quáng làm nát codebase.

---

## 🏗️ CORE LAW 10: Adaptive Architecture & Multi-Agent Safety

1. **Cấu trúc VibeCoding Linh hoạt:**
   - Bài tập / Dự án đơn lẻ / Mini-app: Gom toàn bộ vào 1 thư mục gốc gọn gàng để thao tác siêu tốc.
   - Hệ thống lớn / Đa nền tảng (Web + Mobile / Monorepo): Tách biệt rõ ràng (`apps/`, `packages/`).
2. **Worktree Isolation khi chạy Đa Agent:**
   - Khi chạy từ 2 Agent/Subagent can thiệp mã nguồn cùng lúc, **bắt buộc** dùng workspace cách ly (`Workspace: 'share'` / `branch` hoặc `git worktree`) để chống 100% nguy cơ ghi đè file.
3. **Tri thức Mới Tinh Gọn & Đánh Giá Thực Dụng (Lean Ingestion & Trade-off Gate):**
   - Khi tiếp nhận tài liệu, video hay kho GitHub mới: Đọc/kiểm chứng trực tiếp, đối chiếu 13 mạng sẵn có để lọc trùng, **bắt buộc phân tích rõ nhược điểm/đánh đổi khi tích hợp** (tốn token, phụ thuộc cloud/API trả phí, phình dung lượng) rồi đưa **Kết luận & Đề xuất thực dụng** chờ người dùng duyệt. Tuyệt đối không viết báo cáo hành chính dài dòng.
4. **Tự kế thừa, Hồ sơ Dự án Đa-AI & Sơ đồ Kiến trúc Tách Code (Cross-AI Continuity & Clean Diagrams):**
   - Khi bắt đầu bất kỳ dự án mới nào: tự động đọc `D:\skill\knowledge-vault\MASTER_KNOWLEDGE_BASE.md` để kế thừa toàn bộ chuẩn chung; đồng thời dùng `spec-kit` hoặc `planning-with-files` (trong mạng `net-testing-qa`) tạo và cập nhật hồ sơ trong `docs/` hoặc `.specify/` (`SPEC.md`, `ARCHITECTURE.md`, `PLAN.md`, `progress.md`) để mọi AI khác đọc lại đều nắm trọn ngữ cảnh.
   - **Ngưỡng vẽ sơ đồ thông minh (Chống làm bẩn code):** (a) Sửa nhanh / vá bug rõ vị trí / bài tập < 5 tệp: bỏ qua, làm thẳng. (b) Khởi tạo dự án mới vừa/lớn: vẽ tối thiểu 3 sơ đồ Mermaid (Kiến trúc, ERD, Luồng chính) trong `docs/ARCHITECTURE.md`. (c) Lần đầu tiếp nhận/khảo sát toàn bộ dự án lớn có sẵn: dùng `graphify` quét AST nắm phụ thuộc thật trước khi sửa lớn; chỉ xuất sơ đồ HTML tương tác (`archify`) khi lập hồ sơ kiến trúc/bàn giao hoặc khi người dùng yêu cầu. **TUYỆT ĐỐI chỉ lưu sơ đồ trong thư mục tài liệu (`docs/`, `docs/diagrams/`), CẤM chèn sơ đồ vào file mã nguồn hay xả file đồ thị/HTML vào thư mục code (`src/`, `app/`, `packages/`).**

---

## 🧠 CORE LAW 11: Self-Learning Harness & Anti-Recurrence Protocol (Chống Tái Phạm Bằng Code)

1. **Nguồn Chân Lý Skill Duy Nhất (Chống Split-Brain):**
   - Toàn bộ 1.424 skill chuẩn (13 mạng `net-*`) chỉ đọc từ `C:\Users\test123\.gemini\config\skills\net-*\modules\<skill>\SKILL.md`. **TUYỆT ĐỐI CẤM** đọc bản sao cũ trong `D:\skill\<tên-skill>\SKILL.md` (được khóa cơ học bởi `PreToolUse` Hook `D:\skill\harness\pre_tool_guard.py`).
2. **Nạp & Kiểm Toán Chủ Động (Deterministic Sensors):**
   - Đầu mỗi phiên, `SessionStart` Hook (`D:\skill\harness\session_start.py`) tự nạp `D:\skill\knowledge-vault\LESSONS_LEARNED.md`.
   - Trước khi bàn giao báo cáo Word/HUIT `.docx`, **BẮT BUỘC** chạy cảm biến `python D:\skill\harness\check_docx_huit.py "<file.docx>"` đạt **EXIT 0** (chống giãn khoảng trắng `Justify`, bắt buộc TOC/LOF/LOT là Word Field nhảy trang `Ctrl+Click`, cấm lọt đường dẫn cục bộ vào Tài liệu tham khảo) và xác minh đã ghi đè thật lên file đích (không kẹt file tạm do Word đang mở).
3. **Phản Xạ Tự Học Sau Mỗi Lần Sửa Lỗi (Harness Retro Reflex):**
   - Bất cứ khi nào người dùng bắt một lỗi mới hoặc phải sửa lại lỗi cũ: sau khi sửa xong & kiểm chứng đạt, **BẮT BUỘC** ghi nhận bài học vào `LESSONS_LEARNED.md` bằng `python D:\skill\harness\record_lesson.py --title "..." --incident "..." --rule "..." --gate "..."`, cập nhật skill liên quan, và **nếu lỗi có thể kiểm tra cơ học thì bổ sung ngay luật check vào `D:\skill\harness\`** để từ phiên sau trở đi lỗi đó bị chặn bằng code 100%.

