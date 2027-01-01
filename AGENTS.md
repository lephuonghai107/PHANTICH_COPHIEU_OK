# AGENTS.md — quy tắc làm việc với repo này

Repo này là **chuẩn đầu ra** của quy trình phân tích cổ phiếu ASEANSC Research:
chuẩn chung, chuẩn riêng từng mã, ràng buộc thiết kế, checklist nghiệm thu.
**Đầu vào** — thông tin, dữ liệu trích xuất, brief và giọng văn theo từng mã —
nằm ở repo [vn-equity-report-intelligence](https://github.com/lephuonghai107/vn-equity-report-intelligence).
Hai repo là một hệ thống: không phân tích cổ phiếu chỉ từ repo này, và không
trình bày báo cáo chỉ từ repo kia. Chi tiết tích hợp:
[`docs/TICH_HOP_DU_LIEU_GIONG_VAN.md`](docs/TICH_HOP_DU_LIEU_GIONG_VAN.md);
manifest máy đọc: [`intelligence/source.json`](intelligence/source.json).

## Khi được yêu cầu phân tích một cổ phiếu — thứ tự bắt buộc

1. **Lấy đầu vào từ vn-equity-report-intelligence trước khi viết bất kỳ dòng
   phân tích nào.** Chạy script tích hợp (tự clone/cập nhật repo đầu vào vào
   `.cache/`, gom gói dữ liệu theo mã):

   ```bash
   python scripts/lay_thong_tin_co_phieu.py <MÃ>            # chỉ lấy gói đã có
   python scripts/lay_thong_tin_co_phieu.py <MÃ> --pipeline # thiếu thì bổ sung phần thiếu, dùng lại kho đã có
   ```

   Trên Windows: `scripts\lay_thong_tin_co_phieu.bat <MÃ> --pipeline`.
   Không chạy được script thì clone/pull trực tiếp
   `https://github.com/lephuonghai107/vn-equity-report-intelligence` và đọc
   tay các file ở bước 2.
2. **Đọc đủ bốn lớp đầu vào của mã** trong repo đầu vào:
   `knowledge/<MÃ>/BRIEF.md` (khoảng tham chiếu, chủ đề lặp lại, thiếu dữ
   kiện), `knowledge/<MÃ>/VOICE_PROFILE.md` + `knowledge/VOICE_PROFILE_TONG.md`
   (giọng văn), `knowledge/<MÃ>/reports/*.json` (dữ liệu trích xuất từng báo
   cáo: khuyến nghị, giá mục tiêu, dự phóng, động lực, rủi ro) và
   `knowledge/index.json` (chỉ mục toàn kho, kiểm tra độ mới). Báo cáo ngành
   liên quan nằm ở `knowledge/<ngành>/` khi đã sinh.
3. **Dữ liệu báo cáo đã có thì sử dụng lại, không tải mới (chốt
   30/12/2026):** kiểm kê kho repo đầu vào trước (file `data/reports/`,
   record `knowledge/<MÃ>/reports/`, brief/giọng văn). Đủ 10 báo cáo/mã
   thì dùng lại toàn bộ, không quét nguồn lại; thiếu phần nào chỉ bổ sung
   phần đó bằng pipeline (`pipeline --tickers <MÃ> --max-per-ticker 10`,
   mặc định tự bỏ qua mã đã đủ), crawl đa nguồn hoặc discovery bundle.
   Chỉ khi cần kiểm tra báo cáo mới hơn mới thêm `--refresh`, và khi đó
   báo cáo đã biết vẫn không tải lại, chỉ báo cáo chưa từng có mới tải.
   Chỉ tải tài liệu công khai, tôn trọng robots.txt/giới hạn tốc độ, không
   vượt đăng nhập/paywall.
4. **Đối chiếu thứ tự ưu tiên số liệu:** số đã khóa của báo cáo/mô hình nhà
   (`docs/ma-co-phieu/<MÃ>.md` nếu có) thắng nguồn gốc chính thức (báo cáo tài
   chính, công bố thông tin), thắng dữ liệu trích xuất trong
   vn-equity-report-intelligence. Giá mục tiêu/khuyến nghị trích xuất chỉ là
   **khoảng tham chiếu đối soát**, không bao giờ chép thành quan điểm nhà;
   lệch nhau phải giải thích được bằng giả định của mô hình nhà.
5. **Viết theo giọng đã học, trình bày theo chuẩn repo này:** giọng văn lấy từ
   `VOICE_PROFILE` (kết luận có số ở đầu, chuỗi hiện tượng → nguyên nhân → số
   liệu → hệ quả → ngưỡng theo dõi, mật độ số, cân bằng khẳng định/phòng thủ)
   nhưng chuẩn nhà luôn thắng thói quen đo được khi xung đột. Cấu trúc, flow
   chương, trang 2, đồ thị, wording theo `docs/CHUAN_CHUNG.md` + điểm riêng
   `docs/ma-co-phieu/<MÃ>.md` (chưa có file mã thì tạo theo
   `docs/ma-co-phieu/README.md` sau khi chốt bản tham chiếu).
6. **Nghiệm thu bằng `templates/CHECKLIST_BAO_CAO.md`**, gồm cả mục kiểm tra
   đầu vào: đã đọc brief/giọng/dữ liệu của mã, ngày chốt dữ kiện rõ, thiếu dữ
   kiện đã bổ sung từ nguồn gốc hoặc ghi rõ còn thiếu ngoài báo cáo.

## Gói tri thức cổ phiếu ngân hàng trong repo — bắt buộc với mã ngân hàng

Từ 30/12/2026 repo chứa gói chắt lọc từ 18 báo cáo ngân hàng chủ sở hữu cung
cấp (11 báo cáo cập nhật ACB, BID, BVB, CTG, HDB, MBB, MSB, STB, VCB×2, VPB +
7 báo cáo ngành) tại `knowledge/ngan-hang/`: dữ liệu từng mã, bối cảnh ngành,
hồ sơ giọng văn chuyên viên phân tích đo được kèm mẫu câu, khung dữ liệu bắt
buộc và chuẩn định giá P/B + RI. Khi phân tích **một mã ngân hàng**, đọc gói
theo thứ tự trong `knowledge/ngan-hang/README.md` **trước khi viết**, đồng
thời vẫn lấy gói đầu vào vn-equity-report-intelligence để cập nhật số mới hơn.
Phân tầng độ mới T1–T4 và cổng dữ liệu trong
`knowledge/ngan-hang/03-khung-du-lieu-bat-buoc-va-dinh-gia.md` là bắt buộc;
EPS/BVPS/giá mục tiêu phải điều chỉnh pha loãng vốn; số `[không chắc]` bị
chặn khỏi sản phẩm; khuyến nghị/giá mục tiêu trong gói chỉ là tham chiếu đối
soát tại mốc báo cáo, không phải quan điểm nhà.

## Ranh giới không được vượt

- Không nêu tên công ty chứng khoán nguồn trên slide/báo cáo xuất bản.
  `source_internal` trong JSON trích xuất chỉ để truy vết nội bộ.
- Không sao chép nguyên văn câu, đoạn, tiêu đề hay cấu trúc độc quyền của báo
  cáo nguồn. Học cách lập luận và viết, viết lại bằng số liệu của mình.
- Không bịa số. Trường trích xuất trống nghĩa là chưa đọc được: bổ sung từ
  nguồn gốc hoặc ghi rõ thiếu dữ kiện ngoài báo cáo, không tự điền.
- Phân biệt thực tế / dự phóng / giả định / chưa kiểm chứng; dự phóng kèm
  so sánh cùng kỳ (YoY); rủi ro ở chương riêng kèm ngưỡng kích hoạt.
- Không commit vào repo này: PDF/DOCX báo cáo bên thứ ba, text toàn văn, thư
  mục `.cache/` (bản clone repo đầu vào) và gói dữ liệu sinh ra khi chạy
  script — đã có trong `.gitignore`. Ngoại lệ duy nhất: gói chắt lọc
  `knowledge/ngan-hang/` chủ sở hữu duyệt nạp 30/12/2026 (số liệu, luận
  điểm, mẫu câu viết lại; không text toàn văn, không PDF nguồn).
- Báo cáo xuất ra là sản phẩm hoàn chỉnh: không note nội bộ, không nhãn QA,
  không ghi "theo repo X" lên slide. Truy vết nguồn nằm ở hồ sơ làm việc
  ngoài báo cáo.

## Ra quyết định phương án — orchestra company 5 agents

Khi bài toán cần nhiều phương án để người dùng chốt (hướng trình bày, cấu
trúc, luận điểm, định giá), dùng prompt orchestra company 5 agents tại
[`templates/PROMPT_ORCHESTRA_5_AGENTS.md`](templates/PROMPT_ORCHESTRA_5_AGENTS.md):
5 agents tự phản biện và suy nghĩ với nhau, cuối cùng bàn giao các phương án
để người dùng chốt; không note lý do, không thuyết minh, không giải trình,
không note gì hết — mỗi phương án phải là một sản phẩm hoàn chỉnh và thuyết
phục.

## Chuẩn trình bày và chất lượng phân tích — Phương án C

Mọi báo cáo cổ phiếu trình bày theo
[`docs/CHUAN_TRINH_BAY_VA_PHAN_TICH.md`](docs/CHUAN_TRINH_BAY_VA_PHAN_TICH.md)
(rút từ hai mẫu DHC 38 trang và BCM 45 trang, Phương án C người dùng chốt
29/12/2026): giống mẫu là mạnh, khác mẫu là yếu; chữ lớn hai cột, đồ thị khổ
lớn nửa dưới, phân tích sâu theo chuỗi động lực → chỉ tiêu → ngưỡng, cầu nối
biên, kinh tế học đơn vị, độ nhạy định lượng, định giá đa phương pháp.
- Phần phân tích mọi trang, từ bìa đến disclaimer, phải là đoạn văn phân
  tích chuyên sâu có cơ sở, không sáo rỗng, insight lồng ghép tự nhiên và
  không ghi chữ "insights" vào báo cáo (yêu cầu bắt buộc 29/12/2026, chi
  tiết trong `docs/CHUAN_TRINH_BAY_VA_PHAN_TICH.md`).
- Logo bắt buộc dùng bản ASEAN Securities người dùng gửi, hài hòa background:
  bản đen nền trong suốt trên nền sáng, bản trắng hòa nền trên bìa/panel tối,
  không hộp trắng, không tự vẽ lại (yêu cầu bắt buộc 29/12/2026, chi tiết
  trong `docs/CHUAN_TRINH_BAY_VA_PHAN_TICH.md`).

## Hồ sơ giọng văn 10 ngành — nạp bắt buộc trước khi viết (chốt 01/01/2027)

Repo chứa mục lục và 10 hồ sơ giọng văn ngành tại `knowledge/giong-van-10-nganh/`
(mỗi hồ sơ học từ 50 báo cáo ngành, đủ bảy phần: giọng văn, wording, logic,
trình bày, tư duy, insights lồng ghép không ghi nhãn, dữ liệu trọng yếu):
ngân hàng, thép, bất động sản, bất động sản khu công nghiệp, công nghệ, cảng
biển, chứng khoán, bán lẻ, điện, dầu khí. Trước khi viết báo cáo cổ phiếu thuộc
một trong 10 ngành này, **bắt buộc** đọc `knowledge/giong-van-10-nganh/MUC_LUC.md`
để chọn đúng hồ sơ, rồi đọc hồ sơ của ngành đó và viết theo giọng, wording,
logic, trình bày, tư duy của hồ sơ; chỉ nạp hồ sơ ngành đang viết, không trộn
wording và mật độ kết luận chủ động giữa các ngành (họ cầm mô hình ngân hàng,
thép khác họ biến số bên ngoài tám ngành còn lại). Số liệu đồng thuận trong hồ
sơ là mốc tham chiếu có ngày của báo cáo nguồn, không phải quan điểm nhà; giá
mục tiêu, khuyến nghị của nguồn không chép thành quan điểm nhà và không nêu tên
công ty chứng khoán nguồn trên sản phẩm.
