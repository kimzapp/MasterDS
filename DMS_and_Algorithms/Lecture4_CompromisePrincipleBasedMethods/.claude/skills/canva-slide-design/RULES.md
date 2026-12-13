# Quy ước thiết kế slide Canva – Lecture 4

Phạm vi: deck Canva "DMS&Algorithms-L4-Compromise Principle Based Methods" và các slide khác của Lecture 4.

Trạng thái rule:
- **Bắt buộc**: luôn tuân thủ.
- **Đề xuất**: mặc định cho nội dung mới, chờ người dùng xác nhận thành Bắt buộc.
- **Ngưng dùng**: giữ lại để tra cứu, không áp dụng.

| Mã nhóm | Nhóm | Nội dung |
|---|---|---|
| FONT | Kiểu chữ | Font, cỡ chữ, độ đậm |
| COLOR | Màu sắc | Bảng màu và vai trò màu |
| LAYOUT | Bố cục | Kích thước slide, lề, vùng header/footer |
| WF | Quy trình | Cách agent sửa, kiểm tra và lưu design |

---

## Kiểu chữ (FONT)

### FONT-01 · Mọi chữ dùng font Montserrat của Canva
- **Trạng thái:** Bắt buộc
- **Nguồn:** Người dùng, 2026-12-12
- **Áp dụng:** Mọi đoạn chữ trên mọi slide: text box, chữ trong shape (badge số, nhãn, header, footer), bảng, chữ mới thêm.
- **Cách làm:** Dùng `font_ref: "YAFdtQi73Xs,0"` (Montserrat) trong `add_text`, `add_shape`, `format_text`. Nếu ref này lỗi thì lấy lại bằng `search_fonts("montserrat")?.fontRef`. Khi đổi font cho phần tử có sẵn, chỉ truyền `font_ref` và giữ nguyên cỡ, độ đậm, màu.
- **Lưu ý:** Montserrat rộng hơn Arial/Arimo khoảng 10–20%. Sau khi đổi font phải xử lý chữ tràn theo FONT-03.
- **Kiểm tra:** Trong `read-design`, mọi `textRegions[].formatting.fontRef` đều là `YAFdtQi73Xs,0`. Phần tử loại `unsupported` (ví dụ số trang tự động) không sửa được qua API; liệt kê chúng cho người dùng tự đổi trong Canva.

### FONT-02 · Thang cỡ chữ
- **Trạng thái:** Đề xuất
- **Nguồn:** Trích từ deck "DMS&Algorithms-L4"
- **Áp dụng:** Slide 1920×1080.

| Vai trò | Cỡ | Độ đậm | Line height |
|---|---|---|---|
| Tiêu đề slide bìa / slide mục lục | 88 | Bold | 1.1 |
| Tiêu đề trong thanh header | 44 | Bold | 1.2 |
| Tiêu đề phụ của slide | 36 | Bold | 1.2 |
| Tiêu đề thẻ (card), mục lục | 32 | Bold | 1.2 |
| Nội dung | 28 | Regular (nhấn mạnh: Bold) | 1.2 |
| Footer, số trang, nhãn nhỏ | 24 | Regular | 1.2 |

- **Kiểm tra:** Cỡ chữ cùng vai trò thì giống nhau trên mọi slide.

### FONT-03 · Xử lý chữ tràn sau khi đổi font hoặc sửa nội dung
- **Trạng thái:** Đề xuất
- **Nguồn:** Agent đề xuất khi chuyển deck L4 sang Montserrat, 2026-12-12
- **Cách làm (theo thứ tự ưu tiên):**
  1. Giãn các phần tử bên dưới (`stack_below`, `move`) nếu còn chỗ trong slide và trong thẻ chứa nó.
  2. Nếu không còn chỗ, giảm cỡ chữ từng bước 2px. Cỡ tối thiểu: tiêu đề 36, nội dung 24, footer/nhãn/badge 20.
  3. Các phần tử cùng vai trò, đứng song song, phải đồng bộ cỡ chữ: thẻ này giảm 28→26 thì các thẻ cùng hàng cũng giảm 26.
  4. Không sửa câu chữ để chữ vừa khung nếu người dùng chưa đồng ý.
- **Kiểm tra:** `layout_warnings` rỗng. Trên thumbnail không có tiêu đề bị một chữ lẻ ở dòng cuối và không có badge số bị xuống dòng.

---

## Màu sắc (COLOR)

### COLOR-01 · Bảng màu
- **Trạng thái:** Đề xuất
- **Nguồn:** Trích từ deck "DMS&Algorithms-L4"

| Vai trò | Mã màu |
|---|---|
| Màu chính (header, tiêu đề phụ, điểm nhấn) | `#c41e3a` |
| Màu chính đậm (chữ trong hộp nhấn mạnh) | `#8e1229` |
| Chữ trên nền đỏ | `#fff7f5`; chữ phụ `#ffe3e6` |
| Chữ nội dung | `#5a4a4d` |
| Chữ nhấn mạnh trên nền sáng | `#2b1a1d` |
| Footer | `#6e5f62` |
| Nền slide nội dung | Ảnh nền theo LAYOUT-02 (màu `#fbf8f7` chỉ là màu dự phòng) |
| Thẻ đỏ nhạt | nền `#fdeef0`, viền `#f2c5cc` |
| Màu phụ cam | chữ/icon `#b45309`; thẻ nền `#fff4e8`, viền `#f3d2ae` |
| Màu phụ xanh | chữ/icon `#1d5bb0`; thẻ nền `#edf3fc`, viền `#c4d7f1` |

---

## Bố cục (LAYOUT)

