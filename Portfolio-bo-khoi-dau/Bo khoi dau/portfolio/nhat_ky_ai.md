# Nhật ký làm việc với AI (giữ - sửa - loại bỏ)

Mức AI: AI-2 cho phần B (khối Liên hệ, biểu mẫu, chân trang) và phần C (Nâng cao). Mỗi đoạn mã AI viết mà bạn đưa vào trang là một dòng.
Quyết định chỉ ghi một trong ba chữ: Giữ, Sửa, Loại bỏ. Bằng chứng là thông báo của script, của trình kiểm W3C, hoặc số đo ở một bề rộng cụ thể
(ví dụ "390 px: ô nhập rộng 316 px, cao 47,6 px"). Cần ít nhất 3 dòng, trong đó ít nhất 1 dòng Sửa hoặc Loại bỏ.

| Đoạn mã AI viết | Quyết định | Lý do | Bằng chứng |
|---|---|---|---|
| Bố cục `.contact-layout` (xếp dọc trên điện thoại, chia ngang tỷ lệ 1 : 2 từ 1024 px bằng `flex: 1` và `flex: 2`) | Giữ | Đáp ứng đúng yêu cầu bản vẽ: thông tin liên hệ và biểu mẫu giãn theo tỷ lệ 1 : 2 ở màn hình máy tính, không bị tràn khung. | Ở 1280 px: `.contact-info` rộng khoảng 332,7 px và `.contact-form` rộng khoảng 707,3 px, khớp số đo bản vẽ. |
| Ô nhập liệu `.form-field input` và `textarea` có `border: 1px solid #7d8c88` và `padding: 10px 12px` | Giữ | Đảm bảo vùng chạm lớn hơn 44 px (tiêu chí WCAG 2.1 2.5.5) và độ tương phản đường viền đạt trên 3 : 1 trên nền trắng. | Ở 390 px: ô nhập cao 47,6 px, `textarea` cao 160 px; độ tương phản viền `#7d8c88` trên `#ffffff` đạt 3,51 : 1. |
| Thuộc tính `margin-top: auto` trên `.project-link` kết hợp `display: flex; flex-direction: column` trên `.project-card` | Sửa | Ban đầu nếu chỉ thêm `margin-top: auto` mà thẻ cha `.project-card` chưa là flex container dọc thì nút "Xem dự án" không bị đẩy xuống đáy. Mình đã kiểm tra và giữ cấu trúc flex dọc cho `.project-card`. | Ở 1024 px: khi tên dự án dài xuống 2 dòng, 4 nút "Xem dự án" vẫn nằm thẳng hàng sát đáy thẻ. |
| Phần CSS mặc định cho `html { scroll-behavior: smooth; }` và `resize: vertical;` cho `textarea` | Giữ | Giúp thao tác bấm "Lên đầu trang" và các liên kết menu mượt mà hơn, đồng thời ngăn người dùng kéo ngang vùng văn bản làm vỡ bố cục biểu mẫu. | Kiểm tra cuộn trang mượt và kéo góc `textarea` ở 390 px không tạo thanh cuộn ngang. |

## Câu lệnh đã gửi AI

Bạn là lập trình viên frontend. Hãy dựng index.html và css/style.css cho trang Portfolio cá nhân theo đúng thiet_ke.md (gồm cả phần Nâng cao: khối section.journey#hanh-trinh và nút .project-link thẳng hàng sát đáy thẻ).

Ràng buộc bắt buộc:

Giữ nguyên toàn bộ tên lớp, ID, bảng màu, phông chữ (Lexend, Be Vietnam Pro) và vùng chạm >= 44px.

Viết CSS theo Mobile-First: quy tắc gốc cho 390px, sau đó @media (min-width: 768px), cuối cùng @media (min-width: 1024px).

Không dùng JS, không tạo thanh cuộn ngang từ 320px đến 1400px.

Thay nội dung mẫu bằng thông tin của tôi: [tên, nghề nghiệp, 6 kỹ năng, 4 dự án, email/link, ảnh].

Sau khi viết xong, liệt kê ngắn gọn các điểm dễ trượt khi chấm tự động (tên lớp, độ tương phản, flex ở từng breakpoint).
