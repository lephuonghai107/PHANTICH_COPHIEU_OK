# Checklist nghiệm thu báo cáo

Chuẩn chung: `docs/CHUAN_CHUNG.md`; điểm riêng mã đang làm: `docs/ma-co-phieu/<MÃ>.md`; đầu vào: `docs/TICH_HOP_DU_LIEU_GIONG_VAN.md`.

Đầu vào từ vn-equity-report-intelligence (trước khi viết):
- [ ] Đã lấy gói đầu vào của mã (`scripts/lay_thong_tin_co_phieu.py <MÃ> --pipeline` hoặc đọc tay brief/giọng/dữ liệu trích xuất); ngày gom và ngày báo cáo nguồn mới nhất đã ghi ở hồ sơ làm việc ngoài báo cáo
- [ ] Đã đọc `BRIEF.md` + `VOICE_PROFILE.md` của mã + `VOICE_PROFILE_TONG.md`; giọng viết khớp hồ sơ (kết luận có số, chuỗi nhân quả, mật độ số), không sao chép nguyên văn nguồn
- [ ] Khoảng giá mục tiêu/khuyến nghị/dự phóng trích xuất đã đối soát với mô hình nhà; độ lệch giải thích được bằng giả định, không chép quan điểm nguồn
- [ ] Thiếu dữ kiện trong brief/JSON đã bổ sung từ báo cáo tài chính/công bố thông tin/mô hình nhà, hoặc ghi rõ còn mở ngoài báo cáo; không bịa số, trường trống không thành số 0
- [ ] Không nêu tên công ty chứng khoán nguồn, không note truy vết nguồn trên slide

Trình bày đầu ra:
- [ ] Bìa sạch, không note/badge, khuyến nghị và vùng giá rõ
- [ ] Trang 2 đúng format mẫu, phân tích sâu hướng tích cực
- [ ] Mục lục đủ chương, dòng kết luận, liên kết đúng trang
- [ ] Cổ đông đồ thị tròn từng tỷ lệ; hệ sinh thái sơ đồ tổ chức kèm tỷ lệ
- [ ] Hiệu quả kinh doanh doanh thu + lợi nhuận cùng đồ thị, kỳ mới nhất
- [ ] Mọi slide hai đồ thị liên quan, không lặp, không trộn thang
- [ ] Dự phóng/KQKD kèm so sánh cùng kỳ
- [ ] Slide thời gian là dòng thời gian chi tiết
- [ ] Luận điểm đồng bộ tích cực; rủi ro phần riêng infographic ngưỡng
- [ ] Định giá cầu nối rõ, không vẽ EPS và giá cùng trục gây mất dữ liệu
- [ ] Không chữ đè, không thuật ngữ Anh, không note nội bộ
- [ ] PDF, ảnh 4K, bookmark, lớp chữ đã kiểm
- [ ] Flow đúng chuẩn chung và file riêng của mã: giới thiệu → cơ cấu sở hữu → mô hình kinh doanh → hệ sinh thái → chuỗi giá trị → vị thế ngành → tài chính → dự phóng → luận điểm → định giá → rủi ro riêng → phụ lục
- [ ] Trang 2 không tiêu đề, không đồ thị; thông tin cổ phiếu + quan điểm góc trái; khuyến nghị → luận điểm → bảng dự phóng YoY dưới cùng; không thang giá trị, không note đếm luận điểm
- [ ] Mục lục kết luận tích cực có số, mục tóm tắt không dòng tài sản gộp/giá mục tiêu, khớp số trang
- [ ] Logo đúng ảnh người dùng cung cấp; bìa hòa background không hộp trắng; đầu trang góc phải đúng tỷ lệ; không sót logo cũ
- [ ] Đồ thị co nhỏ đã tách sang slide mới; hai đồ thị cân đối, dự phóng gạch chéo
- [ ] Đồ thị chuỗi thời gian khi mô hình có chuỗi năm; một thời điểm chỉ cơ cấu sở hữu/cầu nối định giá
- [ ] Không chữ nhỏ ghi chú/caveat cuối slide, không note diễn giải, không dải fill dưới tiêu đề
- [ ] Số khóa giữ nguyên; lệch số mô hình đã báo riêng ngoài báo cáo
- [ ] Đã đối chiếu file chuẩn riêng của mã trong `docs/ma-co-phieu/` trước khi dựng

Riêng mã ngân hàng (gói tri thức 30/12/2026):
- [ ] Đã đọc `knowledge/ngan-hang/` theo thứ tự README của gói; phân tầng độ mới T1–T4 đã áp, dự báo kỳ cũ không làm dự phóng hiện tại
- [ ] Cổng dữ liệu ngân hàng đủ mục (tín dụng/hạn mức, CASA, NIM, thu ngoài lãi, CIR, NPL/bao phủ/dự phòng, CAR/tăng vốn, cầu nối LNST, P/B–ROE–Ke) hoặc mục thiếu ghi rõ ngoài báo cáo
- [ ] EPS/BVPS/giá mục tiêu đã điều chỉnh cổ tức cổ phiếu/phát hành; định giá nêu BVPS năm nào, P/B mục tiêu, Ke, ROE bền vững, độ nhạy biến số quyết định
- [ ] Giọng văn đạt hồ sơ đo được (≥3/4 câu có số, kết luận–bằng chứng–cơ chế–hệ quả–ngưỡng), không tên CTCK nguồn trên slide, số `[không chắc]` không vào sản phẩm
