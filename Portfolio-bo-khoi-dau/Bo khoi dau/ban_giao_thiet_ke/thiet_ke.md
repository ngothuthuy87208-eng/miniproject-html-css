# Bản bàn giao thiết kế: trang Portfolio cá nhân

Bản này đóng vai tệp bàn giao của người thiết kế (như phần bàn giao thiết kế đã học ở môn IT-103). Bản vẽ là Portfolio của một nhân vật hư cấu, **Tạ Ngọc Diệp**, sinh viên năm nhất đang học làm giao diện web. Cả lớp dùng chung bản vẽ này: bạn dựng **đúng bố cục, màu, phông, cỡ chữ, khoảng cách, bo góc** của bản vẽ, và **thay nội dung** (tên, giới thiệu, kỹ năng, dự án, ảnh) bằng của mình. Tên, trường, địa chỉ thư, dự án trong bản vẽ đều là hư cấu.

Bản vẽ có ba khung: điện thoại 390 px (khung gốc), máy tính bảng 768 px, máy tính 1280 px. Khung máy tính áp dụng từ 1024 px. Hai khung lớn chỉ ghi **điều thay đổi** so với khung trước nó; người dựng trang viết theo đúng thứ tự đó: quy tắc gốc cho điện thoại, rồi `@media (min-width: 768px)`, rồi `@media (min-width: 1024px)`.

## 1. Ảnh của bản vẽ

Chụp toàn trang từ trang tham chiếu bằng trình duyệt nhân Chromium 157 (HeadlessChrome 157.0.8080.0), chế độ giả lập điện thoại, ngày 20/11/2026:

| Tệp | Khung | Kích thước ảnh |
|---|---|---|
| `anh/thiet-ke-390.png` | Điện thoại | 390 x 4278 px |
| `anh/thiet-ke-768.png` | Máy tính bảng | 768 x 3023 px |
| `anh/thiet-ke-1280.png` | Máy tính | 1280 x 2343 px |
| `anh/thiet-ke-nang-cao-390.png`, `anh/thiet-ke-nang-cao-1280.png` | Phần Nâng cao (khối Hành trình học) | 390 x 4910 px, 1280 x 2621 px |

Chiều cao khung chỉ để tham khảo: nội dung của bạn dài ngắn khác thì trang cao khác. Thứ cần giống là **bố cục**: vùng nào nằm trên vùng nào, khối nào nằm cạnh khối nào, mỗi dòng mấy thẻ, khoảng cách và màu.

## 2. Bảng màu

| Tên màu | Mã | Dùng cho |
|---|---|---|
| Nền trang | `#f7f6f2` | nền cả trang, nền mục Giới thiệu và Dự án, nền biểu mẫu |
| Chữ chính | `#1d2b2a` | chữ thân bài, dòng nghề nghiệp ở Giới thiệu, nhãn ô nhập, chữ trong ô |
| Xanh ngọc (màu chính) | `#0b6e65` | logo, tiêu đề, chữ liên kết menu, nền nút chính, viền và chữ nút phụ, chữ nút Xem dự án |
| Xanh ngọc nhạt | `#e1f0ec` | nền mục Kỹ năng, nền liên kết menu, nền nút Xem dự án |
| Trắng | `#ffffff` | nền phần đầu trang, thẻ kỹ năng, thẻ dự án, mục Liên hệ, ô nhập, nút phụ; chữ nút chính |
| Viền | `#d5dfdb` | viền dưới phần đầu trang, viền thẻ, viền khung biểu mẫu |
| Viền ô nhập | `#7d8c88` | viền ô nhập và vùng văn bản |
| Chữ phụ | `#52605d` | đoạn giới thiệu, dòng mô tả dưới tiêu đề mục, ghi chú kỹ năng, mô tả dự án, dòng gợi ý của biểu mẫu |
| Nền nhãn | `#fde9d6` | nền nhãn công nghệ của dự án |
| Chữ nhãn | `#7a3f0c` | chữ nhãn công nghệ |
| Nền chân trang | `#1d2b2a` | nền chân trang |
| Chữ chân trang | `#e6eeec` | chữ thường ở chân trang |
| Cam mơ | `#f4a259` | liên kết "Lên đầu trang" ở chân trang |

