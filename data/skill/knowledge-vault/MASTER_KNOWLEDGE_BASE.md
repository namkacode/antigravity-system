# TỔNG HỢP TRI THỨC TOÀN DIỆN & QUY TẮC BẤT BIẾN (MASTER KNOWLEDGE BASE)

> **Mục đích:** Bản đúc kết toàn bộ lịch sử trao đổi, quy tắc làm việc, kiến trúc kỹ thuật và thói quen của người dùng. 
> Tài liệu này được bảo tồn vĩnh viễn trong `knowledge-vault/`, là kim chỉ nam cho mọi dự án hiện tại và tương lai.

---

## 1. NGUYÊN TẮC LÀM VIỆC CỐT LÕI CỦA NGƯỜI DÙNG (USER CONSTRAINTS)
1. **Tuyệt đối không tự ý sửa đổi (Human-in-the-loop):**
   - Trước khi sửa bất kỳ mã nguồn, logic kinh doanh hay cơ sở dữ liệu nào, AI **BẮT BUỘC phải hỏi ý kiến và được người dùng phê duyệt trước**.
   - Không được tự ý tạo file rải rác làm bẩn mã nguồn; mọi tài liệu dự án phải gom tập trung vào một thư mục duy nhất: `docs/`.
2. **Quy tắc Trung thực Tuyệt đối (Zero Guesswork):**
   - Báo cáo chính xác thực tế, có bằng chứng đo lường (`npm run build`, exit code).
   - Không đoán mò nội dung link nếu bị chặn bởi Captcha hoặc tường lửa mạng xã hội; hướng dẫn người dùng cách trích xuất chuẩn qua Chrome Console.
3. **Định hướng Doanh nghiệp, Thương mại Thực tế & Bảo mật Danh tính Freelance:**
   - Mục tiêu làm việc: Nhận dự án cho khách hàng doanh nghiệp, triển khai web bán hàng thương mại thực chiến và dịch vụ làm đồ án thuê.
   - **Bảo mật danh tính Freelance:** Tuyệt đối cấm lưu hay chèn tên thật, MSSV, lớp của người dùng vào mẫu skill hay tài liệu bàn giao khách (luôn lấy thông tin khách từ tin nhắn hoặc dùng placeholder ẩn danh).
   - Loại bỏ 100% các lý thuyết toán hàn lâm không ứng dụng, chỉ giữ lại các kỹ thuật ăn tiền (Tốc độ, Bảo mật, Giao diện chuẩn Designer, Đo lường).
4. **Quy tắc Giao diện & Tài liệu Tự nhiên (Anti-AI-Jargon — BẮT BUỘC):**
   - Trên chữ hiển thị của giao diện ứng dụng, báo cáo Word và slide PowerPoint của mọi dự án/đồ án: **tuyệt đối hạn chế các thuật ngữ tiếng Anh/kỹ thuật máy móc dễ bị nhận ra là AI viết** (ví dụ: `RBAC`, `State Machine`, `Soft Delete`, `Audit Trail`, `Enterprise`, `PBKDF2`, `Acceptance Checklist`... không đưa lên nhãn nút, tiêu đề màn hình hay câu văn báo cáo không cần thiết).
   - Luôn diễn đạt bằng **tiếng Việt thuần, ngắn gọn, tự nhiên, gần gũi như người thật/sinh viên tự thiết kế**; chỉ giữ thuật ngữ kỹ thuật chuyên sâu trong chú thích code nội bộ hoặc khi người dùng hỏi riêng để giải thích kỹ thuật.

---

