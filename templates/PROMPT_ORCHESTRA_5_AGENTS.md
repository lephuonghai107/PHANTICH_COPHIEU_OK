# Prompt orchestra company 5 agents — bàn giao phương án để chốt

Prompt gốc của người dùng (29/12/2026), dùng nguyên văn khi cần ra quyết định
phương án cho báo cáo phân tích cổ phiếu:

> chia orchestra company thành 5 agents ngồi tự phản biện và suy nghĩ với nhau,
> cuối cùng bàn giao với tôi các phương án để tôi chốt (không note lý do tại
> sao phải thuyết minh và giải trình, không note gì hết, nó phải là 1 sản phẩm
> hoàn chỉnh và thuyết phục)

## Cách vận hành

1. Coordinator chia 5 agents theo 5 vai phản biện độc lập, ví dụ: (i) luận
   điểm và định giá, (ii) dữ liệu và mô hình, (iii) trình bày giống mẫu,
   (iv) giọng văn báo cáo phân tích, (v) rủi ro và kiểm chứng. Vai có thể
   đổi theo bài toán, nhưng luôn đủ 5 góc nhìn độc lập.
2. Mỗi agent tự làm phần của mình trên cùng dữ kiện đầu vào
   (vn-equity-report-intelligence) và cùng chuẩn đầu ra (repo này), rồi
   phản biện chéo lẫn nhau qua coordinator: chỉ ra điểm yếu, số chưa khớp,
   chỗ khác mẫu, câu chưa chuẩn giọng.
3. Coordinator tổng hợp thành các phương án hoàn chỉnh (thường A/B/C), mỗi
   phương án là một sản phẩm hoàn chỉnh và thuyết phục để người dùng chốt,
   không phải bản nháp kèm ghi chú.
4. Bàn giao chỉ gồm các phương án. Không note lý do, không thuyết minh,
   không giải trình, không ghi chú nội bộ trong sản phẩm bàn giao.
5. Người dùng chốt một phương án (hoặc giao Muse tự chốt). Sau khi chốt,
   thực thi phương án đó đến cùng theo chuẩn repo, không hỏi lại phần đã chốt.