Tỷ lệ tương phản tính theo W3C (cách tính của Session 05 Lesson 02):

| Chữ | Nền | Tỷ lệ |
|---|---|---|
| Chữ chính | Nền trang | 13,57 : 1 |
| Xanh ngọc | Nền trang / Trắng / Xanh ngọc nhạt | 5,66 / 6,12 / 5,21 : 1 |
| Trắng | Xanh ngọc | 6,12 : 1 |
| Chữ phụ | Trắng / Nền trang / Xanh ngọc nhạt | 6,58 / 6,09 / 5,60 : 1 |
| Chữ nhãn | Nền nhãn | 7,00 : 1 |
| Chữ chân trang / Cam mơ | Nền chân trang | 12,44 / 7,10 : 1 |
| Viền ô nhập (không phải chữ) | Trắng | 3,51 : 1 (WCAG 2.1 tiêu chí 1.4.11 cần từ 3 : 1 cho đường viền của ô) |

## 3. Phông và cỡ chữ

Google Fonts, cả hai có bộ ký tự tiếng Việt. Mã nhúng đã có sẵn trong `portfolio/index.html` của bộ khởi đầu (nhúng đúng ba kiểu chữ):

| Họ phông | Độ đậm | Dùng cho | Danh sách phông dự phòng |
|---|---|---|---|
| Lexend | 700 | logo, `h1`, `h2`, `h3` | `Lexend, Arial, sans-serif` |
| Be Vietnam Pro | 400, 700 | mọi chữ còn lại, kể cả ô nhập và nút gửi | `'Be Vietnam Pro', Arial, sans-serif` |

| Kiểu chữ (tên kiểu trong bản vẽ) | Cỡ | Dòng cao | Độ đậm | Từ 768 px |
|---|---|---|---|---|
| Body | 1rem (16px) | 1.6 (25,6px) | 400 | |
| Logo | 1.25rem (20px) | 1.6 | 700 | |
| H1 (tên ở Giới thiệu) | 2rem (32px) | 1.25 | 700 | 2.5rem (40px) |
| Section Title (`h2`) | 1.5rem (24px) | 1.3 | 700 | 1.75rem (28px) |
| Hero Role | 1.125rem (18px) | 1.6 | 700 | |
| Card Title (`h3` dự án) | 1.125rem (18px) | 1.3 | 700 | |
| Skill Name (`h3` kỹ năng) | 1.0625rem (17px) | 1.3 | 700 | |
| Project Desc | 0.9375rem (15px) | 1.6 | 400 | |
| Small (ghi chú kỹ năng, gợi ý biểu mẫu, bản quyền) | 0.875rem (14px) | 1.6 | 400 | |
| Tag (nhãn công nghệ) | 0.8125rem (13px) | 1.6 | 700 | |

## 4. Lưới, khoảng cách, bo góc, vùng chạm

- **Vùng nội dung (Container)**: rộng tối đa **1152px**, nằm giữa màn hình, đệm trái phải **16px** (điện thoại), **32px** từ 768 px. Nền của từng mục trải hết bề ngang; chỉ phần nội dung dừng ở 1152px. Bề rộng vùng nội dung đo được: 358 px ở 390, 704 px ở 768, 960 px ở 1024, 1088 px ở 1280 (bắt đầu ở 96 px).
- Thang khoảng cách: 4, 8, 12, 16, 24, 32, 48, 64 (px). Khoảng cách giữa các phần tử trong một hàng hay một cột là **Gap** của khung Auto Layout, ghi bằng `gap` ở phần tử cha.
- Bo góc: 8px (nút, liên kết menu, ô nhập, ảnh dự án), 12px (thẻ, khung biểu mẫu, nhãn), 24px (ảnh giới thiệu).
- **Vùng chạm** của logo, liên kết menu, mọi nút, liên kết "Lên đầu trang", ô nhập: cao và rộng **từ 44 px** ở mọi bề rộng (WCAG 2.1 tiêu chí 2.5.5, như Session 12). Liên kết dạng khối với chữ 1rem, dòng cao 1.6, đệm trên dưới 10px cao 10 + 25,6 + 10 = 45,6 px.
- Ảnh luôn co theo hộp chứa, giữ tỷ lệ. Ảnh giới thiệu vuông (tệp 480 x 480); ảnh dự án 16 : 10 (tệp 480 x 300), rộng bằng vùng nội dung của thẻ.
- Trên mọi bề rộng từ 320 px đến 1400 px, trang không có thanh cuộn ngang.

