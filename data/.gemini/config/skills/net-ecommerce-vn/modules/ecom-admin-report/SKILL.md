---
name: ecom-admin-report
description: "Chuyên gia xây dựng Dashboard quản trị bán hàng, phân tích doanh thu theo thời gian thực và xuất dữ liệu đơn hàng (Excel/CSV) chuẩn tương thích với các phần mềm kế toán và bán hàng tại Việt Nam (KiotViet, MISA, Sapo)."
risk: none
source: custom
date_added: "2026-11-07"
---

# E-COMMERCE ADMIN DASHBOARD & ACCOUNTING REPORT (`ecom-admin-report`)

> **Quy chuẩn:** Cung cấp đầy đủ báo cáo tài chính, biểu đồ doanh thu, tỷ lệ hoàn tất đơn và xuất dữ liệu tương thích với nghiệp vụ kế toán thực tế.

---

## 1. CÁC CHỈ SỐ KINH DOANH CỐT LÕI (CORE METRICS)

- **GMV (Gross Merchandise Value):** Tổng giá trị đơn hàng phát sinh.
- **Doanh thu thực thu:** Tổng tiền từ các đơn đã thanh toán thành công (VietQR hoặc COD đã đối soát).
- **AOV (Average Order Value):** Giá trị trung bình trên một đơn hàng.
- **Tỷ lệ hủy/hoàn (Cancellation/Return Rate):** Đo lường chất lượng giao vận và chăm sóc khách.

---

## 2. XUẤT DỮ LIỆU ĐƠN HÀNG RA EXCEL (COMPATIBLE VỚI KIOTVIET & MISA)

Sử dụng thư viện chuẩn nhẹ `xlsx` hoặc sinh file CSV UTF-8 with BOM:

```typescript
export interface OrderExportRecord {
  orderCode: string;
  customerName: string;
  customerPhone: string;
  address: string;
  productName: string;
  quantity: number;
  unitPrice: number;
  shippingFee: number;
  totalAmount: number;
  paymentMethod: "VietQR" | "COD";
  status: "PAID" | "PENDING" | "SHIPPED" | "CANCELLED";
  createdAt: string;
}

export function formatOrdersForAccounting(orders: OrderExportRecord[]) {
  // Format đúng các cột theo form nhập kho của KiotViet / MISA
  return orders.map(order => ({
    "Mã đơn hàng": order.orderCode,
    "Tên khách hàng": order.customerName,
    "Điện thoại": order.customerPhone,
    "Địa chỉ giao hàng": order.address,
    "Sản phẩm": order.productName,
    "Số lượng": order.quantity,
    "Đơn giá": order.unitPrice,
    "Phí vận chuyển": order.shippingFee,
    "Tổng tiền": order.totalAmount,
    "Hình thức thanh toán": order.paymentMethod,
    "Trạng thái": order.status,
    "Ngày tạo": order.createdAt
  }));
}
```
