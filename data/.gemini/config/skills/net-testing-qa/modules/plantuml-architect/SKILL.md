---
name: plantuml-architect
description: Master software architecture and diagram modeling with PlantUML Language Reference Guide (607-page official specification). Generates production-grade, publication-ready diagrams across 9 UML diagrams (Sequence, Use Case, Class, Activity new syntax, Component, Deployment, State, Timing, Object), C4 Model (Context, Container, Component, Code), Database ERD (Crow's Foot notation), Cloud Infrastructure (AWS, Azure, GCP, Kubernetes StdLib), Project Scheduling (Gantt, WBS, Mindmap), UI Wireframing (Salt), and Advanced Preprocessing (!function, !procedure, skinparam, styles). Use when asked to design architecture, draw UML diagrams, create database ERD, generate Gantt charts, or document system designs.
---

# PlantUML Architect — Master System Architecture & Modeling Engine

> **PlantUML Architect** là engine mô hình hóa kiến trúc phần mềm và đặc tả hệ thống toàn diện, kế thừa 100% tinh hoa từ tài liệu chuẩn mực *PlantUML Language Reference Guide* (607 trang). Engine biến mọi yêu cầu bằng ngôn ngữ tự nhiên thành mã biểu đồ chuẩn mực (Diagrams-as-Code), hỗ trợ xuất định dạng vector sắc nét, nhúng hoàn hảo vào tài liệu kỹ thuật, đồ án đại học Việt Nam, báo cáo kiến trúc C4 và tài liệu API.

---

## 🏛️ NGUYÊN TẮC THIẾT KẾ BIỂU ĐỒ CHUẨN MỰC (Architectural Principles)

1. **Chuẩn hóa cú pháp (Syntax Modernity):**
   - Luôn sử dụng cú pháp mới nhất (ví dụ: cú pháp Activity Diagram mới với `start/stop`, `repeat/while`, `switch/case`, `kill/detach` thay thế cú pháp legacy cũ).
   - Sử dụng Information Engineering (IE) Crow's Foot cho sơ đồ Database ERD.
2. **Thẩm mỹ cấp doanh nghiệp (Brand-Grade Visuals):**
   - Loại bỏ giao diện mặc định lỗi thời màu vàng/đỏ. Áp dụng styling hiện đại, bảng màu trung tính, font chữ thanh lịch (`Roboto`, `Segoe UI`, `Helvetica`), bo góc mềm mại, độ tương phản cao, tối ưu cho cả in ấn giấy trắng lẫn hiển thị màn hình.
3. **Phân cấp kiến trúc rõ ràng (Hierarchy & Modularity):**
   - Phân định rõ ràng giữa ranh giới hệ thống (System Boundaries), dịch vụ nội bộ (Internal Containers) và dịch vụ vệ tinh bên ngoài (External Systems).

---

## 📐 10 PHÂN HỆ BIỂU ĐỒ CHỦ LỰC (Diagram Catalog)

### 1. Biểu Đồ Tuần Tự Nâng Cao (Advanced Sequence Diagram)
* **Phạm vi:** Luồng xác thực OAuth2/JWT, Microservices call chain, Webhook, thanh toán ngân hàng, luồng xử lý bất đồng bộ (Message Queue / Event-Driven).
* **Kỹ thuật chuyên sâu:**
  - Tự động đánh số bước: `autonumber "<b>[00]</b>"`
  - Phân nhóm điều kiện: `alt/else` (thành công / thất bại), `opt` (tùy chọn), `loop` (thử lại / retry), `par` (xử lý song song).
  - Quản lý vòng đời Lifeline: Kích hoạt chính xác với `activate` / `deactivate`, hoặc cú pháp rút gọn `++` / `--` / `**` (khởi tạo) / `!!` (hủy bỏ).
  - Đánh dấu neo thời gian (`anchor`) và ghi chú trễ (`... 5 phút sau ...`).
  - Hộp ghi chú trên nhiều đối tượng (`note over Alice, Bob #LightBlue`).

```plantuml
@startuml
!theme plain
autonumber "<b>[00]</b>"
skinparam BoxPadding 10
skinparam ParticipantPadding 10

box "Client Side" #EFF6FF
actor "Sinh Viên / User" as User
participant "Web Browser (Vite/React)" as UI
end box

box "Backend & Core Services" #F0FDF4
participant "API Gateway (Laravel)" as API
participant "Auth Service (JWT)" as Auth
database "MySQL (qlsukien)" as DB
end box

User -> UI: Nhập Email & Mật khẩu
activate UI
UI -> API: POST /api/login {email, password}
activate API
API -> Auth: Xác thực thông tin đăng nhập
activate Auth
Auth -> DB: Query User WHERE email = ?
activate DB
DB --> Auth: Record User + Password Hash
deactivate DB

alt Xác thực thành công
    Auth --> API: Generate JWT Token (Access + Refresh)
    API --> UI: HTTP 200 OK {token, user_profile}
    UI --> User: Chuyển hướng vào Dashboard
else Mật khẩu không chính xác
    Auth --> API: Authentication Exception
    deactivate Auth
    API --> UI: HTTP 401 Unauthorized {message: "Sai thông tin"}
    deactivate API
    UI --> User: Hiển thị thông báo lỗi đỏ
    deactivate UI
end
@enduml
```

---

### 2. Kiến Trúc Doanh Nghiệp Chuẩn C4 Model (C4-PlantUML)
* **Tích hợp sẵn qua Standard Library (`!include <C4/C4_Container>`):**
  - **Level 1 - System Context:** Người dùng, Hệ sinh thái chính, Các cổng thanh toán (VNPay/Momo), Mail Service (SendGrid).
  - **Level 2 - Container Diagram:** Web App, Mobile App, Backend API, Database, Redis Cache, Queue Worker.
  - **Level 3 - Component Diagram:** Controller, Service Layer, Repository, Event Listener.

```plantuml
@startuml
!include <C4/C4_Container>
LAYOUT_WITH_LEGEND()

title Hệ Thống Quản Lý Sự Kiện Sinh Viên - Container Diagram (C4 Level 2)

Person(student, "Sinh Viên HUIT", "Đăng ký sự kiện, điểm danh vé QR")
Person(admin, "Ban Tổ Chức / Quản Trị", "Quản lý sự kiện, quét mã QR, duyệt báo cáo")

System_Boundary(c1, "EventHub Platform") {
    Container(spa, "Single Page App", "React / Blade UI", "Cung cấp giao diện tương tác người dùng")
    Container(api, "Backend API", "Laravel 11 PHP", "Xử lý logic đăng ký, vé QR, phân quyền Admin")
    ContainerDb(db, "Cơ Sở Dữ Liệu", "MySQL 8.4", "Lưu trữ sự kiện, thông tin vé, tài khoản sinh viên")
    ContainerDb(cache, "Cache & Session", "Redis", "Chống spam DoS F5, rate limiting, cache sự kiện hot")
}

System_Ext(mail, "Dịch Vụ Email", "SMTP / Google Mail", "Gửi email xác nhận vé và mã QR")
System_Ext(s3, "Cloud Storage", "Cloudinary / S3", "Lưu trữ banner và ảnh minh chứng sự kiện")

Rel(student, spa, "Sử dụng", "HTTPS")
Rel(admin, spa, "Quản trị", "HTTPS")
Rel(spa, api, "Gọi API", "JSON/HTTPS")
Rel(api, db, "Đọc/Ghi dữ liệu", "MySQL Protocol / Port 3306")
Rel(api, cache, "Truy vấn nhanh & Rate limit", "Redis Protocol")
Rel_Back(api, mail, "Kích hoạt gửi thư vé QR", "SMTP")
Rel(api, s3, "Tải lên / Lấy ảnh banner", "HTTPS")
@enduml
```

---

### 3. Sơ Đồ Thực Thể Cơ Sở Dữ Liệu ERD (Information Engineering Notation)
* **Ký hiệu Crow's Foot chuẩn:**
  - `||--||` (Một - Một bắt buộc)
  - `||--o{` (Một - Nhiều tùy chọn)
  - `}|--|{` (Nhiều - Nhiều)
* **Định dạng bảng:** Rõ ràng khóa chính (`PK`), khóa ngoại (`FK`), kiểu dữ liệu (`INT`, `VARCHAR`, `TIMESTAMP`), chỉ mục (`INDEX`).

```plantuml
@startuml
!theme plain
hide circle
skinparam linetype ortho

entity "users" as users {
  * id : BIGINT UNSIGNED <<PK>>
  --
  * name : VARCHAR(255)
  * email : VARCHAR(255) <<UNIQUE>>
  * password : VARCHAR(255)
  * role : ENUM('admin','user')
  is_locked : BOOLEAN
  created_at : TIMESTAMP
}

entity "categories" as categories {
  * id : BIGINT UNSIGNED <<PK>>
  --
  * name : VARCHAR(255)
  * slug : VARCHAR(255) <<UNIQUE>>
  description : TEXT
}

entity "events" as events {
  * id : BIGINT UNSIGNED <<PK>>
  --
  * category_id : BIGINT UNSIGNED <<FK>>
  * user_id : BIGINT UNSIGNED <<FK>>
  * title : VARCHAR(255)
  * start_time : DATETIME
  * end_time : DATETIME
  max_participants : INT
  status : ENUM('draft','published','ended')
}

entity "event_user" as event_user {
  * id : BIGINT UNSIGNED <<PK>>
  --
  * event_id : BIGINT UNSIGNED <<FK>>
  * user_id : BIGINT UNSIGNED <<FK>>
  * qr_code : VARCHAR(255) <<UNIQUE>>
  * status : ENUM('registered','checked_in','cancelled')
  checked_in_at : DATETIME
}

users ||--o{ events : "tạo / quản trị"
categories ||--o{ events : "phân loại"
users ||--o{ event_user : "đăng ký"
events ||--o{ event_user : "có người tham dự"
@enduml
```

---

### 4. Biểu Đồ Hoạt Động Cú Pháp Mới (Activity Diagram New Syntax)
* **Cú pháp hiện đại:** `start`, `stop`, `if (...) then (...) elseif (...) else (...) endif`, `switch (...) case (...) endswitch`, `fork / fork again / end fork` (xử lý song song), `kill / detach` (ngắt luồng bất thường).

```plantuml
@startuml
!theme plain
skinparam ConditionEndStyle hline

start
:Người tham gia trình mã QR tại cửa sự kiện;
:Ban tổ chức quét mã bằng camera trên Web Admin;

if (Mã QR có hợp lệ trong hệ thống?) then (Hợp lệ)
    :Truy vấn bản ghi event_user theo qr_code;
    if (Trạng thái vé là gì?) then (registered)
        :Cập nhật status = 'checked_in';
        :Ghi nhận thời gian checked_in_at = NOW();
        :Phát âm thanh bíp thông báo thành công;
        #LightGreen:Hiển thị thẻ xanh: "Điểm danh thành công!";
    else (checked_in)
        #Orange:Hiển thị cảnh báo vàng: "Vé này đã được điểm danh trước đó!";
    endif
else (Không hợp lệ / Giả mạo)
    #Tomato:Hiển thị thông báo đỏ: "Mã QR không tồn tại!";
    kill
endif

stop
@enduml
```

---

### 5. Biểu Đồ Lớp Hướng Đối Tượng (Class Diagram)
* Đầy đủ tính năng OOP: Tính kế thừa (`<|--`), hiện thực interface (`<|..`), quan hệ kết tập (`o--`), quan hệ hợp thành (`*--`).
* Hiển thị visibility: `+ public`, `- private`, `# protected`, `~ package`.

---

### 6. Biểu Đồ Tiến Độ Dự Án (Gantt Chart & WBS)
* Tự động chuyển đổi lộ trình trong `ROADMAP.md` thành Biểu đồ Gantt trực quan:
  - Ràng buộc: `[Task B] starts at [Task A]'s end`
  - Đánh dấu mốc: `[Sprint 1 Release] happens at [Task A]'s end`
  - Phân màu tiến độ: `[Thiết kế DB] is colored in Green/Yellow/Red`

```plantuml
@gantt
!theme plain
language vi
Project starts 2026-11-01

[Khởi tạo dự án & Cài đặt môi trường] lasts 3 days
[Thiết kế CSDL & Viết Migration] lasts 5 days
[Khởi tạo dự án & Cài đặt môi trường] -> [Thiết kế CSDL & Viết Migration]

[Lập trình API Xác thực & Phân quyền] lasts 7 days
[Thiết kế CSDL & Viết Migration] -> [Lập trình API Xác thực & Phân quyền]

[Xây dựng giao diện Web (React/Tailwind)] lasts 10 days
[Thiết kế CSDL & Viết Migration] -> [Xây dựng giao diện Web (React/Tailwind)]

[Tích hợp Quét mã QR & Điểm danh] lasts 6 days
[Lập trình API Xác thực & Phân quyền] -> [Tích hợp Quét mã QR & Điểm danh]
[Xây dựng giao diện Web (React/Tailwind)] -> [Tích hợp Quét mã QR & Điểm danh]

[Nghiệm thu Sprint 1] happens at [Tích hợp Quét mã QR & Điểm danh]'s end
@endgantt
```

---

### 7. Kiến Trúc Hạ Tầng Mạng & Cloud (AWS, Azure, GCP, Kubernetes, nwdiag)
* Tích hợp bộ thư viện chính hãng:
  - `!include <awslib/AWSCommon>` (EC2, S3, RDS, Lambda, VPC)
  - `!include <azure/AzureCommon>`
  - `!include <kubernetes/k8s-sprites-unlabeled-full>`
* Vẽ sơ đồ mạng máy tính với `nwdiag`: Cấu hình dải mạng `192.168.1.0/24`, `10.0.0.0/16`, gắn IP chi tiết cho Web Server, DB Server, Firewall.

---

### 8. Phác Thảo Giao Diện Nhanh (Salt Wireframe Mockup)
* Dựng nhanh bố cục màn hình (menu, bảng, ô nhập, nút bấm) chỉ bằng text thô để duyệt ý tưởng trước khi viết code CSS:

```plantuml
@startsalt
{+
  {* File | Edit | View | Help }
  {/ <b>Trang Chủ | Quản Lý Sự Kiện | Thống Kê | Người Dùng }
  {
    Tìm kiếm sự kiện: | "Nhập tên sự kiện..." | [ Tìm Kiếm ]
    Chuyên mục: | ^Tất cả chuyên mục^Công nghệ^Kỹ năng^Thể thao^
  }
  [X] Chỉ hiện sự kiện còn chỗ trống
  ---
  {#
    . | Tiêu Đề Sự Kiện | Ngày Diễn Ra | Số Chỗ | Thao Tác
    1 | Hội thảo AI & Web3 | 15/11/2026 | 120/150 | [ Chi Tiết ]
    2 | Giải Chạy HUIT Run | 20/11/2026 | 500/500 | [ Đã Hết Chỗ ]
    3 | Workshop Python FastAPI | 25/11/2026 | 45/60 | [ Chi Tiết ]
  }
  [<< Trang trước] | [ Trang kế tiếp >>]
}
@endsalt
```

---

## 🚀 QUY TRÌNH TỰ ĐỘNG HÓA VÀ XUẤT ẢNH (Rendering Workflow)

1. **Xuất mã nguồn PlantUML sạch sẽ (`.puml` / `.plantuml`):** Luôn bắt đầu bằng `@startuml` (hoặc `@gantt`, `@startsalt`) và kết thúc bằng `@enduml`.
2. **Biên dịch ra định dạng ảnh vector:**
   - Dùng Java / PlantUML CLI: `java -jar plantuml.jar -tsvg diagram.puml` (tạo file vector `.svg` siêu nét) hoặc `-tpng` (độ phân giải cao 300dpi cho in ấn).
3. **Tích hợp tài liệu Word (chuẩn `vietnam-student-thesis`):**
   - Đảm bảo biểu đồ có caption chuẩn (ví dụ: *Hình 3.2: Biểu đồ tuần tự chức năng Điểm danh QR*), căn giữa trang, chiều rộng tối đa 16.0cm, font chữ đồng bộ Times New Roman 11-13pt.
