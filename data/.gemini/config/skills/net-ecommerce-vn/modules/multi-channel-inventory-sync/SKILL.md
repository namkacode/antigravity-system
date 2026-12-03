---
name: multi-channel-inventory-sync
description: "Chuyên gia đồng bộ tồn kho và giá bán đa kênh theo chuẩn API chính thức của Shopee Open Platform và TikTok Shop Open API. Tự động đồng bộ số lượng tồn kho theo thời gian thực (Webhook & Polling) để triệt tiêu nguy cơ bán vượt tồn kho (overselling) trên mọi kênh."
risk: none
source: "Shopee Open Platform API v2 / TikTok Shop Partner Center official documentation"
date_added: "2026-11-07"
---

# MULTI-CHANNEL INVENTORY & ORDER SYNC (`multi-channel-inventory-sync`)

> **Nguồn tài liệu chuẩn:** Tuân thủ quy chuẩn chính thức từ [Shopee Open Platform API v2 (Product & Stock API)](https://open.shopee.com/) và [TikTok Shop Partner Center Open API (Inventory API)](https://partner.tiktokshop.com/).

---

## 1. NGUYÊN TẮC ĐỒNG BỘ HAI CHIỀU (BI-DIRECTIONAL SYNC)

Để tránh hiện tượng bán trùng hoặc bán vượt tồn kho (Overselling):
1. **Single Source of Truth (Kho Trung Tâm):** Cơ sở dữ liệu web của bạn là kho gốc.
2. **Sự kiện Webhook (Thời gian thực):** Khi có đơn hàng mới từ website, Shopee hoặc TikTok Shop, hệ thống trừ tồn kho trung tâm ngay lập tức.
3. **Broadcast cập nhật tồn kho:** Đẩy số lượng tồn kho mới sang các kênh còn lại trong vòng 3 giây.

---

## 2. CHUẨN CẬP NHẬT TỒN KHO SHOPEE API V2

```typescript
import crypto from "crypto";

// Tạo chữ ký xác thực Shopee API v2 chuẩn SHA256 HMAC
export function generateShopeeSign(partnerKey: string, partnerId: number, path: string, timestamp: number, accessToken: string, shopId: number) {
  const baseString = `${partnerId}${path}${timestamp}${accessToken}${shopId}`;
  return crypto.createHmac("sha256", partnerKey).update(baseString).digest("hex");
}

export async function updateShopeeStock({
  itemId,
  newStock,
  partnerId,
  partnerKey,
  shopId,
  accessToken
}: {
  itemId: number;
  newStock: number;
  partnerId: number;
  partnerKey: string;
  shopId: number;
  accessToken: string;
}) {
  const path = "/api/v2/product/update_stock";
  const timestamp = Math.floor(Date.now() / 1000);
  const sign = generateShopeeSign(partnerKey, partnerId, path, timestamp, accessToken, shopId);

  const url = `https://partner.shopeemobile.com${path}?partner_id=${partnerId}&timestamp=${timestamp}&access_token=${accessToken}&shop_id=${shopId}&sign=${sign}`;

  const res = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      item_id: itemId,
      stock_list: [{ model_id: 0, normal_stock: Math.max(0, newStock) }]
    })
  });

  return await res.json();
}
```

---

## 3. CẬP NHẬT TỒN KHO TIKTOK SHOP OPEN API

```typescript
export async function updateTikTokShopStock({
  productId,
  skuId,
  quantity,
  appKey,
  accessToken,
  shopCipher
}: {
  productId: string;
  skuId: string;
  quantity: number;
  appKey: string;
  accessToken: string;
  shopCipher: string;
}) {
  const url = `https://open-api.tiktokglobalshop.com/product/202309/products/${productId}/inventory/update?app_key=${appKey}&shop_cipher=${shopCipher}`;

  const res = await fetch(url, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "x-tts-access-token": accessToken
    },
    body: JSON.stringify({
      skus: [{
        id: skuId,
        inventory: [{
          warehouse_id: "default",
          available_stock: Math.max(0, quantity)
        }]
      }]
    })
  });

  return await res.json();
}
```
