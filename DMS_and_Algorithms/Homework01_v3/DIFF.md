# Homework01_v3 so với v2

Bản v3 giữ QH2026, thành viên, bố cục LNCS, dữ liệu, sáu thuật toán và hai mô hình Whisper của v2.

- Bài 1 làm rõ tính khả thi, phiên bản quyết định và ảnh hưởng của ranh giới câu.
- Bài 2 tách bộ nhớ phụ khỏi bộ nhớ lưu nghiệm, bổ sung phản ví dụ và ví dụ Eclat. Dùng 20 bộ mỗi kích thước, so sánh cắt nhánh trước và sau sắp xếp trên cùng dữ liệu. Bảng thống kê chi tiết nằm trong report/tables/bt_stats.csv.
- Bài 3 thêm ví dụ truy vết, mặt nạ Myers, điều chỉnh cận A5, kiểm chứng từng cặp trước khi đo. A2 dùng chung một luồng cho toàn lượt chạy. Thời gian báo cáo dùng trung vị, trừ A1 minh họa một lần. Các vòng đo lưu trong E0_times.json, E1_times.json và distance.csv.
- So sánh ghép cặp cho thấy Base giảm 735 lỗi, cải thiện ở 36/40 người nói. Khoảng tin cậy bootstrap 95% cho mức giảm WER là 1,05 đến 1,70 điểm phần trăm. Xem paired.csv và speakers.csv trong code/results.
- Tách chế độ thử và phụ thuộc ASR. Bổ sung kiểm tra dữ liệu và môi trường khi chạy từng bước. Cập nhật khai báo AI.

Kiểm tra trên Linux với Python 3.12.12 đạt 36/36 kiểm thử. Dùng CSV kèm theo để chấm lại hai mô hình. Không chạy lại suy luận âm thanh. Thời gian đo trên máy khác và theo quy trình khác nên không dùng để so tốc độ giữa v2 và v3.

Sau rà soát, chương trình từ chối nguồn dữ liệu rỗng trước khi tải mô hình. Makefile tuần tự hóa các bước của mục tiêu all, kể cả khi bật -j. Thêm ba kiểm thử hồi quy.

Bổ sung ghi CSV bằng tệp tạm, dấu hoàn tất giải nén và nhật ký tùy chọn cho cả hai cách duyệt. Đo lại Bài 2 trên Python 3.13.9 với nhật ký tắt, không định dạng chuỗi khi đo.
