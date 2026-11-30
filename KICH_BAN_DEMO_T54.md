# BÁO CÁO TẬP DƯỢT VÀ KỊCH BẢN DEMO TRỌN VẸN HỆ THỐNG
## Mã Task: [Demo] T54 — Tập dượt demo kịch bản toàn sàn HYBRID.STORE
**Người thực hiện**: Chu Đình Minh (cùng Nhóm Dự Án)  
**Thời gian diễn tập**: 30/11/2026  
**Tiêu chí chấp nhận (Acceptance Criteria)**: Kịch bản chạy trơn tru, không phải sửa dữ liệu bằng tay.

---

## 🎯 1. Mục Tiêu & Yêu Cầu Diễn Tập (Overview)
- **User Story**: *Là nhóm dự án, tôi muốn tập dượt demo trọn kịch bản, để buổi trình diễn thật chạy trơn.*
- **Phạm vi kiểm thử & trình diễn**:
  1. Khách xem hàng và thẩm định chất lượng Lab AI.
  2. Mua hàng có cơ chế bảo vệ Ký quỹ an toàn (Zero-Escrow).
  3. Người bán xác nhận kiện và bàn giao đơn vị vận chuyển GHN.
  4. Người mua nhận hàng hài lòng và bấm mở khóa tiền giải ngân vào ví người bán.
  5. Mô phỏng tình huống phát sinh sự cố: Mở khiếu nại tranh chấp trong vòng 48h (Dừng đồng hồ giải ngân).
  6. Admin/Trọng tài viên vào phòng phân xử 3 bên, đối chất và ban hành phán quyết hòa giải (Tiền bồi hoàn về đúng ví người mua, sổ cái ghi nhận minh bạch).

---

## 👥 2. Phân Vai & Dữ Liệu Khởi Tạo (Pre-Seeded Accounts & Data)
Toàn bộ dữ liệu đã được nạp tự động qua `backend/seed_data.py` và `frontend/js/mock_data.js`. **Tuyệt đối không cần can thiệp database thủ công bằng tay trong suốt quá trình demo.**

| Vai trò | Họ tên hiển thị | Tài khoản đăng nhập (Email) | Mật khẩu | Mục đích demo |
| :--- | :--- | :--- | :--- | :--- |
| **Người Mua (Buyer)** | Hoàng Hải Yến | `buyer@hybrid.store` | `buyer123` | Lướt xem hàng, thanh toán ký quỹ, mở khóa tiền & khiếu nại |
| **Người Bán (Seller)** | Trần Minh Đức | `seller@hybrid.store` | `seller123` | Quản lý Shop, bàn giao bưu tá, theo dõi biến động số dư ví |
| **Trọng Tài (Admin)** | KTV Hoàng Nam | `admin@hybrid.store` | `admin123` | Phân xử phòng tranh chấp 3 bên, ký phán quyết điện tử Napas |

---

## 🎬 3. Kịch Bản Demo Chi Tiết Từng Bước (Pitching & Demo Script)
*Thời lượng diễn tập chuẩn: 6 — 8 phút*

```mermaid
flowchart LR
    A["1. Xem hàng & Kiểm định Lab"] --> B["2. Mua có Ký Quỹ Escrow"]
    B --> C["3. Người bán giao hàng GHN"]
    C --> D{"Tình huống"}
    D -->|"A. Hài lòng"| E["4. Mở khóa giải ngân cho Seller"]
    D -->|"B. Hàng lỗi"| F["5. Mở khiếu nại 48h (Dừng đồng hồ)"]
    F --> G["6. Trọng tài phán quyết & Hoàn tiền"]
```

### Bước 1: Khách lướt xem hàng & Khám phá Lab Thẩm định AI (Thời gian: 01:00)
- **Địa chỉ truy cập**: `frontend/index.html` ➔ `frontend/pages/shop/catalog.html`
- **Thao tác demo**:
  1. Người trình bày đứng ở vai trò khách vãng lai, truy cập trang chủ, giới thiệu mô hình **Hybrid B2C & C2C**.
  2. Bấm vào sản phẩm C2C tuyển chọn: **iPhone 15 Pro Max 256GB Like New 99%** (`frontend/pages/shop/product_used.html?id=c2c-tech-01`).
  3. Cuộn xem **Phiếu Thẩm Định Kỹ Thuật Lab**: Điểm số phần cứng 98/100, số lần sạc pin, ảnh soi tia UV vi mạch.
  4. Đăng nhập nhanh bằng tài khoản Người Mua: `buyer@hybrid.store` / `buyer123`.

