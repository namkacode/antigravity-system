---
name: zalo-order-notification
description: "Tự động gửi tin nhắn thông báo đơn hàng mới qua Zalo (Zalo Official Account, ZNS hoặc Zalo Webhook Bot). Hỗ trợ thông báo tức thì cho chủ cửa hàng khi có khách đặt hàng và gửi mã đơn hàng cho khách."
risk: none
source: custom
date_added: "2026-11-07"
---

# ZALO ORDER NOTIFICATION ENGINE (`zalo-order-notification`)

> **Mục tiêu:** Tự động hóa thông báo đơn hàng qua nền tảng tin nhắn phổ biến nhất Việt Nam (Zalo), giải quyết bài toán chủ shop bỏ lỡ đơn và tăng độ uy tín với khách hàng.

---

## 1. MÔ HÌNH THÔNG BÁO TỨC THÌ (DUAL NOTIFICATION)

```mermaid
graph LR
    Checkout["Khách hoàn tất đặt hàng"] --> API["/api/orders/create"]
    API --> SaveDB["Lưu Database"]
    API --> ZaloAdmin["Bắn thông báo Zalo cho Chủ Shop"]
    API --> ZaloCustomer["Gửi ZNS / Xác nhận cho Khách hàng"]
```

---

## 2. MODULE GỬI TIN NHẮN QUA ZALO BOT / ZALO OA API

```typescript
// src/lib/zalo.ts
export async function sendZaloAdminAlert({
  orderCode,
  customerName,
  phone,
  address,
  totalAmount,
  itemsDescription
}: {
  orderCode: string;
  customerName: string;
  phone: string;
  address: string;
  totalAmount: number;
  itemsDescription: string;
}) {
  const webhookUrl = process.env.ZALO_WEBHOOK_URL;
  if (!webhookUrl) return;

  const formattedMoney = new Intl.NumberFormat('vi-VN', { style: 'currency', currency: 'VND' }).format(totalAmount);

  const message = `🔔 **ĐƠN HÀNG MỚI TỪ WEBSITE**
-----------------------------
📦 **Mã đơn:** ${orderCode}
👤 **Khách hàng:** ${customerName} (${phone})
📍 **Địa chỉ:** ${address}
🛒 **Sản phẩm:** ${itemsDescription}
💰 **Tổng tiền:** ${formattedMoney}
-----------------------------
👉 Vui lòng vào trang Admin để đóng gói hàng!`;

  try {
    await fetch(webhookUrl, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text: message }),
    });
  } catch (err) {
    console.error('Lỗi gửi thông báo Zalo:', err);
  }
}
```

---

## 3. CHECKLIST SẴN SÀNG TRIỂN KHAI
- [x] Biến `ZALO_WEBHOOK_URL` phải được lưu trong `.env`, không lộ ra frontend.
- [x] Định dạng số tiền chuẩn VNĐ (`vi-VN`) dễ đọc.
- [x] Xử lý lỗi không đồng bộ (bắn tin nhắn nền, không làm chậm tốc độ phản hồi trang cảm ơn của khách).
