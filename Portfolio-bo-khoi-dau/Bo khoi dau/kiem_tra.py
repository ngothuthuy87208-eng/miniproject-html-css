"""Mini project Session 13 - kiểm trang Portfolio (portfolio/index.html, portfolio/css/style.css, portfolio/images/ và hai tệp viết tay).
    python kiem_tra.py                           kiểm portfolio/index.html
    python kiem_tra.py duong/dan/index.html      kiểm dự án khác
Script đọc mã ĐÚNG NHƯ ĐÃ VIẾT và xét tệp CSS ở từng bề rộng 390, 768, 1024, 1280 px (quy tắc gốc cộng các khối @media có tác dụng).
Script không thay trình kiểm W3C và trình duyệt: số cột thật, vùng chạm thật, thanh cuộn ngang, phông thật xem bằng DevTools.
Nội dung (tên, giới thiệu, kỹ năng, dự án, ảnh) là của bạn: script không so câu chữ, chỉ kiểm cấu trúc, tên lớp, số lượng theo bản thiết kế.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss, DanhSachPhong, Dem, Vien
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục Bo khoi dau.")

NEN, CHU, NGOC, NHAT, TRANG, VIEN, VIEN_O, PHU, NEN_NHAN, CHU_NHAN, NEN_CHAN, CHU_CHAN, CAM = (
    "#f7f6f2", "#1d2b2a", "#0b6e65", "#e1f0ec", "#ffffff", "#d5dfdb", "#7d8c88", "#52605d", "#fde9d6", "#7a3f0c", "#1d2b2a",
    "#e6eeec", "#f4a259")
BANG_MAU = (NEN, CHU, NGOC, NHAT, TRANG, VIEN, VIEN_O, PHU, NEN_NHAN, CHU_NHAN, NEN_CHAN, CHU_CHAN, CAM)
KHONG = ("0", "0px")
# bề rộng vùng nội dung của lưới (px) ở từng bề rộng khung nhìn, theo bản thiết kế: đệm hai bên 16px, từ 768 px 32px, tối đa 1152px
NOI_DUNG = {390: 358, 768: 704, 1024: 960, 1280: 1088}
k = BaiKiemCss(__file__, "Mini project Session 13 - Portfolio", mac_dinh="portfolio/index.html")

k.nhom("Thư mục và trang HTML")
k.co_tep("css/style.css", "Có tệp css/style.css")
k.co_tep("images/anh-dai-dien.png", "Có ảnh giới thiệu images/anh-dai-dien.png (ảnh của bạn hoặc hình vẽ có sẵn)",
         "Ảnh giới thiệu đặt tên anh-dai-dien.png trong thư mục images; thay ảnh thì giữ tên tệp hoặc sửa src.")
k.ten_tep_du_an()
k.bo_khung()
k._ghi("portfolio" in (k.trang.tim("title")[0].chu().lower() if k.trang.tim("title") else ""),
       "Tiêu đề trang theo mẫu \"Tên của bạn - Portfolio\"", ["Thẻ title chưa có chữ Portfolio."])
k.the_viewport_s11()
k.lien_ket_css()
k.google_fonts({"Lexend": [700], "Be Vietnam Pro": [400, 700]}, "Nhúng Google Fonts: Lexend 700; Be Vietnam Pro 400, 700; có kết nối trước",
               preconnect=True)
k.dong_the()
k.long_nhau()
k.khong_dung_s05(cho_phep=("minlength",))
k.khong_css_trong_trang()
k.head_dung_cho()

k.nhom("Cấu trúc ngữ nghĩa (Phần A, AI-0)")
k.vung("header", "Một phần đầu trang header là con trực tiếp của body", chua=("nav",))
k.vung("main", "Một main là con trực tiếp của body")
k.vung("footer", "Một chân trang footer là con trực tiếp của body")
k.mot_main()
k.khong_div_thay_vung_s13()
k.co_phan_tu("header.site-header .header-inner a.logo", 1, "Phần đầu trang: logo là liên kết lớp logo trong div.header-inner")
k.nav_co_lien_ket("Thanh điều hướng nav.main-nav có danh sách ít nhất 3 liên kết tới các mục trong trang", so_it_nhat=3)
k.lien_ket_trong_trang()
for lop, id_, ten in (("hero", "gioi-thieu", "Giới thiệu"), ("skills", "ky-nang", "Kỹ năng"), ("projects", "du-an", "Dự án"),
                      ("contact", "lien-he", "Liên hệ")):
    k.co_phan_tu(f"main > section.{lop}", 1, f"Mục {ten}: section lớp {lop}, id=\"{id_}\", là con trực tiếp của main")
    k._ghi(any(n.tt.get("id") == id_ for n in k.trang.tim("section") if lop in n.tt.get("class", "").split()),
           f"Mục {ten} có id=\"{id_}\" (đích của liên kết trong menu)", [f"section.{lop} chưa có id=\"{id_}\"."])
k.dan_y(so_h2_it_nhat=3)
k._ghi(len(k.trang.tim("h1")) == 1 and bool(k.trang.tim("h1")) and bool(k.trang.tim("h1")[0].to_tien("section")),
       "Đúng một h1, nằm trong mục Giới thiệu", [f"Trang có {len(k.trang.tim('h1'))} h1."])
k.section_co_tieu_de()
k.co_phan_tu(".hero-inner > img.hero-image", 1, "Giới thiệu: ảnh img.hero-image là con trực tiếp của div.hero-inner")
k.co_phan_tu(".hero-inner > .hero-text", 1, "Giới thiệu: phần chữ div.hero-text là con trực tiếp của div.hero-inner")
k.co_phan_tu(".hero-actions .button-primary", 1, "Giới thiệu: có nút chính (liên kết lớp button-primary) trong div.hero-actions")
k.co_phan_tu(".hero-actions .button-secondary", 1, "Giới thiệu: có nút phụ (liên kết lớp button-secondary) trong div.hero-actions")
k.co_lop("skill-item", "Kỹ năng: đúng 6 mục li.skill-item trong ul.skill-list", the="li", so=6)
k.hop_linh_hoat(".skill-list", "Kỹ năng: ul.skill-list là hộp linh hoạt, xuống dòng, chứa đúng 6 li.skill-item",
                mong={"flex-wrap": "wrap"}, con="li.skill-item", so_con=6)
k.co_lop("project-card", "Dự án: đúng 4 thẻ article.project-card", the="article", so=4)
k.hop_linh_hoat(".project-list", "Dự án: div.project-list là hộp linh hoạt, xuống dòng, chứa đúng 4 article.project-card",
                mong={"flex-wrap": "wrap"}, con="article.project-card", so_con=4)
k.co_phan_tu("article.project-card h3.project-name", 4, "Mỗi thẻ dự án có tên dự án h3.project-name")
k.co_phan_tu("article.project-card img.project-image", 4, "Mỗi thẻ dự án có ảnh img.project-image")
k.co_phan_tu("article.project-card a.project-link", 4, "Mỗi thẻ dự án có liên kết a.project-link")
k.moi_anh_va_lien_ket()
k.anh_giu_cho_s11()
k.ten_lop_quy_uoc()

k.nhom("Biểu mẫu liên hệ (Phần A, AI-0)")
k.bieu_mau("Biểu mẫu form.contact-form: action=\"/lien-he\", method=\"post\" (không gửi đi đâu thật)", action="/lien-he", method="post")
k.co_phan_tu(".contact-layout > form.contact-form", 1, "Biểu mẫu là con trực tiếp của div.contact-layout, cạnh div.contact-info")
k.o_trong_bieu_mau()
k.moi_o_co_nhan()
k.moi_o_co_name()
k.quy_uoc_id_name()
k.o_nhap("ho_ten", "Ô Họ tên: kiểu text, bắt buộc", kieu="text", bat_buoc=True)
k.o_thuoc_tinh("ho_ten", "Ô Họ tên: minlength 2, maxlength 60", {"minlength": "2", "maxlength": "60"})
k.o_nhap("email", "Ô Thư điện tử: kiểu email, bắt buộc", kieu="email", bat_buoc=True)
k.o_nhap("so_dien_thoai", "Ô Số điện thoại: kiểu tel, không bắt buộc, pattern 10 chữ số bắt đầu bằng 0", kieu="tel", bat_buoc=False,
         khop_mau=(["0912345678", "0300000000"], ["912345678", "09123456789", "0912 345 678", "abc"]))
k.o_nhap("loi_nhan", "Ô Lời nhắn: vùng văn bản textarea, bắt buộc", kieu="textarea", bat_buoc=True)
k.o_thuoc_tinh("loi_nhan", "Ô Lời nhắn: minlength 10, maxlength 500", {"minlength": "10", "maxlength": "500"})
k.nut("submit", "", "Có nút gửi (button type=\"submit\")")

k.nhom("Ưu tiên điện thoại trước, hai điểm ngắt")
k.uu_tien_dien_thoai_s11(it_nhat=2)
k.diem_ngat_s11()
k.co_khoi_s11("Có đúng hai khối @media (min-width: 768px) và @media (min-width: 1024px)", cac_min=(768, 1024))
k.thu_tu_truy_van_s11()
k.khoi_sau_goc_s11()

k.nhom("Bố cục chung (Phần A, AI-0)")
k.quy_tac_khoi_s12(None, "*", {"box-sizing": "border-box"}, "Quy tắc gốc *: box-sizing border-box")
k.quy_tac_khoi_s12(None, "img", {"max-width": "100%", "height": "auto"}, "Quy tắc gốc img: max-width 100%, height auto")
k.quy_tac_khoi_s12(None, "body", {"margin": KHONG, "font-family": DanhSachPhong("Be Vietnam Pro", "sans-serif"), "font-size": "1rem",
                                  "line-height": "1.6", "color": CHU, "background-color": NEN},
                   "Quy tắc gốc body: lề 0, Be Vietnam Pro 1rem, dòng cao 1.6, chữ chính, nền trang")
k.quy_tac_nhom(["h1", "h2", "h3"], {"font-family": DanhSachPhong("Lexend", "sans-serif"), "color": NGOC}, "Tiêu đề h1, h2, h3: Lexend, xanh ngọc")
k.quy_tac_khoi_s12(None, ".container", {"max-width": "1152px", "padding": Dem("0 16px")},
                   "Quy tắc gốc .container: rộng tối đa 1152px, đệm 0 16px")
k.quy_tac_khoi_s12(768, ".container", {"padding": Dem("0 32px")}, "Khối 768 px: .container đệm 0 32px")
for w, huong in ((390, "column"), (768, "row"), (1024, "row"), (1280, "row")):
    with k.be_rong(w):
        k.hop_linh_hoat(".header-inner", f"Ở {w} px phần đầu trang: hộp linh hoạt xếp {'dọc (logo trên, menu dưới)' if huong == 'column' else 'ngang'}",
                        mong={"flex-direction": huong}, con=("a.logo", "nav.main-nav"), so_con=2)
        k.hop_linh_hoat(".hero-inner", f"Ở {w} px Giới thiệu: hộp linh hoạt xếp {'dọc (ảnh trên, chữ dưới)' if huong == 'column' else 'ngang (ảnh trái, chữ phải)'}",
                        mong={"flex-direction": huong}, con=("img.hero-image", "div.hero-text"), so_con=2)
        k.hop_linh_hoat(".footer-inner", f"Ở {w} px chân trang: hộp linh hoạt xếp {'dọc' if huong == 'column' else 'ngang'}",
                        mong={"flex-direction": huong})
for w, huong in ((390, "column"), (768, "column"), (1024, "row"), (1280, "row")):
    with k.be_rong(w):
        k.hop_linh_hoat(".contact-layout", f"Ở {w} px .contact-layout: thông tin và biểu mẫu xếp {'dọc' if huong == 'column' else 'ngang'}",
                        mong={"flex-direction": huong}, con=("div.contact-info", "form.contact-form"), so_con=2)
k.hop_linh_hoat(".main-nav ul", "Menu: danh sách là hộp linh hoạt xếp ngang, xuống dòng khi hết chỗ, khoảng cách 8px",
                mong={"flex-wrap": "wrap", "gap": "8px"})
k.hop_linh_hoat(".hero-actions", "Hai nút của Giới thiệu: hộp linh hoạt, xuống dòng khi hết chỗ, khoảng cách 12px",
                mong={"flex-wrap": "wrap", "gap": "12px"})
k.uoc_so_moi_dong_s11(".skill-list", ".skill-item", "Ước theo mã: 2, 3, 6, 6 kỹ năng mỗi dòng ở 390, 768, 1024, 1280 px (khoảng cách 12px)",
                      {w: (NOI_DUNG[w], n) for w, n in ((390, 2), (768, 3), (1024, 6), (1280, 6))})
k.uoc_so_moi_dong_s11(".project-list", ".project-card", "Ước theo mã: 1, 2, 4, 4 thẻ dự án mỗi dòng ở 390, 768, 1024, 1280 px (khoảng cách 24px)",
                      {w: (NOI_DUNG[w], n) for w, n in ((390, 1), (768, 2), (1024, 4), (1280, 4))})
with k.be_rong(390):
    k.phan_tu_co_gian(".skill-item", "Thẻ kỹ năng có hệ số giãn từ 1 (cùng dòng rộng bằng nhau, lấp kín hàng)", so=6)
    k.phan_tu_co_gian(".project-card", "Thẻ dự án có hệ số giãn từ 1 (cùng dòng rộng bằng nhau, lấp kín hàng)", so=4)
k.khong_dat_thuoc_tinh(".project-card", ["width", "margin", "margin-right", "margin-left"], "Thẻ dự án không có bề rộng cố định, không có lề",
                       "Khoảng cách giữa các thẻ đặt bằng gap ở .project-list.")
k.be_rong_co_dinh_s13()

k.nhom("Biểu mẫu và chân trang (Phần B, AI-2)")
k.kieu_thang_s10(".form-field input", {"display": "block", "width": "100%"}, "Ô nhập: khối, rộng 100% vùng biểu mẫu", so=3)
k.kieu_thang_s10(".form-field label", {"display": "block"}, "Nhãn nằm riêng một dòng phía trên ô (display: block)", so=4)
for chon, ten in ((".main-nav a", "liên kết menu"), (".button-primary", "nút chính (cả nút Gửi lời nhắn)"),
                  (".button-secondary", "nút phụ"), (".project-link", "nút Xem dự án"), (".footer-link", "liên kết Lên đầu trang"),
                  (".form-field input", "ô nhập")):
    k.vung_cham_s12(chon, f"Vùng chạm của {ten} cao từ 44 px ở cả bốn bề rộng (ước trên mã)")

k.nhom("Màu, phông, quy tắc chung của tệp CSS")
k.kiem_tep_css_s13()
k.mau_hex()
k.mau_trong_bang_s13(BANG_MAU)
k.phong_dung_ma_nhung()
k.phong_co_du_phong()
for chon in (".main-nav a", ".button-primary", ".button-secondary", ".project-link", ".skill-note", ".project-tags li",
             ".site-footer p", ".footer-link", ".section-intro"):
    k.tuong_phan_quy_tac(chon, 4.5, f"Chữ {chon} đạt tương phản từ 4,5 : 1 (ước lượng trên mã)")

k.nhom("Hai tệp viết tay nộp kèm")
k.lua_chon_ky_thuat_s13()
k.nhat_ky_ai_s13()
k.ket_luan()