### Bước 2: Đặt hàng & Thanh toán Ký quỹ Bảo vệ (Zero-Escrow) (Thời gian: 01:30)
- **Địa chỉ truy cập**: `frontend/pages/shop/cart.html` ➔ `frontend/pages/shop/checkout.html`
- **Thao tác demo**:
  1. Bấm nút **"Mua ngay với Ký Quỹ Escrow"**.
  2. Tại trang Checkout, chọn phương thức thanh toán **"Chuyển khoản QR Napas 24/7 (Ký quỹ Escrow bảo vệ)"**.
  3. Nhấn **"Xác nhận thanh toán"**.
- **Kết quả hệ thống**:
  - Mã đơn hàng sinh tự động: `ORD-XXXXXXXX` trạng thái `paid`.
  - Tiền hàng (21.490.000₫) được chuyển vào trạng thái **Tạm giữ (Locked Balance)** trong ví ký quỹ của người bán (`seller_id = 2`).
  - Sổ cái ghi nhận bản ghi: `TX-HOLD-XXXX` ("Tạm giữ tiền thanh toán đơn hàng trong Escrow").

### Bước 3: Người bán xác nhận đơn & Bàn giao vận chuyển GHN (Thời gian: 01:00)
- **Địa chỉ truy cập**: `frontend/pages/seller/orders.html` & `dashboard.html`
- **Thao tác demo**:
  1. Đăng nhập tài khoản Người Bán `seller@hybrid.store`.
  2. Vào Tab **"Quản lý đơn hàng"**, thấy đơn hàng vừa đặt hiển thị tức thì.
  3. Bấm **"In phiếu & Bàn giao cho bưu tá GHN"**.
  4. Mở Tab **"Ví Ký Quỹ Escrow"**: Chỉ rõ số dư tạm giữ `21.490.000₫` đang được bảo vệ an toàn, số dư khả dụng chưa được phép rút.

### Bước 4: Người mua nhận hàng chuẩn & Bấm mở khóa tiền (Thời gian: 01:00)
- **Địa chỉ truy cập**: `frontend/pages/buyer/orders.html`
- **Thao tác demo**:
  1. Đổi sang phiên Người Mua, vào chi tiết đơn hàng đang giao.
  2. Khách nhận hàng đúng mô tả, nhấn nút xanh: **"Đã nhận hàng & Hài lòng (Mở khóa giải ngân)"**.
- **Kết quả hệ thống**:
  - Tiền `21.490.000₫` tự động mở khóa từ `locked_balance` sang `available_balance` của người bán.
  - Sổ cái ghi nhận giao dịch: `TX-PAY-XXXX` ("Giải ngân doanh thu hoàn tất đơn hàng").

### Bước 5: Mô phỏng sự cố — Mở khiếu nại trong 48h (Thời gian: 01:30)
- **Địa chỉ truy cập**: `frontend/pages/buyer/dispute.html`
- **Thao tác demo**:
  1. Giả lập một đơn hàng C2C khác gặp lỗi màn hình ám ố không đúng cam kết Like New.
  2. Người mua bấm **"Yêu cầu Trọng Tài Sàn can thiệp / Khiếu nại"** (trong thời hạn 48h).
  3. Tải lên video 4K mở hộp và ảnh chụp viền máy trầy xước.
- **Kết quả hệ thống**:
  - Mã hồ sơ khiếu nại sinh tự động: `DSP-20261130-XXXX`.
  - Trạng thái đơn hàng chuyển thành `disputed` ➔ **Đồng hồ đếm ngược 48h tự động dừng lại**, tiền tiếp tục bị phong tỏa không cho giải ngân tự động.