## 5. Khung điện thoại 390 px (quy tắc gốc)

Cột "Tên lớp" là tên lớp CSS bắt buộc dùng (script và bộ chấm đọc theo tên này). Cột "Auto Layout" ghi cách xếp của khung trong Figma; người dựng trang đổi sang Flexbox. Ô trống: giữ kiểu kế thừa hoặc kiểu của trình duyệt. Mọi phần tử dùng `box-sizing: border-box`.

| Tên khối (lớp trong Figma) | Thẻ, tên lớp | Auto Layout | Kích thước, đệm | Kiểu |
|---|---|---|---|---|
| Site Header | `header.site-header` | | đệm 8px trên, 12px dưới | nền Trắng, viền dưới 1px Viền |
| Header Inner | `div.container.header-inner` | **dọc**, căn trái; Gap 4 | | |
| Logo | `a.logo` | | khối, đệm 10px 0 (cao 52 px) | Logo, Xanh ngọc, bỏ gạch chân |
| Main Nav | `nav.main-nav` > `ul` | **ngang**, xuống dòng khi hết chỗ; Gap 8 | lề 0, đệm 0, bỏ dấu đầu dòng | |
| Nav Link | `.main-nav a` | | khối, đệm 10px 14px, bo góc 8px (cao 45,6 px) | 700, Xanh ngọc trên Xanh ngọc nhạt, bỏ gạch chân |
| Hero | `section.hero#gioi-thieu` | | đệm 40px 0 | (nền trang) |
| Hero Inner | `div.container.hero-inner` | **dọc**, căn trái; Gap 24 | | |
| Hero Image | `img.hero-image` | | rộng **160px**, bo góc 24px | |
| Hero Text | `div.hero-text` | | | |
| Kicker | `p.hero-kicker` | | lề 0 | 700, Xanh ngọc |
| Name | `h1` | | lề 0 0 8px | H1 |
| Role | `p.hero-role` | | lề 0 0 16px | Hero Role, Chữ chính |
| Intro | `p.hero-intro` | | lề 0 0 24px | Chữ phụ |
| Hero Actions | `div.hero-actions` | **ngang**, xuống dòng; Gap 12 | | |
| Button Primary | `a.button-primary` (cả nút Gửi của biểu mẫu) | | khối, đệm 10px 20px, viền 2px Xanh ngọc, bo góc 8px (cao 49,6 px) | 700, dòng cao 1.6, Trắng trên Xanh ngọc, bỏ gạch chân |
| Button Secondary | `a.button-secondary` | | như Button Primary | 700, Xanh ngọc trên Trắng |
| Skills | `section.skills#ky-nang` | | đệm 48px 0 | nền Xanh ngọc nhạt |
| Section Title | `h2.section-title` | | lề 0 0 8px | Section Title |
| Section Intro | `p.section-intro` | | lề 0 0 24px | Chữ phụ |
| Skill List | `ul.skill-list` | **ngang**, xuống dòng; Gap 12 | lề 0, đệm 0, bỏ dấu đầu dòng | |
| Skill Item (x6) | `li.skill-item` | phần tử con giãn đều: **2 thẻ mỗi dòng** | đệm 16px, viền 1px Viền, bo góc 12px | nền Trắng |
| Skill Name / Skill Note | `h3.skill-name` / `p.skill-note` | | lề 0 0 4px / lề 0 | Skill Name / Small, Chữ phụ |
| Projects | `section.projects#du-an` | | đệm 48px 0 | (nền trang) |
| Project List | `div.project-list` | **ngang**, xuống dòng; Gap 24 | | |
| Project Card (x4) | `article.project-card` | phần tử con giãn đều: **1 thẻ mỗi dòng** | đệm 12px, viền 1px Viền, bo góc 12px | nền Trắng |
| Project Image | `img.project-image` | | khối, rộng 100% vùng nội dung thẻ, bo góc 8px | |
| Project Name | `h3.project-name` | | lề 12px 0 4px | Card Title |
| Project Desc | `p.project-desc` | | lề 0 0 12px | Project Desc, Chữ phụ |
| Project Tags | `ul.project-tags` > `li` | **ngang**, xuống dòng; Gap 8 | `ul`: lề 0 0 16px, đệm 0, bỏ dấu đầu dòng; `li`: đệm 2px 10px, bo góc 12px | Tag, Chữ nhãn trên Nền nhãn |
| Project Link | `a.project-link` | | khối, đệm 10px 16px, bo góc 8px (cao 45,6 px) | 700, căn giữa, Xanh ngọc trên Xanh ngọc nhạt, bỏ gạch chân |
| Contact | `section.contact#lien-he` | | đệm 48px 0 | nền Trắng |
| Contact Layout | `div.contact-layout` | **dọc**; Gap 24 | | |
| Contact Info | `div.contact-info` (đoạn văn, `ul.contact-list`) | | đoạn văn lề 0 0 16px; danh sách lề 0, đệm 0, bỏ dấu đầu dòng, mỗi mục lề 0 0 8px | liên kết 700, Xanh ngọc |
| Contact Form | `form.contact-form` | | đệm 20px, viền 1px Viền, bo góc 12px | nền Nền trang |
| Form Hint | `p.form-hint` | | lề 0 0 16px | Small, Chữ phụ |
| Form Field (x4) | `div.form-field` | | lề 0 0 16px | |
| Label | `.form-field label` | | khối, lề 0 0 6px | 700 |
| Input, Textarea | `.form-field input`, `.form-field textarea` | | khối, rộng 100%, đệm 10px 12px, viền 1px Viền ô nhập, bo góc 8px (ô cao 47,6 px; vùng văn bản cao 160px) | Be Vietnam Pro 1rem, dòng cao 1.6, Chữ chính trên Trắng |
| Site Footer | `footer.site-footer` | | đệm 16px 0 | Chữ chân trang trên Nền chân trang |
| Footer Inner | `div.container.footer-inner` | **dọc**; Gap 4 | | |
| Copyright | `p.copyright` | | lề 0 | Small |
| Back To Top | `a.footer-link` | | khối, đệm 10px 0 | 700, Cam mơ |

