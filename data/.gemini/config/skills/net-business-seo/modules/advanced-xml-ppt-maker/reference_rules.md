# OpenXML PowerPoint Generation Rules (Mega-Prompt)

Tài liệu này chứa các quy tắc (rules) tiêu chuẩn để tạo các thành phần XML nâng cao trong PowerPoint (OpenXML). Khi lập trình kịch bản tạo slide, hãy áp dụng các cấu trúc này.

## 1. Cấu trúc nền (Background)
Sử dụng thẻ `<p:bg>` làm con đầu tiên của `<p:cSld>`.
- **Nền màu đơn sắc:**
  ```xml
  <p:bg><p:bgPr><a:solidFill><a:schemeClr val="bg1"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>
  ```
- **Nền ảnh (Image Background):**
  ```xml
  <p:bg><p:bgPr><a:blipFill dpi="0" rotWithShape="1">
    <a:blip r:embed="{rId_anh}"><a:lum/></a:blip>
    <a:srcRect/><a:stretch><a:fillRect t="-9000" b="-9000"/></a:stretch>
  </a:blipFill><a:effectLst/></p:bgPr></p:bg>
  ```

## 2. Hiệu ứng Morph Transition
Luôn chèn đoạn XML Transition này ngay sau `<p:clrMapOvr>` của slide để có hiệu ứng Morph mượt mà:
```xml
<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006">
  <mc:Choice xmlns:p159="http://schemas.microsoft.com/office/powerpoint/2015/09/main" Requires="p159">
    <p:transition spd="slow" xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" p14:dur="2000">
      <p159:morph option="byObject"/>
    </p:transition>
  </mc:Choice>
  <mc:Fallback>
    <p:transition spd="slow"><p:fade/></p:transition>
  </mc:Fallback>
</mc:AlternateContent>
```

## 3. Quy tắc đặt tên Shape (Named Shapes)
- Để hiệu ứng Morph hoạt động, các shape ở các slide khác nhau CẦN CÓ CÙNG TÊN.
- Tên đặc biệt bắt đầu bằng `!!` (ví dụ `!!Title`, `!!Logo`) giúp định danh các shape bắt buộc Morph.
- Toạ độ âm hoặc vượt ngoài khung hình slide là CỐ Ý để tạo hiệu ứng shape bay từ ngoài vào slide khi kết hợp với Morph.

## 4. Custom Geometry (SVG Paths)
Với các icon tự vẽ hoặc hình dạng phức tạp, sử dụng `<a:custGeom>`:
```xml
<a:custGeom>
  <a:avLst/>
  <a:ahLst/>
  <a:cxnLst/>
  <a:rect l="0" t="0" r="0" b="0"/>
  <a:pathLst>
    <a:path w="W_VALUE" h="H_VALUE">
      <a:moveTo><a:pt x="0" y="0"/></a:moveTo>
      <a:lnTo><a:pt x="1000" y="1000"/></a:lnTo>
      <a:close/>
    </a:path>
  </a:pathLst>
</a:custGeom>
```

## 5. Tọa độ EMU
- Mọi tọa độ `x`, `y`, `cx`, `cy` phải sử dụng đơn vị EMU.
- Công thức chuẩn: `Slide 16:9 = 12192000 x 6858000 EMU`.
- Kích thước pt sang EMU: `1 pt = 12700 EMU`.
- Kích thước inch sang EMU: `1 inch = 914400 EMU`.
