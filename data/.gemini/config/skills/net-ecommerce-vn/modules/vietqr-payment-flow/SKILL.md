---
name: vietqr-payment-flow
description: "Chuyên gia tích hợp cổng thanh toán VietQR tự động (chuẩn NAPAS 247). Tự động tạo ảnh mã QR ngân hàng, khớp mã đơn hàng và xử lý Webhook biến động số dư để cập nhật trạng thái đơn hàng tức thì cho web bán hàng tại Việt Nam."
risk: none
source: custom
date_added: "2026-11-07"
---

# VIETQR AUTOMATED PAYMENT INTEGRATION (`vietqr-payment-flow`)

> **Quy chuẩn:** Tích hợp thanh toán quét mã QR động chuẩn NAPAS 247 cho mọi ngân hàng Việt Nam (Vietcombank, MBBank, Techcombank, ACB, VPBank, SeABank...).

---

## 1. CẤU TRÚC URL TẠO MÃ QR ĐỘNG (VIETQR GENERATOR)

Không cần đăng ký cổng thanh toán phức tạp, sử dụng endpoint chuẩn của VietQR:

```typescript
export function generateVietQRCode({
  bankId,         // Mã BIN ngân hàng (ví dụ: '970422' - MBBank, '970436' - Vietcombank)
  accountNo,      // Số tài khoản người nhận
  amount,         // Số tiền cần thanh toán (VNĐ)
  orderCode,      // Mã đơn hàng (ví dụ: 'DH-10294')
  accountName     // Tên chủ tài khoản
}: {
  bankId: string;
  accountNo: string;
  amount: number;
  orderCode: string;
  accountName: string;
}) {
  // Format template compact2 chuẩn hiển thị đẹp
  const memo = encodeURIComponent(orderCode);
  const accName = encodeURIComponent(accountName);
  return `https://img.vietqr.io/image/${bankId}-${accountNo}-compact2.png?amount=${amount}&addInfo=${memo}&accountName=${accName}`;
}
```

---

## 2. XỬ LÝ WEBHOOK BIẾN ĐỘNG SỐ DƯ (AUTO RECONCILIATION)

Khi khách hàng quét mã và chuyển khoản, webhook từ dịch vụ ngân hàng (như Cass, SePay, hoặc Open API) gửi về:

```typescript
// src/app/api/webhooks/payment/route.ts
import { NextResponse } from 'next/server';
import { z } from 'zod';

const PaymentWebhookSchema = z.object({
  gateway: z.string(),
  transactionDate: z.string(),
  accountNumber: z.string(),
  amount: z.number(),
  content: z.string(), // Nội dung chuyển khoản chứa mã đơn hàng
  transferType: z.enum(['in', 'out']),
});

export async function POST(req: Request) {
  try {
    const rawData = await req.json();
    const data = PaymentWebhookSchema.parse(rawData);

    if (data.transferType === 'in') {
      // 1. Trích xuất mã đơn hàng từ nội dung (Ví dụ: "DH-10294")
      const match = data.content.match(/DH[-_]?\d+/i);
      if (match) {
        const orderCode = match[0].toUpperCase();
        
        // 2. Cập nhật trạng thái đơn hàng trong Database
        // await db.order.update({ where: { code: orderCode }, data: { status: 'PAID' } });
        console.log(`Đơn hàng ${orderCode} đã thanh toán thành công số tiền ${data.amount} VNĐ`);
      }
    }

    return NextResponse.json({ success: true });
  } catch (err) {
    return NextResponse.json({ success: false, error: 'Invalid payload' }, { status: 400 });
  }
}
```

---

## 3. CHECKLIST KIỂM THỬ AN TOÀN
- [x] Số tiền trong mã QR phải trùng khớp 100% với giá trị giỏ hàng.
- [x] Nội dung chuyển khoản phải là mã đơn duy nhất để tránh nhầm đơn giữa các khách.
- [x] Có nút "Tôi đã chuyển khoản" để người dùng kiểm tra trạng thái tức thì.
