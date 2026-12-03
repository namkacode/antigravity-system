---
name: vn-shipping-logistics
description: "Chuyên gia tích hợp các hãng vận chuyển hàng đầu Việt Nam (Giao Hàng Nhanh - GHN, Giao Hàng Tiết Kiệm - GHTK, Viettel Post). Tự động đồng bộ địa giới hành chính (Tỉnh/Thành, Quận/Huyện, Phường/Xã), tính phí vận chuyển theo trọng lượng thời gian thực và tự động tạo vận đơn đẩy sang hãng bưu chính."
risk: none
source: custom
date_added: "2026-11-07"
---

# VIETNAM SHIPPING & LOGISTICS INTEGRATION (`vn-shipping-logistics`)

> **Quy chuẩn:** Tích hợp tính phí ship tự động và tạo vận đơn kết nối trực tiếp với API của GHN, GHTK, Viettel Post cho web thương mại điện tử.

---

## 1. MÔ HÌNH VẬN HÀNH 2 CHẾ ĐỘ

Hệ thống hỗ trợ 2 chế độ cấu hình linh hoạt:
- **Chế độ 1 (Đồng giá / Freeship nội bộ):** Dành cho shop mới hoặc bán đồ cồng kềnh (ví dụ: Ghế xếp đồng giá 30k toàn quốc, miễn phí giao hàng cho đơn trên 500k).
- **Chế độ 2 (Realtime Carrier API):** Kết nối API trực tiếp từ GHN / GHTK. Phí tính chuẩn xác dựa trên `district_id`, `ward_code` và tổng khối lượng (gram).

---

## 2. CHUẨN TÍCH HỢP API GIAO HÀNG NHANH (GHN Express)

### Cấu hình biến môi trường (`.env`):
```env
GHN_API_URL=https://online-gateway.ghn.vn/shiip/public-api
GHN_TOKEN=your_ghn_api_token
GHN_SHOP_ID=your_shop_id
```

### Hàm tính phí ship tự động:
```typescript
export async function calculateGHNShippingFee({
  toDistrictId,
  toWardCode,
  weightInGrams,
  insuranceValue = 0
}: {
  toDistrictId: number;
  toWardCode: string;
  weightInGrams: number;
  insuranceValue?: number;
}) {
  const res = await fetch(`${process.env.GHN_API_URL}/v2/shipping-order/fee`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Token": process.env.GHN_TOKEN!,
      "ShopId": process.env.GHN_SHOP_ID!
    },
    body: JSON.stringify({
      service_type_id: 2, // Chuẩn giao hàng thương mại điện tử
      to_district_id: toDistrictId,
      to_ward_code: toWardCode,
      weight: Math.max(weightInGrams, 100),
      insurance_value: insuranceValue
    })
  });

  const data = await res.json();
  if (data.code === 200) {
    return {
      success: true,
      shippingFee: data.data.total,
      expectedDelivery: data.data.expected_delivery_time
    };
  }
  return { success: false, error: data.message };
}
```

### Tự động tạo vận đơn khi chốt đơn:
```typescript
export async function createGHNShippingOrder(order: {
  orderCode: string;
  customerName: string;
  customerPhone: string;
  customerAddress: string;
  toDistrictId: number;
  toWardCode: string;
  weight: number;
  codAmount: number; // 0 nếu đã thanh toán VietQR
}) {
  const payload = {
    payment_type_id: 2, // Người gửi trả cước
    client_order_code: order.orderCode,
    to_name: order.customerName,
    to_phone: order.customerPhone,
    to_address: order.customerAddress,
    to_district_id: order.toDistrictId,
    to_ward_code: order.toWardCode,
    weight: order.weight,
    cod_amount: order.codAmount,
    required_note: "CHOXEMHANGKHONGTHU" // Cho xem hàng không cho thử
  };

  const res = await fetch(`${process.env.GHN_API_URL}/v2/shipping-order/create`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Token": process.env.GHN_TOKEN!,
      "ShopId": process.env.GHN_SHOP_ID!
    },
    body: JSON.stringify(payload)
  });

  return await res.json();
}
```