### LAYOUT-01 · Khung slide nội dung
- **Trạng thái:** Đề xuất
- **Nguồn:** Trích từ deck "DMS&Algorithms-L4"
- **Quy cách:**
  - Kích thước 1920×1080.
  - Lề nội dung: trái 112, mép phải ≤ 1808.
  - Thanh header màu chính ở top 40, cao 86. Tiêu đề 44 bold đặt bên trong, mã phần (00, 01…) căn phải.
  - Footer ở top 984: tên môn học bên trái, số trang bên phải. Nội dung không được lấn xuống vùng footer.
- **Kiểm tra:** Không phần tử nội dung nào vượt lề hoặc chạm vùng footer.

### LAYOUT-02 · Nền slide theo mẫu Slides.pdf, không logo và không dòng bản quyền
- **Trạng thái:** Bắt buộc
- **Nguồn:** Người dùng, 2026-12-13 (mẫu: `Slides.pdf` trong thư mục Lecture 4, file này không có trong repo)
- **Áp dụng:** Mọi slide, kể cả slide mới thêm.
- **Cách làm:** Dùng các ảnh nền đã tách từ mẫu (đã bỏ logo Viettel, dòng "Copyright/Bản quyền" và số trang):

| Loại slide | Nền | Media ID Canva | Cách gắn |
|---|---|---|---|
| Bìa | Mặt người mạch điện bên trái + khối "bong bóng" đỏ bên phải (trang 1 của mẫu) | `MAHdkQ99fYo` | `update_fill` lên shape nền 1920×1080 |
| Mục lục, trang phần, cảm ơn | Đầu người mạch điện trên nền đỏ (trang 3 của mẫu) | `MAHdkQF9JLo` | `update_fill` lên shape nền 1920×1080 |
| Nội dung | Nền trắng, sóng chấm mờ ở đáy (trang 5 của mẫu) | `MAHdkdgKcdI` | `set_background({page_id, media_id})` |

  - Các media ID trên là ảnh đã tải lên tài khoản Canva của chủ deck. Nếu `update_fill`/`set_background` báo không truy cập được media, thì `duplicate_page` một slide cùng loại trong deck "DMS&Algorithms-L4" rồi sửa nội dung, hoặc nhờ chủ deck thêm nền. Không tự thay bằng nền khác.
  - Bìa: tiêu đề, phụ đề và dòng môn học căn giữa trong bong bóng đỏ (tâm x ≈ 1330, rộng 600–640); thông tin người trình bày đặt ở vùng trắng góc dưới phải, căn phải tại x = 1808, màu chữ nội dung.
  - Trang phần/mục lục: chữ bắt đầu từ x = 1040 để không đè lên hình đầu người.
- **Kiểm tra:** Không slide nào còn nền cũ (`MAHdhBXh1S4`) hay nền màu trơn; không có logo hoặc dòng bản quyền Viettel.

---

## Quy trình (WF)

### WF-01 · Sửa tại chỗ, không xoá rồi tạo lại
- **Trạng thái:** Bắt buộc
- **Nguồn:** Quy trình công cụ Canva
- **Cách làm:** Đổi chữ hoặc định dạng bằng `replace_text` / `format_text` trên đúng `locator_id`. Không `remove` rồi `add_text` ở toạ độ cũ.

### WF-02 · Kiểm tra sau mỗi lần sửa
- **Trạng thái:** Bắt buộc
- **Nguồn:** Quy trình công cụ Canva
- **Cách làm:** Sau mỗi lần `edit-design-v2`, đọc `layout_warnings`, xem thumbnail và đối chiếu toạ độ trong `document` trả về. Sửa hết cảnh báo, tối đa 2 lần mỗi slide; còn lỗi thì dừng và báo người dùng.

### WF-03 · Chỉ lưu khi người dùng đồng ý
- **Trạng thái:** Bắt buộc
- **Nguồn:** Quy trình công cụ Canva
- **Cách làm:** Gom các thay đổi trong một transaction (`keep_open`). Cho người dùng xem kết quả và chỉ `commit` khi họ đồng ý. Không dùng `commit_despite_warnings` để bỏ qua lỗi thật.
- **Lưu ý:** Transaction chỉ sống **60 phút** kể từ lúc mở. Hết hạn thì mọi thay đổi chưa lưu đều mất. Vì vậy:
  - Việc nhỏ (vài slide): dàn thay đổi, cho người dùng xem rồi commit ngay trong phiên.
  - Việc lớn (nhiều slide): xin người dùng đồng ý cách làm trước (ví dụ "đổi font toàn deck, tự giãn bố cục khi chữ tràn"). Sau đó chia thành nhóm khoảng 6 slide, mỗi nhóm một transaction, commit ngay khi nhóm đó không còn lỗi. Cuối cùng báo lại kết quả từng slide.
  - Nếu phải chờ người dùng trả lời lâu, trước khi commit hãy kiểm tra transaction còn hạn không. Nếu đã hết hạn thì đọc lại design và làm lại.

---

## Mẫu rule mới

Chép khối dưới đây vào đúng nhóm, đổi mã và nội dung:

```markdown
### NHÓM-số · Tên ngắn của rule
- **Trạng thái:** Bắt buộc | Đề xuất | Ngưng dùng
- **Nguồn:** Người dùng / Trích từ deck … / …, YYYY-MM-DD
- **Áp dụng:** Phạm vi: phần tử nào, slide nào
- **Cách làm:** Cách thực hiện trên Canva (tool, tham số, giá trị cụ thể)
- **Kiểm tra:** Cách xác nhận rule đã được tuân thủ
```
