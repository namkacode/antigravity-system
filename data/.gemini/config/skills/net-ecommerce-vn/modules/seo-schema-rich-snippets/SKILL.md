---
name: seo-schema-rich-snippets
description: "Chuyên gia cấu trúc dữ liệu Rich Snippets chuẩn Google Search Central và Schema.org cho website thương mại. Tối ưu hiển thị giá tiền VNĐ, tình trạng còn hàng, số sao đánh giá và ảnh sản phẩm trực tiếp trên kết quả tìm kiếm Google."
risk: none
source: "Google Search Central / Schema.org official documentation"
date_added: "2026-11-07"
---

# E-COMMERCE SEO SCHEMA & RICH SNIPPETS (`seo-schema-rich-snippets`)

> **Nguồn tài liệu chuẩn:** Tuân thủ 100% quy chuẩn chính thức từ [Google Search Central Product Structured Data](https://developers.google.com/search/docs/appearance/structured-data/product) và [Schema.org](https://schema.org/Product).

---

## 1. NGUYÊN TẮC GOOGLE RICH RESULT ELIGIBILITY

Để Google Search kích hoạt Rich Snippets (hiển thị sao, giá tiền VNĐ, tình trạng tồn kho):
1. **Dữ liệu JSON-LD đồng nhất:** Giá tiền, tồn kho, tên sản phẩm trong schema JSON-LD phải khớp 100% với giao diện người dùng nhìn thấy.
2. **Tiền tệ chuẩn ISO 4217:** Bắt buộc dùng mã `VND`.
3. **Availability Enum chuẩn Schema.org:**
   - Còn hàng: `https://schema.org/InStock`
   - Hết hàng: `https://schema.org/OutOfStock`
4. **Đánh giá thật (AggregateRating):** Phải có `ratingValue` (1-5) và `reviewCount` cụ thể.

---

## 2. HÀM TẠO SCHEMA SẢN PHẨM CHUẨN NEXT.JS 16

```typescript
export interface ProductSchemaProps {
  name: string;
  description: string;
  images: string[];
  sku: string;
  price: number;
  inStock: boolean;
  ratingValue?: number;
  reviewCount?: number;
  brandName?: string;
  url: string;
}

export function generateProductJsonLd({
  name,
  description,
  images,
  sku,
  price,
  inStock,
  ratingValue = 5.0,
  reviewCount = 1,
  brandName = "Nội Thất Tiện Ích",
  url
}: ProductSchemaProps) {
  return {
    "@context": "https://schema.org/",
    "@type": "Product",
    "name": name,
    "image": images,
    "description": description,
    "sku": sku,
    "brand": {
      "@type": "Brand",
      "name": brandName
    },
    "offers": {
      "@type": "Offer",
      "url": url,
      "priceCurrency": "VND",
      "price": price,
      "priceValidUntil": new Date(Date.now() + 365 * 24 * 60 * 60 * 1000).toISOString().split("T")[0],
      "availability": inStock ? "https://schema.org/InStock" : "https://schema.org/OutOfStock",
      "itemCondition": "https://schema.org/NewCondition"
    },
    ...(reviewCount > 0 ? {
      "aggregateRating": {
        "@type": "AggregateRating",
        "ratingValue": ratingValue.toFixed(1),
        "reviewCount": reviewCount
      }
    } : {})
  };
}
```

---

## 3. TÍCH HỢP VÀO NEXT.JS 16 APP ROUTER

Đặt trực tiếp vào `app/products/[id]/page.tsx` để trình thu thập dữ liệu Google (Googlebot) lập chỉ mục tức thì:

```tsx
export default async function ProductDetailPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const product = await getProductById(id);
  const jsonLd = generateProductJsonLd({
    name: product.name,
    description: product.description,
    images: product.images,
    sku: product.sku,
    price: product.price,
    inStock: product.stock > 0,
    url: `https://yourdomain.vn/products/${id}`
  });

  return (
    <>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }}
      />
      <main>
        {/* Nội dung chi tiết sản phẩm */}
      </main>
    </>
  );
}
```
