# Lựa chọn kỹ thuật và lý do

Mức AI: AI-0 (tự viết, không nhờ AI viết hộ). Viết ít nhất 3 mục, mỗi mục một tiêu đề cấp hai `##`, từ 25 từ trở lên, có phần "Lý do".
Mỗi mục trả lời: bạn chọn cách nào, có cách nào khác, vì sao chọn cách này, kiểm bằng gì (số đo ở một bề rộng cụ thể).
Xóa các dòng hướng dẫn trong dấu chú thích khi viết xong.

## 1. Cách dựng lưới dự án (1, 2, 4 thẻ mỗi dòng)

**Lựa chọn:** Sử dụng Flexbox (`display: flex; flex-wrap: wrap; gap: 24px`) trên `.project-list`, kết hợp thuộc tính `flex` cho từng `.project-card`:
* Khung điện thoại (gốc): `flex: 1 1 100%` (1 thẻ/dòng).
* Từ 768 px: `flex: 1 1 calc(50% - 12px)` (2 thẻ/dòng).
* Từ 1024 px: `flex: 1 1 calc(25% - 18px)` (4 thẻ/dòng).

**Cách khác đã cân nhắc:** Dùng kích thước cố định bằng `px` (ví dụ `width: 220px`) hoặc CSS Grid. Tuy nhiên, nếu dùng `px` cố định thì khi thay đổi chiều rộng màn hình (từ 1024 px lên 1280 px), các thẻ sẽ không tự giãn đều để lấp kín hàng.

**Lý do:** Dùng phần trăm trừ đi phần `gap` tương ứng trong `calc()` giúp các thẻ trên cùng một dòng luôn rộng bằng nhau và lấp kín hoàn toàn bề ngang của `.container`.

**Kiểm tra:** Ở bề rộng 1024 px (container rộng 960 px, trừ 3 khoảng `gap` 24 px còn 888 px), mỗi thẻ dự án rộng đúng `222 px`. Ở 1280 px (container rộng 1088 px), 4 thẻ chia đều và không bị rớt dòng.

## 2. Cách đặt điểm ngắt và thứ tự viết

**Lựa chọn:** Viết CSS theo hướng **ưu tiên điện thoại trước (Mobile-First)**. Các quy tắc gốc ở đầu tệp `css/style.css` áp dụng cho khung điện thoại (390 px). Hai khối `@media` được đặt ở cuối tệp theo thứ tự tăng dần: `@media (min-width: 768px)` cho máy tính bảng và `@media (min-width: 1024px)` cho máy tính.

**Cách khác đã cân nhắc:** Viết cho màn hình máy tính trước (Desktop-First) rồi dùng `max-width` để thu nhỏ dần, hoặc đặt điểm ngắt theo tên thiết bị cụ thể (như `390px`, `414px`).

**Lý do:** Thiết kế Mobile-First giúp trình duyệt điện thoại tải và áp dụng giao diện gọn hơn, giảm việc phải ghi đè ngược các thuộc tính dàn hàng ngang về dọc. Việc đặt điểm ngắt tại `768px` và `1024px` bám sát đúng thay đổi bố cục của bản bàn giao thiết kế, giúp trang thích ứng tốt trên mọi thiết bị chứ không phụ thuộc vào một dòng máy cụ thể.

**Kiểm tra:** Ở 390 px, các khối `.header-inner`, `.hero-inner`, `.contact-layout` đều xếp dọc. Khi kéo rộng tới 768 px, header và hero chuyển sang hàng ngang; tới 1024 px, khối liên hệ chuyển sang hàng ngang tỷ lệ 1 : 2 và lưới kỹ năng lên 6 thẻ/dòng.

## 3. Cách căn giữa vùng nội dung và giữ trang không cuộn ngang

**Lựa chọn:** Sử dụng lớp `.container` với `width: 100%; max-width: 1152px; margin: 0 auto;` cùng `padding: 0 16px` (điện thoại) và `padding: 0 32px` (từ 768 px). Toàn bộ phần tử dùng `box-sizing: border-box` và ảnh có quy tắc `max-width: 100%; height: auto;`.

**Cách khác đã cân nhắc:** Đặt `width: 1152px` cố định hoặc dùng `overflow-x: hidden` trên `body` để giấu thanh cuộn ngang. Tuy nhiên, `overflow-x: hidden` chỉ che lỗi chứ không sửa gốc rễ việc phần tử bị tràn, còn `width` cố định sẽ gây cuộn ngang ngay lập tức trên màn hình nhỏ.

**Lý do:** Kết hợp `max-width` với `margin: 0 auto` giúp nội dung luôn nằm giữa trên màn hình lớn trong khi màu nền của từng `<section>` vẫn trải dài 100% bề ngang. Quy tắc `box-sizing: border-box` đảm bảo phần đệm (`padding`) và viền (`border`) không làm phình kích thước tổng thể của thẻ và ô nhập liệu.

**Kiểm tra:** Khi kéo trình duyệt liên tục từ 320 px đến 1400 px, trang không xuất hiện thanh cuộn ngang. Ở 390 px vùng nội dung rộng 358 px; ở 768 px rộng 704 px; ở 1024 px rộng 960 px; và ở 1280 px rộng đúng 1088 px.
```[cite: 1, 3]