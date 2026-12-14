# Bài tập 1 · Toán rời rạc và Thuật toán

**Nhóm 3 · Cao học Khoa học dữ liệu QH2026**  
Hoàng Kim Giáp (trưởng nhóm), Nguyễn Thị Giang, Đỗ Thảo Giang, Nguyễn Thị Thu Huệ.  
Giảng viên phụ trách học phần là PGS.TS Nguyễn Thị Hồng Minh.

[Báo cáo PDF](report/main.pdf) · [Nguồn LaTeX](report/main.tex) · [Thay đổi so với v1](DIFF.md)

| Bài | Nội dung | Tệp chính |
|---|---|---|
| 1 | Quy trình giải bài toán bằng thuật toán | [Lý thuyết](report/sections/bai1.tex) |
| 2 | Quay lui giải Subset Sum, so sánh vét cạn và cắt nhánh | [Chương trình](code/backtracking/subset_sum.py) |
| 3 | So sánh sáu thuật toán tính khoảng cách soạn thảo để đánh giá nhận dạng tiếng nói | [Thuật toán](code/editdist/algorithms.py) · [Thực nghiệm](code/experiments/run_all.py) |

## Chạy chương trình

Dùng Python 3.10 trở lên trong môi trường ảo. Từ thư mục chứa README, chạy các lệnh sau trên PowerShell hoặc Bash.

```bash
python -m pip install "numpy>=1.26" "pandas>=2" "matplotlib>=3.8" "rapidfuzz>=3" "pytest>=8"
cd code
python -m pytest -q
python -m backtracking.subset_sum
```

Kết quả mong đợi là 16 kiểm thử đạt. Ví dụ Subset Sum tìm được hai nghiệm, với 63 nút khi vét cạn và 17 nút khi cắt nhánh.

Để chạy lại thực nghiệm, chọn lệnh phù hợp trong thư mục `code/`.

| Lệnh | Mục đích |
|---|---|
| `python -m experiments.run_all` | Chạy đầy đủ và tạo lại bảng, hình, số liệu |
| `python -m experiments.run_all --check-int-cost` | Đo riêng chi phí xử lý số nguyên của thuật toán hai hàng |

**Chạy lại thực nghiệm đầy đủ hoặc dùng `--quick` sẽ ghi đè kết quả.** Nên dùng bản sao để thử. Chế độ `--quick` chỉ chấm 300 câu ở bước E0 nên không dùng các bảng đó để nộp bài.

## Dữ liệu và kết quả

[CSV đi kèm](code/data/hypotheses.csv) chứa 2.620 câu của 40 người nói từ [LibriSpeech test-clean](https://www.openslr.org/12/) (CC BY 4.0), cùng văn bản nhận dạng từ hai mô hình Whisper. Có thể chạy các lệnh trên bằng CPU mà không cần tải âm thanh.

| Mô hình | Tỉ lệ lỗi từ (WER) | Tỉ lệ lỗi ký tự (CER) |
|---|---:|---:|
| Whisper-tiny.en | 5,65% | 2,19% |
| Whisper-base.en | 4,27% | 1,68% |

Chỉ khi muốn [chạy lại Whisper từ âm thanh](code/data/make_hypotheses.py) mới cần cài FFmpeg và các thư viện bổ sung (PyTorch, Transformers) trong [requirements.txt](requirements.txt). Trên Linux, `make data` tạo CSV nếu tệp chưa có.

## Biên dịch báo cáo

Từ thư mục gốc, dùng `make report` trên Linux hoặc chạy lần lượt các lệnh dưới đây với XeLaTeX và BibTeX. Bảng và hình đã có sẵn.

```text
cd report
xelatex main.tex
bibtex main
xelatex main.tex
xelatex main.tex
```

## Khai báo dùng AI

Báo cáo và mã nguồn được soạn với sự hỗ trợ của Claude Code. Chi tiết nằm ở mục
"Khai báo sử dụng công cụ AI" cuối báo cáo.
