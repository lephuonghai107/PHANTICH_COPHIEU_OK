# Prompt yêu cầu phân tích cổ phiếu (copy-ready)

Dán prompt này, thay `<MÃ>` và câu hỏi đầu tư, khi giao việc phân tích một cổ
phiếu cho AI. Prompt buộc AI lấy đầu vào từ vn-equity-report-intelligence rồi
mới viết/trình bày theo chuẩn PHANTICH_COPHIEU_OK.

```text
Phân tích cổ phiếu <MÃ> theo hệ hai repo:
- Đầu vào: https://github.com/lephuonghai107/vn-equity-report-intelligence
- Chuẩn trình bày/đầu ra: https://github.com/lephuonghai107/PHANTICH_COPHIEU_OK

Câu hỏi đầu tư: <biến số nào quyết định, ngưỡng nào làm luận điểm đổi chiều>

Bắt buộc theo thứ tự:
1. Đọc AGENTS.md và docs/TICH_HOP_DU_LIEU_GIONG_VAN.md của repo PHANTICH_COPHIEU_OK.
2. Lấy gói đầu vào của mã: chạy
   python scripts/lay_thong_tin_co_phieu.py <MÃ> --pipeline
   (hoặc clone/pull repo đầu vào và đọc tay knowledge/<MÃ>/BRIEF.md,
   knowledge/<MÃ>/VOICE_PROFILE.md, knowledge/VOICE_PROFILE_TONG.md,
   knowledge/<MÃ>/reports/*.json, knowledge/index.json).
   Thiếu mã/dữ kiện cũ thì chạy pipeline/crawl của repo đầu vào để sinh mới,
   không bỏ qua, không bịa số.
3. Đối soát giá mục tiêu/khuyến nghị/dự phóng trích xuất (chỉ là khoảng tham
   chiếu) với mô hình nhà; bổ sung thiếu dữ kiện từ báo cáo tài chính/công bố
   thông tin. Không nêu tên công ty chứng khoán nguồn trên báo cáo.
4. Viết theo giọng văn đã học trong VOICE_PROFILE của mã (kết luận có số ở
   đầu, hiện tượng → nguyên nhân → số liệu → hệ quả → ngưỡng theo dõi, YoY kèm
   dự phóng, rủi ro chương riêng kèm ngưỡng), không sao chép nguyên văn nguồn.
5. Trình bày theo docs/CHUAN_CHUNG.md và docs/ma-co-phieu/<MÃ>.md nếu có
   (chưa có thì nêu rõ điểm riêng cần chốt). Nghiệm thu bằng
   templates/CHECKLIST_BAO_CAO.md trước khi giao, gồm mục đầu vào.
6. Nếu <MÃ> là ngân hàng: đọc thêm gói knowledge/ngan-hang/ của repo
   PHANTICH_COPHIEU_OK theo README của gói (dữ liệu từng mã, bối cảnh ngành,
   giọng văn mẫu câu, cổng dữ liệu/định giá P/B + RI), áp phân tầng độ mới
   T1–T4, điều chỉnh EPS/BVPS theo pha loãng vốn, không dùng số [không chắc].
7. Báo cáo giao ra là sản phẩm hoàn chỉnh, không note nội bộ. Ngoài báo cáo,
   báo riêng: ngày chốt dữ kiện, báo cáo nguồn mới nhất ngày nào, thiếu dữ
   kiện nào còn mở, độ lệch định giá nhà so với khoảng tham chiếu và lý do.
```
