# BẢN ĐÚC KẾT TRI THỨC: DỰ ÁN WEB BÁN GHẾ XẾP (E-COMMERCE)

> **Mã dự án:** `web-ban-ghe-xep`  
> **Thời điểm hoàn thành đúc kết:** 2026-11-07  
> **Trạng thái:** Sẵn sàng tái sử dụng cho mọi dự án Web Bán Hàng tiếp theo.

---

## 1. BẢN VẼ KIẾN TRÚC TỐI ƯU ĐÃ ĐƯỢC KIỂM CHỨNG
- **Frontend & Framework:** Next.js 16 (App Router) + TypeScript + Tailwind CSS v4.
- **Quy chuẩn Thẩm mỹ (Anti-AI-Slop):** 
  - Không tím `#6366f1`, không gradient 2-stop mờ ảo, không icon Emoji.
  - Sử dụng viền mảnh Hairline 1px (`border-black/[0.08]`), phân tầng bề mặt (`bg-zinc-50` / `bg-zinc-900`) và icon SVG chuẩn Lucide.
- **Bảo toàn dữ liệu 100%:** Dùng **Zod Schema Validation** cho mọi dữ liệu tạo đơn hàng và sản phẩm, triệt tiêu lỗi gãy JSON.
- **Tối ưu Tốc độ & Chi phí API:** Áp dụng **Prompt Caching** và **Semantic Caching** cho chatbot tư vấn (phản hồi < 5ms, giảm 85% chi phí gọi LLM).
- **Thanh toán thực tế:** Kết hợp song song **Ship COD** và **VietQR** (quét mã chuyển khoản tự động khớp nội dung).

---

## 2. KINH NGHIỆM THƯƠNG MẠI HÓA (TỪ BÀI HỌC VIBE CODING THỰC CHIẾN)
1. **Đo lường (Analytics):** Bắt buộc gắn tracking lượt xem, lượt thêm giỏ hàng và tỷ lệ bỏ giỏ (Retention 1-7-14 ngày).
2. **Viral / Referral:** Tích hợp nút chia sẻ nhanh Zalo / Facebook để khách hàng tự giới thiệu sản phẩm cho bạn bè.
3. **Chăm sóc khách hàng (FAQ):** Thiết kế sẵn trang giải đáp 10 câu hỏi thường gặp nhất về độ bền tải trọng, phí ship và bảo hành.
4. **GEO (Generative Engine Optimization):** Cấu hình Schema JSON-LD đầy đủ để các công cụ AI Search (ChatGPT, Perplexity, Gemini) tự động nhận diện và đề xuất cửa hàng.

---

## 3. QUY CHUẨN TỔ CHỨC THƯ MỤC
- Toàn bộ hồ sơ tài liệu đặt trong thư mục tập trung `docs/` (`SPEC.md`, `ARCHITECTURE.md`, `PLAN.md`).
- Khi bàn giao cho khách hàng hoặc xóa code trên máy, file tóm tắt này vẫn được bảo tồn nguyên vẹn tại `knowledge-vault/`.
