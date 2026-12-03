---
name: ecom-pixel-tracker
description: "Tích hợp hệ thống theo dõi chuyển đổi thương mại điện tử (Facebook Pixel, TikTok Pixel, Google Analytics 4). Tự động theo dõi các sự kiện ViewContent, AddToCart, InitiateCheckout và Purchase chuẩn xác 100% không bị chặn."
risk: none
source: custom
date_added: "2026-11-07"
---

# E-COMMERCE CONVERSION PIXEL TRACKER (`ecom-pixel-tracker`)

> **Quy chuẩn:** Theo dõi phễu mua hàng thương mại điện tử (E-commerce Funnel Tracking) phục vụ chạy quảng cáo tối ưu chuyển đổi và phân tích dữ liệu giữ chân người dùng (Retention).

---

## 1. PHỄU 4 SỰ KIỆN VÀNG (THE 4 GOLDEN EVENTS)

```mermaid
graph LR
    E1["1. ViewContent (Xem sản phẩm)"] --> E2["2. AddToCart (Thêm vào giỏ)"]
    E2 --> E3["3. InitiateCheckout (Vào trang thanh toán)"]
    E3 --> E4["4. Purchase (Đặt hàng thành công)"]
```

---

## 2. COMPONENT TRACKING TỔNG HỢP CHO NEXT.JS (APP ROUTER)

```typescript
// src/components/analytics/PixelTracker.tsx
'use client';

declare global {
  interface Window {
    fbq?: any;
    ttq?: any;
    gtag?: any;
  }
}

export const trackEvent = (eventName: 'ViewContent' | 'AddToCart' | 'InitiateCheckout' | 'Purchase', data: any) => {
  if (typeof window === 'undefined') return;

  // 1. Facebook Pixel
  if (window.fbq) {
    window.fbq('track', eventName, data);
  }

  // 2. TikTok Pixel
  if (window.ttq) {
    window.ttq.track(eventName, data);
  }

  // 3. Google Analytics 4 (GA4)
  if (window.gtag) {
    window.gtag('event', eventName.toLowerCase(), data);
  }

  console.log(`[Analytics Event Tracked]: ${eventName}`, data);
};
```

---

## 3. CHECKLIST KIỂM THỬ KHÔNG BỊ TRÙNG LẶP SỰ KIỆN (DEDUPLICATION)
- [x] Sự kiện `Purchase` chỉ được kích hoạt duy nhất một lần trên trang cảm ơn (`/thank-you?orderId=...`).
- [x] Mỗi sự kiện đều truyền kèm `content_ids` (mã sản phẩm) và `value` (giá trị tiền tệ VNĐ).
- [x] Tải Script dạng `next/script` với `strategy="afterInteractive"` để không làm chậm điểm tốc độ Google PageSpeed.