## 6. Khung máy tính bảng: thay đổi từ 768 px

| Khối | Thay đổi |
|---|---|
| Container | đệm trái phải 32px |
| Header Inner | **ngang**: logo sát trái, menu sát phải, căn giữa theo chiều dọc |
| Hero | đệm 64px 0 |
| Hero Inner | **ngang**: ảnh bên trái, chữ bên phải, căn giữa theo chiều dọc; Gap 48 |
| Hero Image | rộng **240px** |
| Hero Text | giãn lấp phần còn lại của hàng (`flex: 1`) |
| H1 | 2.5rem |
| Skills, Projects, Contact | đệm 64px 0 |
| Section Title | 1.75rem |
| Skill Item | **3 thẻ mỗi dòng** |
| Project Card | **2 thẻ mỗi dòng** |
| Footer Inner | **ngang**: dòng bản quyền sát trái, "Lên đầu trang" sát phải, căn giữa theo chiều dọc |

Khối Liên hệ vẫn xếp dọc (thông tin trên, biểu mẫu dưới).

## 7. Khung máy tính: thay đổi từ 1024 px

| Khối | Thay đổi |
|---|---|
| Hero Image | rộng **320px** |
| Skill Item | **6 thẻ một dòng** |
| Project Card | **4 thẻ một dòng** |
| Contact Layout | **ngang**, căn theo mép trên; Gap 48 |
| Contact Info, Contact Form | giãn theo tỷ lệ **1 : 2** (đo ở 1280 px: 332,7 px và 707,3 px) |

Ghi chú của người thiết kế:

- Số thẻ mỗi dòng là yêu cầu của bản vẽ; con số cụ thể (kích thước cơ sở bao nhiêu) là lựa chọn của người dựng trang và phải giải thích trong `lua_chon_ky_thuat.md`. Cùng một dòng các thẻ rộng bằng nhau và lấp kín hàng.
- Ở 1024 px, thẻ dự án rộng 222 px: tên dự án dài được xuống hai dòng; vì vậy nút "Xem dự án" của các thẻ có thể không thẳng hàng (phần Nâng cao sửa điều này).
- Phần đầu trang trên điện thoại cao 122,6 px (logo một dòng, ba liên kết menu một dòng). Có bốn liên kết thì menu xuống hai dòng, vẫn đúng thiết kế.

