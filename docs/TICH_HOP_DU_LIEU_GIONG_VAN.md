# Tích hợp vn-equity-report-intelligence — đầu vào cho mọi phân tích cổ phiếu

Chốt 29/12/2026. Repo này (PHANTICH_COPHIEU_OK) giữ **chuẩn trình bày và
nghiệm thu đầu ra**. Repo
[vn-equity-report-intelligence](https://github.com/lephuonghai107/vn-equity-report-intelligence)
giữ **đầu vào**: hệ thống tải báo cáo phân tích doanh nghiệp/ngành từ CafeF,
Vietstock và 28 công ty chứng khoán, trích xuất thông tin/dữ liệu, học giọng
văn, gom brief theo từng mã. Khi được yêu cầu phân tích một cổ phiếu, AI/người
làm **bắt buộc lấy đầu vào từ repo kia trước**, rồi mới viết và trình bày theo
chuẩn repo này. Cổng vào ngắn gọn cho AI: [`../AGENTS.md`](../AGENTS.md);
manifest máy đọc: [`../intelligence/source.json`](../intelligence/source.json).

## 1. Lấy gì từ repo đầu vào

| Lớp đầu vào | Đường dẫn trong vn-equity-report-intelligence | Dùng vào việc gì trong báo cáo |
|---|---|---|
| Brief theo mã | `knowledge/<MÃ>/BRIEF.md` | Trục phân tích: khoảng giá mục tiêu tham chiếu, khuyến nghị đã ghi nhận, chủ đề lặp lại, dòng dự phóng đối soát, danh sách thiếu dữ kiện, cảnh báo độ mới |
| Giọng văn theo mã | `knowledge/<MÃ>/VOICE_PROFILE.md`, `knowledge/<MÃ>/voice_metrics.json` | Cách viết cho mã đó: độ dài câu/đoạn, mật độ số, từ nối nhân quả, cân bằng khẳng định/phòng thủ, trình tự cấu trúc, khung câu trừu tượng |
| Giọng văn tổng | `knowledge/VOICE_PROFILE_TONG.md` | Giọng chung toàn watchlist khi mã chưa đủ báo cáo để học riêng; đối chiếu để giọng từng mã không lệch chuẩn nhà |
| Dữ liệu trích xuất | `knowledge/<MÃ>/reports/*.json` | Số liệu từng báo cáo nguồn: ngày, khuyến nghị, giá mục tiêu, thị giá tại thời điểm đó, upside ghi nhận và tự tính, dự phóng theo chỉ tiêu, tín hiệu động lực/rủi ro, cấu trúc mục lục, thiếu dữ kiện |
| Brief/giọng ngành | `knowledge/<ngành>/BRIEF.md`, `knowledge/<ngành>/VOICE_PROFILE.md` (khi đã sinh) | Bối cảnh chương vị thế ngành/cạnh tranh và triển vọng; mã ngành theo `config/sectors.yaml` (20 ngành) |
| Chỉ mục toàn kho | `knowledge/index.json`, `knowledge/index.csv` | Kiểm tra mã nào đã có dữ liệu, báo cáo mới nhất ngày nào, kho có đủ mới để dùng không |
| Prompt vận hành | `prompts/01_trich_xuat_va_doi_soat.md`, `02_hoc_giong_van.md`, `03_viet_theo_giong.md`, `04_kiem_tra_giong_va_so.md` | Prompt trích xuất/đối soát, học giọng, viết theo giọng, rà soát giọng và số trước khi trình bày |
| Cấu hình nguồn | `config/watchlist.yaml`, `config/sources.yaml`, `config/sectors.yaml` | Mã + câu hỏi đầu tư đang theo dõi; registry 30 nguồn và trạng thái xác minh; từ khóa 20 ngành để lọc báo cáo ngành |
| Tài liệu phương pháp | `docs/WORKFLOW.md`, `docs/VOICE_LEARNING.md`, `docs/DATA_SCHEMA.md`, `docs/SOURCES.md`, `docs/CRAWL_SUPPLEMENT.md`, `AGENTS.md` | Quy trình tải → trích xuất → học giọng → brief; phương pháp học giọng; schema JSON; bảng nguồn; bổ sung crawl hai lớp (discovery bundle) |

Không lấy: PDF/text toàn văn báo cáo bên thứ ba (`data/` của repo đầu vào,
không commit ở cả hai repo), tên công ty chứng khoán nguồn đưa lên slide,
nguyên văn câu chữ/tiêu đề của báo cáo nguồn.

## 2. Quy trình chuẩn khi nhận yêu cầu phân tích một mã

1. **Lấy gói đầu vào.** Chạy từ gốc repo này:

   ```bash
   python scripts/lay_thong_tin_co_phieu.py <MÃ> --pipeline
   ```

   Script clone/cập nhật vn-equity-report-intelligence vào
   `.cache/vn-equity-report-intelligence/` (hoặc dùng thư mục sẵn có qua
   `--intel-dir` / biến môi trường `VN_EQUITY_INTEL_DIR`), kiểm tra
   `knowledge/<MÃ>/`, thiếu hoặc cũ thì chạy pipeline của repo đầu vào để
   sinh brief/giọng/dữ liệu, rồi gom thành một gói đọc một lần:
   `du_lieu_<MÃ>.md` (brief + giọng văn mã + giọng tổng + tóm tắt từng báo
   cáo trích xuất + mục chỉ mục của mã). Bỏ `--pipeline` khi chỉ muốn đọc gói
   đã có và chấp nhận báo rõ phần còn thiếu. Windows dùng
   `scripts\lay_thong_tin_co_phieu.bat <MÃ> --pipeline`.
2. **Kiểm tra độ mới và độ đủ.** Đọc cảnh báo độ mới trong brief và ngày báo
   cáo mới nhất trong `knowledge/index.json`. Báo cáo nguồn cũ hơn kỳ kết quả
   kinh doanh gần nhất, hoặc mã chưa có trong kho, thì chạy lại pipeline/crawl
   trước khi viết; không dùng kết luận cũ cho kỳ mới.
3. **Bổ sung thiếu dữ kiện từ nguồn gốc.** Danh sách thiếu dữ kiện trong brief
   và trong từng JSON là việc phải làm: báo cáo tài chính, công bố thông tin,
   mô hình nhà. Không lấp bằng suy đoán, không lấy dự phóng của nguồn làm dự
   phóng nhà.
4. **Đối soát trước khi kết luận.** Lập bảng đối soát ngoài báo cáo: giá mục
   tiêu/khuyến nghị/dự phóng của các báo cáo nguồn (kèm ngày và thị giá tại
   thời điểm đó) so với mô hình nhà. Độ lệch phải giải thích được bằng giả
   định khác nhau (giá bán, sản lượng, biên, chi phí vốn, bội số); lệch không
   giải thích được thì kiểm tra lại mô hình nhà trước khi chốt quan điểm.
5. **Viết theo giọng đã học.** Áp `VOICE_PROFILE` của mã: kết luận có số ở
   đầu đoạn, chuỗi hiện tượng → nguyên nhân → số liệu → hệ quả → ngưỡng theo
   dõi, mật độ số và từ nối nhân quả tương đương hồ sơ, khẳng định có điều
   kiện ở đúng chỗ hồ sơ cho thấy. Dùng `prompts/03_viet_theo_giong.md` khi
   viết nháp và `prompts/04_kiem_tra_giong_va_so.md` để rà soát. Chuẩn nhà
   trong `CHUAN_CHUNG.md` (tiếng Việt tự nhiên, YoY kèm dự phóng, rủi ro
   chương riêng, không thuật ngữ Anh khó hiểu) luôn thắng thói quen đo được
   nếu xung đột — không học lỗi của nguồn.
6. **Trình bày theo chuẩn repo này.** Flow chương, trang 2, mục lục kết luận,
   hai đồ thị mỗi trang, đồ thị chuỗi thời gian, wording, logo theo
   `CHUAN_CHUNG.md`; điểm riêng và số đã khóa của mã theo
   `ma-co-phieu/<MÃ>.md` nếu đã có. Ánh xạ đầu vào vào chương: brief chủ đề
   lặp lại → luận điểm đầu tư; dự phóng đối soát → triển vọng/dự phóng và
   định giá; tín hiệu rủi ro trích xuất → chương rủi ro/kiểm chứng kèm ngưỡng
   kích hoạt của nhà; brief ngành → vị thế ngành/cạnh tranh.
7. **Nghiệm thu.** Chạy `templates/CHECKLIST_BAO_CAO.md` gồm mục đầu vào.
   Hồ sơ làm việc ngoài báo cáo ghi rõ: ngày lấy gói đầu vào, báo cáo nguồn
   mới nhất ngày nào, thiếu dữ kiện nào còn mở. Trên slide không ghi tên
   nguồn, không note truy vết.

## 3. Khi mã chưa có trong kho đầu vào

- Thêm mã + câu hỏi đầu tư vào `config/watchlist.yaml` của repo đầu vào, hoặc
  chạy thẳng `python -m report_intel.cli pipeline --tickers <MÃ>` trong repo
  đó (script tích hợp ở mục 2 làm việc này khi có `--pipeline`).
- Cần báo cáo ngành hoặc nguồn cụ thể: `crawl --source vietcap,ssi,mbs
  --tickers <MÃ>` / `--sectors <ngành>`, xem `docs/SOURCES.md` của repo đầu
  vào để biết nguồn nào đã xác minh đường dẫn (`verified_seed`), nguồn nào mới
  là ứng viên (`candidate_seed` — để discovery tìm, không bịa URL sâu), nguồn
  nào chỉ lấy phần công khai (`login_maybe`).
- Nguồn khó lấy bằng crawl thường: dùng discovery bundle hai lớp theo
  `docs/CRAWL_SUPPLEMENT.md` của repo đầu vào (agent/trình duyệt phát hiện
  ID/URL thật, bundle tải và ghi manifest mức truy cập trung thực).
- Mọi đường tải: chỉ tài liệu công khai, delay hợp lý, tôn trọng robots.txt,
  dừng nguồn khi gặp giới hạn tốc độ, không vượt CAPTCHA/đăng nhập/paywall.

## 4. Thứ tự ưu tiên và ranh giới

1. Số đã khóa của báo cáo/mô hình nhà và file `ma-co-phieu/<MÃ>.md`.
2. Nguồn gốc chính thức: báo cáo tài chính, công bố thông tin, số liệu sàn.
3. Dữ liệu trích xuất trong vn-equity-report-intelligence — tham chiếu đối
   soát, không phải quan điểm nhà.

Giọng văn học được là cách lập luận, không phải câu chữ: không sao chép nguyên
văn, không bắt chước lỗi, không đưa tên công ty chứng khoán nguồn lên báo cáo
xuất bản. Trường trích xuất trống là chưa đọc được, không phải số 0.

## 5. Cập nhật hai phía

- Repo đầu vào sinh thêm brief/giọng cho mã mới: không cần sửa repo này;
  script tích hợp tự lấy bản mới nhất khi chạy (clone/pull `.cache/`).
- Chuẩn trình bày đổi ở repo này: cập nhật `CHUAN_CHUNG.md`/file từng mã và
  checklist; repo đầu vào không chứa chuẩn trình bày.
- Đổi đường dẫn/cấu trúc `knowledge/` hoặc CLI ở repo đầu vào: cập nhật đồng
  bộ `intelligence/source.json`, script `scripts/lay_thong_tin_co_phieu.py`
  và tài liệu này trong cùng một lần sửa.

## 6. Gói tri thức ngân hàng trong repo (nạp 30/12/2026)

Bổ sung cho đầu vào vn-equity-report-intelligence, repo này giữ gói chắt lọc
`knowledge/ngan-hang/` từ 18 báo cáo ngân hàng chủ sở hữu cung cấp (11 cập
nhật cổ phiếu ACB, BID, BVB, CTG, HDB, MBB, MSB, STB, VCB×2, VPB + 7 báo cáo
ngành 2023–2027): dữ liệu từng mã và ngành kèm ngày/mẫu/định nghĩa, hồ sơ
giọng văn đo được (câu trung vị 32 từ, 79,7% câu chứa số) kèm mẫu câu theo
chức năng, khung phân tích/cầu nối dự báo/định giá P/B + RI và cổng dữ liệu
bắt buộc. Mục đích: khắc phục thiếu dữ liệu và giọng văn chưa giống chuyên
viên phân tích khi kho đầu vào chưa có mã hoặc brief còn mỏng.

Thứ tự dùng với mã ngân hàng: đọc gói theo `knowledge/ngan-hang/README.md`
trước khi viết, vẫn chạy script lấy đầu vào để cập nhật số mới hơn gói, đối
soát `bang-tham-chieu.csv` với mô hình nhà. Phân tầng độ mới T1–T4 trong gói
quy định số nào được làm hiện trạng, số nào chỉ là lịch sử/giọng văn; số
`[không chắc]` bị chặn khỏi sản phẩm; tên công ty chứng khoán nguồn trong gói
chỉ để truy vết nội bộ, không lên slide. Gói là bản chắt lọc chủ sở hữu duyệt
nạp — không chứa PDF/text toàn văn báo cáo nguồn.
