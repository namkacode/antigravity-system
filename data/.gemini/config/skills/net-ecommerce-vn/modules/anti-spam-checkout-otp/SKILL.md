---
name: anti-spam-checkout-otp
description: "Chuyên gia phòng chống boom hàng, spam đơn ảo và xác thực danh tính khách mua hàng qua OTP Zalo ZNS / SMS và thuật toán phát hiện bất thường (Fraud Detection) cho web bán hàng tại Việt Nam."
risk: none
source: custom
date_added: "2026-11-07"
---

# ANTI-SPAM & CHECKOUT OTP VERIFICATION (`anti-spam-checkout-otp`)

> **Quy chuẩn:** Bảo vệ chủ shop 100% trước nguy cơ boom hàng, spam bot và đơn ảo bằng cơ chế xác thực thông minh linh hoạt (chỉ yêu cầu khi nghi vấn hoặc đơn giá trị cao).

---

## 1. CHIẾN LƯỢC XÁC THỰC THÔNG MINH (SMART GATING)

Để tránh làm giảm tỷ lệ chuyển đổi (conversion drop), hệ thống phân loại rủi ro:
1. **Đơn rủi ro thấp (Bỏ qua OTP):** Khách chọn thanh toán chuyển khoản qua VietQR (đã có dòng tiền thực khớp).
2. **Đơn rủi ro cao (Bắt buộc OTP / Xác nhận):** 
   - Khách chọn COD với giá trị đơn hàng > 1.000.000 VNĐ.
   - Một địa chỉ IP hoặc 1 số điện thoại đặt liên tục 2 đơn trong vòng 5 phút.

---

## 2. XÁC THỰC OTP QUA ZALO ZNS HOẶC SMS

```typescript
import { z } from "zod";

// Schema kiểm tra số điện thoại chuẩn Việt Nam (10 số, đầu số hợp lệ)
export const VietnamesePhoneSchema = z.string().regex(
  /^(03|05|07|08|09)\d{8}$/,
  "Số điện thoại không hợp lệ. Vui lòng nhập đúng 10 chữ số."
);

// Tạo mã OTP 6 số ngẫu nhiên có hiệu lực trong 3 phút
export function generateOTP(): { code: string; expiresAt: Date } {
  const code = Math.floor(100000 + Math.random() * 900000).toString();
  const expiresAt = new Date(Date.now() + 3 * 60 * 1000);
  return { code, expiresAt };
}
```

---

## 3. CHẶN SPAM & RATE LIMITING (Upstash Redis hoặc Bộ nhớ Memory)

- Chặn IP gửi quá 3 mã OTP trong 10 phút.
- Ghi nhận blacklist số điện thoại có tiền sử từ chối nhận hàng (boom hàng).
