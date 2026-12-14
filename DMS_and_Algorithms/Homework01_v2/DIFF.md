# Thay đổi từ v1 sang v2

**Thay đổi chính** là cách tạo luồng cho thuật toán đệ quy có ghi nhớ (A2). Trên máy Windows thử nghiệm, v1 dừng ở bước cấp phát stack. V2 thử lại với mức nhỏ hơn và vượt qua cả 16 kiểm thử. Công thức tính khoảng cách và kết quả chấm trên cùng dữ liệu giữ nguyên.

## 1. Mã nguồn

Các liên kết trỏ tới dòng tương ứng trong v2.

| Vị trí | V1 | V2 và tác dụng |
|---|---|---|
| [algorithms.py · 112](code/editdist/algorithms.py#L112) — A2 | Dòng 102 yêu cầu stack 512 MiB. Nếu hệ thống từ chối, quá trình tính dừng ngay. | `run_with_big_stack` thử 512 → 64 → 16 MiB khi đặt stack hoặc tạo luồng thất bại. Cách này khắc phục cả 3 ca lỗi trên máy Windows đã thử. |
| [algorithms.py · 83–89](code/editdist/algorithms.py#L83-L89) — bộ nhớ A2 | Trả kết quả ngay. Bảng ghi nhớ có thể còn chiếm RAM tới khi Python thu gom rác. | Gọi `memo.clear()` trong `finally` để xóa bảng sau mỗi lần tính, kể cả khi có lỗi. |
| [run_all.py · 191](code/experiments/run_all.py#L191) — tiếng Việt | Ghi bảng LaTeX và đọc, ghi JSON theo bảng mã mặc định. CP1252 trên máy thử thiếu một số ký tự tiếng Việt. | Chỉ định `encoding="utf-8"` cho các bảng và `summary.json` để tránh lỗi mã hóa. |
| [run_all.py · 622–625](code/experiments/run_all.py#L622-L625) — thông tin máy | Nếu thiếu Git, lệnh `git --version` có thể làm dừng thực nghiệm. | Bắt `OSError`, để trống phiên bản Git và tiếp tục chạy. |
| [run_all.py · 706–734](code/experiments/run_all.py#L706-L734) — phép đo A4 | Chưa có phép thử riêng về chi phí số nguyên. | Thêm `--check-int-cost` để so sánh khi giữ nguyên giá trị mỗi ô và khi cộng thêm 1.000. Mỗi trường hợp đo 7 lần, lấy thời gian nhỏ nhất và kiểm tra khoảng cách với RapidFuzz. |
| [subset_sum.py · 10–12](code/backtracking/subset_sum.py#L10-L12) — chú thích | Câu giải thích dễ khiến người đọc hiểu rằng phải bỏ luôn các số đứng sau. | Làm rõ chỉ bỏ lựa chọn lấy phần tử hiện tại khi tổng vượt T. Các phần tử nhỏ hơn vẫn được xét. Chỉ sửa chú thích. |

## 2. Báo cáo và hướng dẫn

| Vị trí | V1 | V2 và lý do |
|---|---|---|
| [Bài 1 · 8–9](report/sections/bai1.tex#L8-L9) và [refs.bib · 120](report/refs.bib#L120) | Bài 1 chưa dẫn hai giáo trình. BibTeX có thể đảo tên tác giả bài giảng. | Dẫn bài giảng, Kleinberg–Tardos và CLRS. Thêm ngoặc để giữ thứ tự tên Nguyễn Thị Hồng Minh. |
| [Bài 2 · 153–156](report/sections/bai2.tex#L153-L156) | Đã nêu bài toán quyết định Subset Sum là NP-đầy đủ. | Giải thích vì sao quy hoạch động O(nT) là giả đa thức và vì sao việc liệt kê có thể phải xuất số nghiệm tăng theo hàm mũ. |
| [Bài 2 · 227–243](report/sections/bai2.tex#L227-L243) | Chưa giải thích trường hợp hết phần tử và trung vị số nghiệm bằng 0 khi n ≤ 12. | Bổ sung quy ước tổng phần còn lại bằng 0 khi hết phần tử. Giải thích vì sao vẫn phải duyệt các nhánh còn lại để xác nhận vô nghiệm. |
| [Bài 3 · 113–116](report/sections/bai3.tex#L113-L116) — A2 | Chỉ mô tả mức stack 512 MiB. | Ghi rõ mức này hoạt động trên máy Linux đã thử và cách chương trình xử lý khi Windows từ chối. |
| [Bài 3 · 366](report/sections/bai3.tex#L366) — bộ nhớ A3 | Ước lượng 12 GB cho bảng 20.000 × 20.000 theo mức 30 byte/ô đo trên bảng nhỏ. | Ước lượng khoảng 14 GB nếu hầu hết các ô cần 8 byte con trỏ và 28 byte số nguyên. Đây là ngoại suy, chưa đo trực tiếp ở 20.000 từ. |
| [Bài 3 · 316–320](report/sections/bai3.tex#L316-L320) — chi phí A4 | Nêu giả thuyết về chi phí tạo số nguyên lớn hơn 256. | Bổ sung phép đo phụ cho thấy chi phí mỗi ô tăng 10–30% trên máy thử trong báo cáo. Kết quả này chỉ giải thích một phần mức tăng quan sát được. |
| [Bài 3 · 399–404](report/sections/bai3.tex#L399-L404) — ảnh hưởng của lỗi | Quy toàn bộ mức tăng thời gian A4 cho việc chèn từ làm chuỗi dài hơn. | Ở mức lỗi 20%, chuỗi nhận dạng chỉ có 2.032 từ, ngắn hơn 2.039 từ tham chiếu. V2 bỏ kết luận cũ và nêu thêm khả năng chi phí mỗi ô thay đổi hoặc phép đo có nhiễu. |
| [Bài 3 · 330–333](report/sections/bai3.tex#L330-L333) — ngưỡng A5 | Bảng ghi thời gian tăng từ 104,6 lên 775,1 ms khi n tăng từ 1.606 lên 3.220, chưa giải thích bước nhảy. | Khi khoảng cách d = 150 vượt ngưỡng 128, thuật toán phải tính thêm một lượt với ngưỡng 256. |
| [README.md](README.md) | Hướng dẫn chủ yếu qua Make. | Thêm lệnh Python cho PowerShell và Bash, kết quả để đối chiếu và cảnh báo `--quick` chỉ chấm 300 câu ở bước E0. |

## 3. Kết quả kiểm chứng

| Kiểm thử | V1 | V2 |
|---|---:|---:|
| Windows 11, Python 3.12.5 | 13/16 | 16/16 |
| Ubuntu 24.04, Python 3.12.3 (WSL 2) | 16/16 | 16/16 |

Chạy đầy đủ v2 trên Ubuntu với CSV 2.620 câu cho kết quả khớp v1. Whisper-tiny.en có 2.997 lỗi từ (WER 5,65%, CER 2,19%). Whisper-base.en có 2.262 lỗi từ (WER 4,27%, CER 1,68%). Với Subset Sum ở n = 22, trung vị số nghiệm là 1.274 ở cả hai bản. Thời gian và bộ nhớ phụ thuộc máy chạy.
