# Lecture 4 – Các phương pháp có sự thỏa hiệp (phần 2)

Thư mục này chứa bài thuyết trình Lecture 4, phần 2: tham lam, trực tuyến, ngẫu nhiên, xấp xỉ. Slide được làm trên Canva, deck **"DMS&Algorithms-L4-Compromise Principle Based Methods"**. Cả nhóm có thể nhờ Claude Code sửa trực tiếp deck này. Claude sẽ tự áp dụng bộ quy ước thiết kế chung, nên slide do ai sửa cũng đồng bộ.

| File | Nội dung |
|---|---|
| `Lecture4_part2_BaoCao.md` | Nội dung bài trình bày dạng văn bản |
| `Lecture4_part2_Slides.pptx` | Bản PowerPoint xuất từ slide |
| `CLAUDE.md` | Nhắc Claude đọc bộ quy ước trước khi sửa Canva |
| `.claude/skills/canva-slide-design/RULES.md` | **Bộ quy ước thiết kế**: font, màu, bố cục, nền, quy trình sửa |
| `.claude/skills/canva-slide-design/SKILL.md` | Cách Claude áp dụng và bổ sung quy ước |

Bộ quy ước này **chỉ dùng cho Lecture 4**. Các bài khác trong repo không dùng nó.

## Cài đặt (làm một lần)

1. **Cài Claude Code**: xem hướng dẫn tại <https://docs.claude.com/en/docs/claude-code>.
2. **Kết nối Canva** cho Claude Code:
   ```bash
   claude mcp add --transport http canva https://mcp.canva.com/mcp
   ```
   Sau đó mở Claude Code, gõ `/mcp`, chọn `canva` và đăng nhập bằng tài khoản Canva của bạn.
3. **Xin quyền chỉnh sửa deck**: nhắn chủ deck chia sẻ deck trên Canva cho tài khoản của bạn, chọn quyền **Can edit**. Repo chỉ chứa quy ước, không cấp quyền vào deck.

## Cách làm việc

1. Lấy bản quy ước mới nhất:
   ```bash
   git pull
   ```
2. Mở Claude Code **trong thư mục này**, để Claude nạp `CLAUDE.md` và skill `canva-slide-design` ngay từ đầu:
   ```bash
   cd DMS_and_Algorithms/Lecture4_CompromisePrincipleBasedMethods
   claude
   ```
3. Nói với Claude việc cần làm. Ví dụ:
   - "Sửa slide 12 của deck DMS&Algorithms-L4: thêm ví dụ chạy tay cho Activity Selection."
   - "Thêm một slide nội dung sau slide 20 về bài toán k-server."
   - "Rà soát slide 28–37 xem có slide nào sai quy ước không."
4. Claude soạn thay đổi ở **bản nháp**, cho bạn xem ảnh thu nhỏ, rồi **hỏi lại trước khi lưu** vào Canva. Xem kỹ rồi mới đồng ý.
   - Bản nháp chỉ giữ được **60 phút**. Quá hạn, thay đổi chưa lưu sẽ mất, và Claude phải đọc lại deck rồi làm lại.
   - Việc lớn (nhiều slide) sẽ được chia thành từng nhóm khoảng 6 slide, mỗi nhóm lưu riêng.
5. Hai người không nên sửa cùng một slide cùng lúc. Hãy báo nhóm mình đang sửa slide nào.

## Các quy ước bắt buộc (tóm tắt)

Chi tiết và giá trị cụ thể nằm trong [RULES.md](.claude/skills/canva-slide-design/RULES.md).

- **FONT-01**: mọi chữ dùng font **Montserrat**.
- **LAYOUT-02**: dùng nền theo mẫu, **không** có logo Viettel và dòng bản quyền:
  - bìa: mặt người mạch điện và khối "bong bóng" đỏ;
  - mục lục, trang phần, trang cảm ơn: đầu người mạch điện trên nền đỏ;
  - slide nội dung: nền trắng có sóng chấm mờ ở đáy.
- **WF-01**: sửa chữ tại chỗ, không xoá rồi tạo lại phần tử.
- **WF-02**: sau mỗi lần sửa, kiểm tra cảnh báo bố cục và ảnh thu nhỏ.
- **WF-03**: chỉ lưu khi người sửa đồng ý.

Các quy ước **Đề xuất** (cỡ chữ, bảng màu, lề, header/footer) là mặc định cho nội dung mới.

## Thêm hoặc sửa quy ước

- Cách nhanh: nói với Claude, ví dụ "Thêm quy ước: chữ trong bảng tối thiểu 24px." Claude sẽ ghi vào `RULES.md` theo mẫu có sẵn.
- Hoặc tự sửa `RULES.md` theo **mẫu rule mới** ở cuối file. Mã rule có dạng `NHÓM-số`. Không đánh lại số rule cũ; rule bỏ đi thì chuyển sang trạng thái **Ngưng dùng**.
- Sau đó **commit và push** (hoặc mở pull request), để cả nhóm cùng dùng bản mới.

## Gặp sự cố

| Hiện tượng | Cách xử lý |
|---|---|
| Claude không thấy tool Canva | Chạy `/mcp` và kiểm tra `canva` đã ở trạng thái *connected*; nếu chưa thì đăng nhập lại |
| Báo không tìm thấy hoặc không có quyền sửa deck | Nhờ chủ deck chia sẻ quyền **Can edit** |
| Không gắn được ảnh nền (media ID trong LAYOUT-02) | Ảnh nền nằm trong tài khoản Canva của chủ deck. Nhân bản một slide cùng loại trong deck rồi sửa nội dung, hoặc nhờ chủ deck thêm nền |
| Số trang tự động không đổi được font | Đây là phần tử Canva không sửa được qua API; sửa tay trong Canva |
| Cần file mẫu `Slides.pdf` hoặc slide gốc của giảng viên | Hai file này không có trong repo vì có bản quyền và thông tin nội bộ. Hỏi chủ repo |
