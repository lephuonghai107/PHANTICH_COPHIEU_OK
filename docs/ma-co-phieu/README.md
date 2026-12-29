# Chuẩn trình bày theo từng mã cổ phiếu

Mỗi mã cổ phiếu có một file chuẩn riêng trong thư mục này. Chuẩn chung dùng cho mọi mã nằm ở [`../CHUAN_CHUNG.md`](../CHUAN_CHUNG.md); file từng mã chỉ ghi điểm riêng của mã đó (bản tham chiếu, mốc số liệu khóa, flow trang cụ thể, chuỗi đồ thị đặc thù) để tránh trùng lặp. Khi file từng mã khác chuẩn chung ở điểm đã nêu rõ, áp file từng mã.

## Danh sách mã

| Mã | File chuẩn riêng | Bản tham chiếu |
|---|---|---|
| BCM | [`BCM.md`](BCM.md) | Báo cáo BCM trình bày lại v10, 45 trang (chốt 29/12/2026) |
| DHC | [`DHC.md`](DHC.md) | Báo cáo DHC phân tích chuyên sâu 38 trang (`mau/DHC_bao_cao_phan_tich_chuyen_sau_2026_38_trang.pdf`) |

## Cách thêm mã mới

0. Lấy đầu vào của mã từ repo [vn-equity-report-intelligence](https://github.com/lephuonghai107/vn-equity-report-intelligence) trước: `python scripts/lay_thong_tin_co_phieu.py <MÃ> --pipeline` ở gốc repo này để có brief, giọng văn và dữ liệu trích xuất của mã (chi tiết `../TICH_HOP_DU_LIEU_GIONG_VAN.md`). Mã chưa có trong kho đầu vào thì pipeline sinh mới; không tạo file chuẩn riêng từ suy đoán.
1. Tạo file `docs/ma-co-phieu/<MÃ>.md` theo khung: bản tham chiếu và ngày chốt; quan điểm/giá mục tiêu/vùng giá đã khóa (mốc tham chiếu, ghi rõ ngày chốt số); flow trang cụ thể của bản tham chiếu; điểm trình bày riêng của mã (trang 2, đồ thị chuỗi thời gian đặc thù, chương đặc thù); lệch số mô hình cần báo riêng nếu có.
2. Chỉ ghi điểm riêng của mã; phần đã có ở `../CHUAN_CHUNG.md` thì trỏ tới, không chép lại.
3. Thêm một dòng vào bảng danh sách mã ở trên và cập nhật `README.md` gốc nếu cần.
4. Không bịa số: mọi mốc số trong file từng mã phải lấy từ báo cáo/mô hình đã khóa của mã đó, ghi rõ ngày chốt.
