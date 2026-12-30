# PHANTICH_COPHIEU_OK — ASEANSC Research Design System

Kho kỹ năng, ràng buộc thiết kế và quy trình tối ưu bố cục cho báo cáo phân tích cổ phiếu ASEANSC Research, chuẩn hoá từ mẫu báo cáo DHC 38 trang và mẫu BCM 45 trang. Chuẩn trình bày chia theo từng mã cổ phiếu: chuẩn chung dùng cho mọi mã, cộng file điểm riêng của từng mã.

## Đầu vào phân tích — tích hợp vn-equity-report-intelligence

Repo này là **chuẩn đầu ra**. Thông tin, dữ liệu trích xuất, brief và giọng văn theo từng mã lấy từ repo đầu vào [vn-equity-report-intelligence](https://github.com/lephuonghai107/vn-equity-report-intelligence) (tải báo cáo CafeF/Vietstock/28 CTCK, trích xuất, học giọng văn, gom brief). **Khi được yêu cầu phân tích một cổ phiếu, bắt buộc lấy đầu vào từ repo đó trước khi viết**: đọc `AGENTS.md`, chạy `python scripts/lay_thong_tin_co_phieu.py <MÃ> --pipeline` để gom gói `du_lieu_<MÃ>.md` (brief + giọng văn mã/tổng + dữ liệu trích xuất từng báo cáo), đối soát khoảng tham chiếu với mô hình nhà, viết theo giọng đã học, rồi trình bày theo chuẩn repo này. Quy trình đầy đủ: `docs/TICH_HOP_DU_LIEU_GIONG_VAN.md`; manifest máy đọc: `intelligence/source.json`; prompt giao việc copy-ready: `templates/PROMPT_PHAN_TICH_CO_PHIEU.md`. Giá mục tiêu/khuyến nghị trích xuất chỉ là tham chiếu đối soát, không nêu tên công ty chứng khoán nguồn trên báo cáo.

## Cấu trúc
- `AGENTS.md` — cổng vào cho AI: thứ tự bắt buộc khi phân tích một mã (lấy đầu vào → đối soát → viết theo giọng → trình bày → nghiệm thu).
- `docs/TICH_HOP_DU_LIEU_GIONG_VAN.md` — tích hợp đầu vào: lấy gì từ vn-equity-report-intelligence, quy trình, thứ tự ưu tiên số liệu, ranh giới.
- `intelligence/source.json` — manifest máy đọc trỏ tới repo đầu vào (đường dẫn brief/giọng/dữ liệu theo mã, lệnh sinh khi thiếu).
- `scripts/lay_thong_tin_co_phieu.py` (+ `.bat`/`.sh`) — clone/cập nhật repo đầu vào vào `.cache/`, gom gói dữ liệu một mã; `--pipeline` sinh dữ liệu khi thiếu.
- `templates/PROMPT_PHAN_TICH_CO_PHIEU.md` — prompt copy-ready giao việc phân tích một mã theo hệ hai repo.
- `skills/aseansc-research-design/SKILL.md` — kỹ năng vận hành chính, đọc trước mọi tác vụ thiết kế.
- `skills/aseansc-research-design/references/` — design system V2, master prompts, khung phân tích, định giá, bài học mẫu.
- `docs/CHUAN_CHUNG.md` — chuẩn trình bày chung mọi mã: flow chương mục, trang 2 tóm tắt đầu tư, mục lục, logo, đồ thị chuỗi thời gian, wording, số liệu khóa, kiểm tra bàn giao.
- `docs/ma-co-phieu/README.md` — mục lục chuẩn theo từng mã cổ phiếu và cách thêm mã mới.
- `docs/ma-co-phieu/BCM.md` — điểm riêng BCM, bản tham chiếu 45 trang chốt 29/12/2026.
- `docs/ma-co-phieu/DHC.md` — điểm riêng DHC, mẫu 38 trang.
- `docs/CHUAN_DHC_38_TRANG.md`, `docs/CHUAN_TRINH_BAY_BCM_45_TRANG.md` — file cũ giữ làm chuyển hướng sang cấu trúc theo mã.
- `docs/RANG_BUOC_THIET_KE.md` — ràng buộc bắt buộc, lỗi cấm lặp lại.
- `docs/TOI_UU_BO_CUC_QA.md` — quy trình tối ưu bố cục và kiểm tra trước bàn giao.
- `templates/CHECKLIST_BAO_CAO.md` — checklist nghiệm thu từng báo cáo.
- `mau/` — báo cáo mẫu.
- `knowledge/ngan-hang/` — gói tri thức cổ phiếu ngân hàng nạp 30/12/2026 từ 18 báo cáo chủ sở hữu cung cấp: dữ liệu từng mã ACB/BID/BVB/CTG/HDB/MBB/MSB/STB/VCB/VPB, bối cảnh ngành, giọng văn chuyên viên + mẫu câu, cổng dữ liệu và chuẩn định giá P/B + RI; bắt buộc đọc khi phân tích mã ngân hàng.

## Nguyên tắc cốt lõi
Báo cáo xuất ra là sản phẩm hoàn chỉnh; phân tích sâu, tự nhiên, hướng tích cực nhất quán, rủi ro ở phần riêng; mỗi slide hai đồ thị liên quan, không lặp, không chữ đè; dự phóng kèm so sánh cùng kỳ; slide thời gian dùng dòng thời gian; không bịa số liệu. Flow chuẩn: bìa → trang 2 tóm tắt đầu tư → mục lục → giới thiệu doanh nghiệp → cơ cấu sở hữu → mô hình kinh doanh → hệ sinh thái → chuỗi giá trị → vị thế ngành/cạnh tranh → tài chính → triển vọng/dự phóng → luận điểm → định giá/khuyến nghị → rủi ro/kiểm chứng riêng → phụ lục → liên hệ/khuyến cáo không số trang. Đồ thị trình bày theo chuỗi thời gian khi mô hình có chuỗi năm; chi tiết tại `docs/CHUAN_CHUNG.md`, điểm riêng từng mã tại `docs/ma-co-phieu/`.
