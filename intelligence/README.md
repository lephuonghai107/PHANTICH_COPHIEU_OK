# intelligence/ — cầu nối tới vn-equity-report-intelligence

Thư mục này không chứa dữ liệu phân tích. Nó chứa manifest trỏ tới repo đầu
vào [vn-equity-report-intelligence](https://github.com/lephuonghai107/vn-equity-report-intelligence)
— nơi tải báo cáo, trích xuất thông tin/dữ liệu, học giọng văn và gom brief
theo từng mã — để mọi yêu cầu phân tích cổ phiếu trong repo
PHANTICH_COPHIEU_OK lấy đúng đầu vào trước khi viết theo chuẩn trình bày.

- `source.json` — manifest máy đọc: repo nguồn, nhánh, các đường dẫn đầu vào
  theo mã/ngành, lệnh sinh dữ liệu khi thiếu, thứ tự ưu tiên số liệu.
- Quy trình đầy đủ: [`../docs/TICH_HOP_DU_LIEU_GIONG_VAN.md`](../docs/TICH_HOP_DU_LIEU_GIONG_VAN.md).
- Cổng vào cho AI: [`../AGENTS.md`](../AGENTS.md).
- Lấy gói dữ liệu một mã: `python scripts/lay_thong_tin_co_phieu.py <MÃ> --pipeline`
  (bản clone repo đầu vào nằm ở `.cache/`, gói gom ra `du_lieu_<MÃ>.md`, cả
  hai đều không commit).