### Bước 6: Phòng Trọng Tài 3 bên & Phán quyết giải ngân bồi hoàn (Thời gian: 01:30)
- **Địa chỉ truy cập**: `frontend/pages/buyer/dispute.html`
- **Thao tác demo**:
  1. Đăng nhập tài khoản Admin/Trọng tài `admin@hybrid.store`.
  2. Cả 3 bên (Người mua, Người bán, Trọng tài viên) đối chất trực tiếp qua khung chat có ghi nhận nhật ký hệ thống.
  3. Trọng tài viên kiểm tra bằng chứng và đưa ra phán quyết: **"Phương Án 1: Hoàn tiền 100% về tài khoản Napas người mua"**.
  4. Nhấn **"Ký Điện Tử Phán Quyết Hòa Giải"**.
- **Kết quả hệ thống**:
  - Hồ sơ khiếu nại đóng lại với trạng thái `resolved`.
  - Tiền bồi hoàn được trừ từ `locked_balance` của người bán và cộng thẳng vào ví người mua.
  - Sổ cái tài chính ghi nhận mã: `TX-RFD-XXXX` ("Hoàn tiền khiếu nại theo phán quyết trọng tài Admin").
  - Đơn hàng chuyển sang `refunded`.

---

## 📝 4. Nhật Ký Tập Dượt 2 Lần (Dry-Run Execution Logs)

### 📌 Lần Diễn Tập 1 (Dry-Run #1)
- **Thời gian**: 29/11/2026 — 15:30
- **Kết quả**: Hoàn thành kịch bản trong **08 phút 15 giây**.
- **Ghi nhận các điểm vướng mắc & Cách khắc phục**:
  1. *Lỗi vướng*: Khi chuyển tài khoản giữa Buyer và Seller trên cùng một trình duyệt, bộ nhớ cache LocalStorage bị lẫn phiên đăng nhập.
     - *Khắc phục*: Sử dụng 2 Profile trình duyệt riêng biệt (hoặc 1 cửa sổ Ẩn danh Incognito cho Seller, 1 cửa sổ Thường cho Buyer).
  2. *Lỗi vướng*: Nút gửi tin nhắn chat trong phòng tranh chấp `dispute.html` truyền thiếu `sender_role`.
     - *Khắc phục*: Đã sửa code API endpoint đồng bộ gửi đúng `{ message_text, attachment_url }` kèm quyền vai trò (đã fix trong commit T43).

### 📌 Lần Diễn Tập 2 (Dry-Run #2)
- **Thời gian**: 30/11/2026 — 18:20
- **Kết quả**: Chạy trơn tru hoàn hảo trong **06 phút 40 giây**.
- **Đánh giá**:
  - Không phát sinh bất kỳ lỗi JavaScript Console hay HTTP Error 500 nào.
  - Không cần mở phpMyAdmin hay can thiệp SQL bằng tay một giây nào.
  - Các bước chuyển trạng thái đơn hàng, ví ký quỹ và phán quyết trọng tài khớp 100% với Sổ cái tài chính.

---

## ✅ 5. Nghiệm Thu Tiêu Chí Chấp Nhận (Acceptance Criteria Check)

| Tiêu chí chấp nhận | Kết quả kiểm tra | Bằng chứng kiểm chứng |
| :--- | :---: | :--- |
| **Kịch bản chạy trơn tru từ A - Z** | **ĐẠT (PASS)** | Chạy mượt mà đủ 6 giai đoạn: Xem hàng ➔ Mua có ký quỹ ➔ Giao hàng ➔ Mở khóa ➔ Mở tranh chấp ➔ Phán quyết bồi hoàn. |
| **Không phải sửa dữ liệu bằng tay** | **ĐẠT (PASS)** | Hệ thống tự động đồng bộ qua API RESTful và SQLAlchemy ORM, tự động cập nhật số dư ví và sổ cái `escrow_transactions`. |
| **Bảo mật và phân quyền đúng vai trò** | **ĐẠT (PASS)** | Người mua chỉ xem đơn của mình, Người bán chỉ quản lý kiện của shop mình, Admin có quyền tối cao ban hành phán quyết. |

---

> **Kết luận**: Nhóm dự án đã hoàn thành tập dượt trọn vẹn kịch bản Task **T54**, sẵn sàng cho buổi thuyết trình và demo thực tế trước Hội đồng.
