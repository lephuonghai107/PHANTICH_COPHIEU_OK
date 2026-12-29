# Chuẩn trình bày chung — mọi mã cổ phiếu (chốt 29/12/2026)

Chuẩn chung áp cho mọi báo cáo phân tích cổ phiếu ASEANSC Research. Điểm riêng của từng mã nằm ở `docs/ma-co-phieu/<MÃ>.md` (mục lục: `docs/ma-co-phieu/README.md`); khi file từng mã khác chuẩn chung ở điểm đã nêu rõ, áp file từng mã. Chuẩn này hợp nhất chuẩn mẫu DHC 38 trang và chuẩn trình bày chốt từ mẫu BCM 45 trang ngày 29/12/2026.

## 0. Đầu vào bắt buộc trước khi phân tích

Thông tin, dữ liệu trích xuất, brief và giọng văn theo mã lấy từ repo [vn-equity-report-intelligence](https://github.com/lephuonghai107/vn-equity-report-intelligence) trước khi viết bất kỳ dòng phân tích nào: chạy `python scripts/lay_thong_tin_co_phieu.py <MÃ> --pipeline` ở gốc repo này (hoặc đọc tay `knowledge/<MÃ>/BRIEF.md`, `knowledge/<MÃ>/VOICE_PROFILE.md`, `knowledge/VOICE_PROFILE_TONG.md`, `knowledge/<MÃ>/reports/*.json`, `knowledge/index.json` trong repo đầu vào). Thiếu mã/dữ kiện cũ thì sinh mới bằng pipeline/crawl của repo đầu vào, không bỏ qua. Giá mục tiêu/khuyến nghị trích xuất chỉ là khoảng tham chiếu đối soát với mô hình nhà, không chép thành quan điểm nhà, không nêu tên công ty chứng khoán nguồn trên slide; giọng văn học được là cách lập luận, không sao chép nguyên văn, chuẩn wording mục 6 luôn thắng thói quen đo được. Chi tiết: `TICH_HOP_DU_LIEU_GIONG_VAN.md` và `../AGENTS.md`.

## 1. Flow chương mục chuẩn

Thứ tự cố định, không đảo chương:

1. Bìa
2. Trang 2 — Tóm tắt đầu tư
3. Mục lục
4. Giới thiệu doanh nghiệp
5. Cơ cấu sở hữu
6. Mô hình kinh doanh
7. Hệ sinh thái
8. Chuỗi giá trị
9. Vị thế ngành và cạnh tranh
10. Tình hình tài chính
11. Triển vọng và dự phóng
12. Luận điểm đầu tư
13. Định giá và khuyến nghị
14. Rủi ro và kiểm chứng (phần riêng)
15. Phụ lục
16. Thông tin liên hệ và khuyến cáo — không in số trang

Nhãn chương ở đầu mỗi trang khớp flow này; mục lục khớp số trang in thật sau mọi lần tách/thêm slide.

## 2. Trang 2 — Tóm tắt đầu tư

- Không tiêu đề kết luận ở đầu trang; không đồ thị trên trang 2.
- Góc trái: bảng thông tin cổ phiếu (mã/sàn, thị giá và ngày chốt, giá mục tiêu, chỉ số định giá, khối lượng cổ phiếu, vốn hóa, thanh khoản bình quân, cổ đông lớn, cổ tức) và khối quan điểm/khuyến nghị ngay dưới bảng.
- Cột phải theo đúng thứ tự: khuyến nghị đầu tư → luận điểm đầu tư → bảng dự phóng kết quả kinh doanh ở dưới cùng, kèm tăng/giảm so với cùng kỳ (YoY).
- Luận điểm viết sâu, hướng tích cực, mỗi luận điểm đậm cụm dẫn và kèm số; không note đếm luận điểm kiểu "sáu luận điểm đầu tư".
- Không thang biến động giá trị mỗi cổ phiếu, không đồ thị giá chế từ mốc rời rạc; thiếu chuỗi giá từng phiên thì không vẽ đồ thị giá.
- Bố cục giãn đều chiều cao trang, không thưa đầu trang hay nửa dưới.

## 3. Mục lục

- Mỗi dòng mục lục là kết luận tường minh hướng tích cực kèm số, không câu hỏi đầu tư, không nhãn chủ đề vô tri.
- Mục tóm tắt đầu tư chỉ ghi tên mục và số trang; không ghi dòng tài sản gộp/giá mục tiêu ở mục này.
- Liên kết mục lục đúng trang đích; kiểm chứng đích đến từng liên kết, không chỉ đếm số liên kết.

## 4. Logo ASEAN Securities

- Dùng đúng ảnh logo người dùng cung cấp, không tự vẽ lại, không sửa nội dung logo, giữ đúng tỷ lệ gốc, không kéo méo.
- Trang bìa: logo hòa trực tiếp vào background, không hộp nền trắng bo góc quanh logo; đặt ở vùng nền sáng hoặc xử lý tương phản mờ dần để logo rõ mà không lệch tông nền.
- Đầu trang nội dung: logo ở góc phải trên, kích thước vừa phải, sắc nét, hài hòa nền trang; trang liên hệ dùng logo lớn ở đầu trang.
- Rà soát toàn bộ trang không sót logo cũ.

## 5. Đồ thị

- Hai đồ thị mỗi trang phân tích, cân đối cùng khung, liên quan trực tiếp chủ đề slide; đồ thị thứ hai không vẽ lại đồ thị thứ nhất.
- Đồ thị bị co nhỏ quá mức (nhãn/chữ khó đọc, mất cân đối với phần phân tích) thì tách phần phân tích + đồ thị đó sang slide mới riêng, đồ thị giãn đủ lớn; trang gốc cân lại bố cục không thưa; đánh số trang và cập nhật mục lục.
- Trình bày theo chuỗi thời gian thay vì một thời điểm mỗi khi mô hình/dữ liệu có chuỗi năm: doanh thu, lợi nhuận, EPS, ROE, dòng tiền, bàn giao, thu tiền, nợ vay, cổ tức liên doanh, giá trị sổ sách, bội số định giá theo năm... Cột dự phóng gạch chéo, ghi rõ năm trên trục, dự phóng và kết quả kinh doanh kèm YoY.
- Chỉ giữ dạng một thời điểm cho nội dung bản chất tại ngày chốt: cơ cấu sở hữu, thành phần/cầu nối định giá, thang giá trị tại ngày định giá.
- Đồ thị không viền panel, không fill thanh tiêu đề, tiêu đề đồ thị đen đậm trên nền trắng; nhãn không bị cắt, không đè nhau, không đè chân trang.
- Không so sánh trực tiếp chỉ tiêu khác hệ quy chiếu/đơn vị; muốn so sánh phải quy đổi cùng thước đo và trình bày phép tính.

## 6. Wording và nội dung phân tích

- Tiêu đề mỗi slide là kết luận của slide: dễ hiểu, hướng tích cực, mang insight và cơ sở số liệu cho kết luận, không nhãn chủ đề chung chung. Riêng trang 2 tóm tắt đầu tư không có tiêu đề kết luận (mục 2).
- Phần phân tích wording chuyên nghiệp, chuyên sâu, nhiều insight lồng tự nhiên trong đoạn văn, hướng tích cực nhất quán; bold chỉ cụm dẫn đầu chính, không bold rải rác.
- Rủi ro trình bày riêng ở chương rủi ro/kiểm chứng, không đưa câu rủi ro/cảnh báo lẫn vào trang phân tích hay trang luận điểm.
- Bỏ chữ nhỏ ghi chú/caveat/chú thích phương pháp ở cuối slide và dưới đồ thị; bỏ note diễn giải/hướng dẫn đọc; không dải note fill dưới tiêu đề, kết luận là chữ thường lồng trong phân tích trên nền trắng.
- Báo cáo là sản phẩm hoàn chỉnh: không nhãn nội bộ, trạng thái phê duyệt, QA, thuật ngữ Anh khó hiểu; ngôn ngữ tiếng Việt tự nhiên, câu trọn ý.

## 7. Số liệu khóa và mô hình

- Giữ nguyên số liệu, quan điểm và giá mục tiêu đã khóa của báo cáo gốc; số bổ sung cho chuỗi thời gian phải khớp mô hình nguồn, ghi rõ năm/cơ sở trên đồ thị.
- Số trong mô hình lệch số khóa của báo cáo ở cùng chỉ tiêu: giữ số khóa trên slide, báo lệch riêng ngoài báo cáo để người dùng quyết, không tự đổi số khóa, không trộn nhánh mô hình.
- Không bịa chuỗi số; chỉ vẽ những năm mô hình/dữ liệu thật sự có.

## 8. Phong cách và bố cục

- Institutional Research Editorial xanh đậm #014012/#075225, vàng #A6832C/#BC9C22 trên nền trắng, 16:9, ảnh sắc nét khổ lớn.
- Đoạn phân tích sâu phía trên, căn đều, insight lồng tự nhiên không gắn nhãn; hai đồ thị liên quan phía dưới, đa dạng dạng, chuỗi thời gian dài, cột dự phóng gạch chéo.
- Hạn chế badge/chip/card; mật độ đến từ hình lớn, chữ sâu, đồ thị. Một ý chính mỗi trang; lưới căn chỉnh nhất quán; chữ đủ lớn dễ đọc, không nhồi; khoảng trống có chủ đích, không nửa dưới trống.
- Cơ cấu cổ đông: đồ thị tròn + tỷ lệ từng cổ đông + kỳ dữ liệu. Hệ sinh thái: sơ đồ tổ chức công ty con/liên kết + tỷ lệ, vai trò, vốn. Slide thời gian/lộ trình dùng dòng thời gian kèm chi tiết từng mốc thay bảng.

## 9. Kiểm tra trước bàn giao

- Xem trực quan toàn bộ trang ở khổ thật: không mất chữ, không chồng chữ, không chữ đè đồ thị/chân trang, hai đồ thị cân đối, nhãn đọc rõ.
- Quét toàn văn: không còn note diễn giải, ghi chú nhỏ cuối slide, nhãn nội bộ, thuật ngữ cấm.
- Mục lục khớp số trang in thật, trang cuối không số trang, logo mới ở mọi trang.