## 8. Phần Nâng cao (ảnh `thiet-ke-nang-cao-*.png`)

| Khối | Thẻ, tên lớp | Điện thoại | Từ 768 px | Từ 1024 px |
|---|---|---|---|---|
| Project Card | `article.project-card` | **dọc** (hộp linh hoạt); nút "Xem dự án" sát đáy thẻ | | nút của bốn thẻ thẳng hàng |
| Journey | `section.journey#hanh-trinh`, giữa Dự án và Liên hệ | đệm 48px 0 | | |
| Journey List | `ol.journey-list` | **dọc**; Gap 16; lề 0, đệm 0, bỏ số đầu dòng | | **ngang**, ba mốc rộng bằng nhau |
| Journey Item (x3) | `li.journey-item` (`p.journey-time`, `h3.journey-name`, `p.journey-note`) | đệm 16px, viền trái 4px Xanh ngọc, bo góc 8px, nền Trắng | | giãn đều (`flex: 1`) |
| Journey Time / Name / Note | | Small 700 Chữ nhãn, lề 0 / Card Title, lề 4px 0 / Chữ phụ, lề 0 | | |

Menu thêm liên kết "Hành trình" tới `#hanh-trinh`.

## 9. Nội dung trong bản vẽ (thay bằng của bạn)

| Vùng | Nội dung của Tạ Ngọc Diệp | Bạn thay bằng |
|---|---|---|
| Logo | Ngọc Diệp | tên gọi của bạn |
| Giới thiệu | "Xin chào, mình là" / Tạ Ngọc Diệp / "Sinh viên năm nhất, đang học làm giao diện web" / một đoạn 2-3 câu / nút "Xem dự án", "Liên hệ với mình" | tên, một dòng nghề nghiệp, đoạn giới thiệu của bạn |
| Ảnh giới thiệu | hình vẽ minh họa `images/anh-dai-dien.png` | giữ hình vẽ, hoặc ảnh của bạn (vuông, không bắt buộc dùng ảnh chân dung thật) |
| Kỹ năng (6) | HTML ngữ nghĩa, CSS thuần, Flexbox, Thiết kế đáp ứng, Đọc bản vẽ Figma, Làm việc cùng AI; mỗi kỹ năng một ghi chú ngắn | đúng 6 kỹ năng của bạn |
| Dự án (4) | Tiệm Bánh Mây Hồng, Câu lạc bộ Đọc Gió Nam, Thực đơn Quán Chè Sen Vàng, Lịch học nhóm Ba Lá; mỗi dự án ảnh, tên, một câu mô tả, 1-2 nhãn, nút "Xem dự án" (`https://example.com/...`) | đúng 4 trang bạn đã tự dựng (bài thực hành, bài về nhà, trang tự làm), ảnh chụp trang 16 : 10 hoặc ảnh có sẵn |
| Liên hệ | một đoạn, thư điện tử `ngocdiep@example.com`, trang mã nguồn `example.com/ngocdiep`; biểu mẫu 4 ô | thông tin bạn muốn công khai (được dùng địa chỉ `example.com`) |
| Chân trang | "Bản quyền 2026 Tạ Ngọc Diệp. Hình minh họa do mình tự vẽ." / "Lên đầu trang" | tên của bạn |

## 10. Dựng lại trên Figma

Để vẽ lại bản này trong Figma: tạo ba khung 390, 768, 1280 px; mỗi khối ở bảng mục 5 là một khung Auto Layout cùng tên lớp, hướng và Gap như cột "Auto Layout", đệm như cột "Kích thước, đệm"; Container là khung "Fill" có giới hạn rộng tối đa 1152 và đệm ngang 16 (32 ở hai khung lớn); các thẻ trong Skill List và Project List đặt "Fill container" chia đều theo số thẻ mỗi dòng của từng khung; màu và kiểu chữ đặt thành biến màu và kiểu chữ theo tên ở mục 2, 3. Số đo vị trí từng khối ở bốn bề rộng có trong `Tai lieu giang vien/kiem_tra/so_do_thiet_ke.json` (tài liệu giảng viên).