## 2. KIẾN TRÚC HỆ THỐNG VÀ BẢO TỒN DUNG LƯỢNG (ANTI-BLOAT & MULTI-NETWORK ARCHITECTURE)
1. **Hiến pháp Hệ thống duy nhất (`C:\Users\test123\.gemini\GEMINI.md`):**
   - Giữ dung lượng siêu nhẹ **~10 KB** (gồm 11 Điều cốt lõi, dưới xa trần 24 KB), đảm bảo tốc độ phản hồi tính bằng mili-giây và không bao giờ nghẽn Context Window.
   - Bản sao dự phòng an toàn lưu tại `d:\skill\knowledge-vault\GEMINI_CONSTITUTION_BACKUP.md`; tệp `AGENTS.md` riêng của REA đã tách vào `d:\skill\rea\AGENTS.md` và `net-security-re/modules/rea/`.
   - **Self-Learning Harness (`C:\Users\test123\.gemini\config\hooks.json` + `d:\skill\harness\`):** Gồm `SessionStart` Hook tự nạp `d:\skill\knowledge-vault\LESSONS_LEARNED.md` đầu mọi phiên, `PreToolUse` Guard chặn đọc nhầm skill bản cũ trong `d:\skill\`, cảm biến kiểm toán Word/HUIT `check_docx_huit.py` và công cụ ghi bài học `record_lesson.py`.
2. **Kiến trúc Đa Mạng lưới Chuyên ngành (13 Domain Hubs — 1.424 kỹ năng độc bản):**
   - Toàn bộ **1.424 kỹ năng độc bản** (đạt chuẩn 100% `agentskills.io`: 0 lỗi Frontmatter, 0 lệch `name`, 0 trùng lặp SHA-256, đã dọn sạch 6 bản gần nhân bản cũ) được tổ chức vào **13 mạng lưới độc lập (`net-*`)** kèm Router Index chuẩn UTF-8 tại `C:\Users\test123\.gemini\config\skills\`: `net-ecommerce-vn`, `net-web-frontend`, `net-backend-db`, `net-mobile-game`, `net-ai-ml`, `net-devops-cloud`, `net-security-re`, `net-testing-qa`, `net-erp-automation`, `net-business-seo`, `net-data-science`, `net-specialized-other`, `net-mechatronics`.
   - Đạt **0% tràn bộ nhớ ngữ cảnh (Context Budget Overflow)**; hỗ trợ kích hoạt song song nhiều mạng cho dự án đa ngành; danh mục tổng lưu tại `d:\skill\knowledge-vault\ALL_SKILLS_CATALOG.md`.
   - Đã tích hợp trọn bộ kỹ năng chính chủ từ GitHub: `supabase/agent-skills`, `vercel-labs/agent-skills`, `cloudflare/skills`, `anthropics/skills`, `Panniantong/Agent-Reach` v1.6.1 (kèm CLI nội bộ), `Jakeschincariol/youtube-agent-skill` (11 module + 6 script Python trong `net-business-seo`), `Jakeschincariol/founder-skill` (11 module + 4 script Python thẩm định kinh doanh & CFO trong `net-business-seo`), `obra/superpowers` mới nhất (15 module trong `net-testing-qa`), `tt-a1i/archify` v3.3.2 (`archify` + `archify-pr`), `haydenschmitty/floorplan` & `Graphify-Labs/graphify` (CLI `graphifyy` v0.9.123 Tree-sitter AST + GraphRAG trong `net-testing-qa`), `openmontage-studio` (cầu nối gọn trong `net-ai-ml`), `Nutlope/hallmark` (50 phong cách + `sloplint.mjs`), `heydamir/unslop` (quy trình 8 lượt sửa UI), `elvarofficial/teardown` (mô phỏng cơ khí 3D tháo rời trong `net-web-frontend`), cùng mạng thứ 13 **`net-mechatronics`** (18 module Cơ điện tử – Nhúng – Tự động hóa – Cơ khí lọc sạch binary/video rác: `esp32-embedded`, `mcu-board-pinouts`, `embedded-firmware-audit`, `zephyr-rtos`, `plc-iec61131`, `siemens-tia-openness`, `kicad-review`, `kicad-emc`, `circuit-spice-sim`, `electronics-bom-jlcpcb`, `tscircuit`, `ros2-engineering`, `ros2-bringup-perception`, `cadquery-3d`, `solidworks-cad`, `mechanical-design-calc`, `hydraulics-fluids-calc`, `matlab-simulink-control`), và nâng cấp sạch lỗi cũ theo chuẩn 2026 (Next.js 16, React 19, Tailwind v4, Pydantic v2, SQLAlchemy 2.0, Python 3.12+ UTC, ESLint 9 Flat Config, OpenAI SDK v1+/v2+, LangChain LCEL, Docker Compose v2).
3. **Bộ nhớ vĩnh cửu ngoài (`knowledge-vault/`):**
   - Khi dự án hoàn thành hoặc bị xóa mã nguồn trên máy, AI tự động đúc kết bản tóm tắt kiến trúc gọn nhẹ (1 - 2 KB) lưu vào `knowledge-vault/` để các dự án sau tự động kế thừa mà không cần file bàn giao thủ công.
4. **Quy chuẩn Hồ sơ Dự án & Sơ đồ Kiến trúc Tách biệt Mã nguồn (`docs/` trong từng repo):**
   - `docs/SPEC.md`: Đặc tả nghiệp vụ kinh doanh và tiêu chí nghiệm thu.
   - `docs/ARCHITECTURE.md`: Kiến trúc kỹ thuật, cấu trúc bảng Database, API endpoints và tối thiểu 3 sơ đồ Mermaid (Kiến trúc tổng thể, ERD, Luồng chính) cho dự án mới vừa/lớn.
   - `docs/PLAN.md`: Kế hoạch chia nhỏ từng giai đoạn thi công.
   - **Quy tắc Sơ đồ & Chống bẩn Code:** Sửa nhanh / dự án nhỏ (< 5 tệp) không vẽ thừa; khi lần đầu tiếp nhận dự án lớn dùng `graphify` quét phụ thuộc AST và chỉ xuất HTML tương tác (`archify`) khi bàn giao hoặc người dùng yêu cầu. **100% sơ đồ/đồ thị chỉ lưu trong thư mục tài liệu (`docs/`, `docs/diagrams/`), tuyệt đối không chèn vào tệp code hay để lẫn file sinh ra trong `src/`/`app/`.**
   - **Quy tắc Xuất/Đóng gói Bàn giao 2 Thư mục:** Khi xuất file bàn giao dự án (`.zip`/`.rar`), bắt buộc gom gọn thành đúng **2 thư mục gốc**: `code/` (chỉ duy nhất mã nguồn & cấu hình chạy, **0** file `.md`/hướng dẫn/tài liệu/sơ đồ) và `tai-lieu/` (toàn bộ hướng dẫn, `SPEC.md`, `ARCHITECTURE.md`, sơ đồ, báo cáo `.docx`/`.pdf`, tài liệu còn lại).

---

## 3. BỘ VŨ KHÍ KỸ THUẬT & THƯƠNG MẠI ĐÃ ĐƯỢC KIỂM CHỨNG
1. **Thẩm mỹ Chuẩn Designer (Anti-AI-Slop - `baoyu-design`):**
   - Cấm 7 lỗi AI-slop: Không dùng tím `#6366f1`, không gradient 2-stop mờ ảo, không dùng icon Emoji (bắt buộc dùng Lucide SVG 1.6px), viền mảnh Hairline 1px (`border-black/[0.08]`), phân tầng bề mặt (`bg-zinc-50` / `bg-zinc-900`).
2. **Tối ưu Chi phí & Tốc độ AI (Prompt & Semantic Caching):**
   - Giảm 85% chi phí gọi LLM, phản hồi dưới 5 mili-giây cho chatbot bán hàng với các câu hỏi thường gặp.
3. **An toàn Dữ liệu Tuyệt đối:**
   - Sử dụng **Zod Schema** xác thực toàn bộ dữ liệu đơn hàng và giỏ hàng, triệt tiêu hoàn toàn nguy cơ gãy cấu trúc JSON.
4. **Kinh nghiệm Thương mại Hóa Vibe Coding:**
   - **Analytics & Retention:** Đo lường lượt xem, lượt thêm giỏ hàng và tỷ lệ giữ chân khách sau 1-7-14 ngày.
   - **Viral Referral:** Tích hợp nút chia sẻ Zalo/Facebook để khách hàng tự giới thiệu cho bạn bè.
   - **Customer Support & FAQ:** Trang giải đáp thắc mắc về bảo hành và phí ship để tạo niềm tin chốt đơn.
   - **GEO (Generative Engine Optimization):** Cấu hình Schema JSON-LD để các công cụ AI Search (ChatGPT, Perplexity, Gemini) tự động nhận diện và đề xuất website.
5. **Hạ tầng Production Sạch:**
   - Đóng gói Docker Multi-stage, biến môi trường `.env` cách ly bảo mật, cam kết chạy mượt mà trên server khách hàng không phát sinh lỗi môi trường.

---

## 4. QUY TRÌNH TIẾP NHẬN & PHÂN TÁCH TRI THỨC MỚI (INGESTION PROTOCOL)
Khi người dùng gửi link video (TikTok, YouTube...), bài viết, tài liệu PDF hoặc kho GitHub mới:
1. **Trích xuất thực chiến:** Tự đọc/nghe trọn nội dung, lọc bỏ phần sáo rỗng, giữ lại đúng công thức/code/quy trình áp dụng được ngay.
2. **Chống trùng & Định tuyến mạng (`net-*`):** Đối chiếu 13 mạng hiện có để quyết định **gộp nâng cấp vào module sẵn có** hay **tạo module độc lập mới** trong đúng mạng chuyên ngành.
3. **Báo cáo Nhược điểm & Chờ duyệt (Human-in-the-loop):** Trình bày rõ kiến thức rút ra, mạng đích, **nhược điểm/đánh đổi khi tích hợp** và **Kết luận & Đề xuất thực dụng**; **chỉ ghi vào hệ thống sau khi người dùng đồng ý**.
4. **Đóng gói chuẩn `agentskills.io` & Đồng bộ chỉ mục:** Đóng gói YAML Frontmatter hợp lệ (`SKILL.md` < 500 dòng, chi tiết nặng tách sang `references/`), cập nhật lại bảng Router của mạng đích và [`ALL_SKILLS_CATALOG.md`](file:///d:/skill/knowledge-vault/ALL_SKILLS_CATALOG.md).
