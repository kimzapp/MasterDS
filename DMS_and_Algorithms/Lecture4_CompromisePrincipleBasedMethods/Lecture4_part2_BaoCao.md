# Bài 4 (phần 2): Các phương pháp có sự thỏa hiệp

> **Compromise Principle Based Methods**
> Môn: Toán rời rạc và Thuật toán (Discrete Mathematics and Algorithms)
> Giảng viên: PGS.TS Nguyễn Thị Hồng Minh
> Lớp: KHDL QH2026
> Nhóm thực hiện: **Nhóm 3**, gồm Hoàng Kim Giáp, Nguyễn Thị Giang, Đỗ Thảo Giang, Nguyễn Thị Thu Huệ
> Tài liệu gốc: slide bài giảng của PGS.TS Nguyễn Thị Hồng Minh (54 slide)
>
> Ghi chú: số slide tương ứng được ghi ở đầu mỗi mục, ví dụ *(Slide 4–6)*, để tiện đối chiếu khi trình bày. Những phần **không có trong slide** mà nhóm thêm vào để giải thích rõ hơn đều được đánh dấu **[Bổ sung]**.

---

## Mục lục

- [Mở đầu: Vì sao cần các phương pháp thỏa hiệp?](#mở-đầu-vì-sao-cần-các-phương-pháp-thỏa-hiệp)
- [1. Phương pháp tham lam (Greedy)](#1-phương-pháp-tham-lam-greedy)
- [2. Phương pháp trực tuyến (Online)](#2-phương-pháp-trực-tuyến-online)
- [3. Phương pháp ngẫu nhiên (Randomized)](#3-phương-pháp-ngẫu-nhiên-randomized)
- [4. Phương pháp xấp xỉ (Approximation)](#4-phương-pháp-xấp-xỉ-approximation)
- [Tổng kết](#tổng-kết)

---

## Mở đầu: Vì sao cần các phương pháp thỏa hiệp?

*(Slide 1–2, 35–36, 49–50)*

### Giới hạn của các phương pháp "chính xác"

Ở phần 1 của bài, chúng ta đã làm quen với các phương pháp thiết kế thuật toán như vét cạn và thử sai, quay lui, nhánh cận, chia để trị và quy hoạch động. Điểm chung của các phương pháp này là chúng đều nhắm tới **lời giải chính xác và tối ưu**: thuật toán chỉ dừng khi chắc chắn rằng không còn lời giải nào tốt hơn lời giải đã tìm được. Mục tiêu đó rất hấp dẫn, nhưng để đạt được nó ta phải trả giá, và trong nhiều tình huống cái giá ấy lớn tới mức không chấp nhận được.

Cái giá đầu tiên là **thời gian**. Muốn khẳng định một lời giải là tối ưu, về nguyên tắc ta phải so sánh nó với mọi lời giải khác, tức là duyệt toàn bộ không gian cấu hình. Không gian này thường có kích thước $2^n$ (mọi tập con) hoặc $n!$ (mọi hoán vị), nên thời gian chạy là $O(2^n)$ hoặc $O(n!)$. Với $n = 100$, ta có $2^{100} \approx 1{,}3 \times 10^{30}$ cấu hình; ngay cả một siêu máy tính thực hiện $10^{18}$ phép toán mỗi giây cũng cần khoảng 40 nghìn năm để duyệt hết. Kỹ thuật nhánh cận giúp cắt bỏ những nhánh chắc chắn không chứa nghiệm tốt hơn, và trên thực tế thường cắt được rất nhiều, nhưng nó **không đảm bảo** chạy nhanh trong trường hợp xấu nhất: vẫn có những bộ dữ liệu mà cận không đủ chặt và thuật toán phải duyệt gần hết cây tìm kiếm.

Cái giá thứ hai đến từ bản chất của chính các bài toán. Rất nhiều bài toán quan trọng trong thực tế thuộc lớp **NP-đầy đủ (NPC)**, hoặc ở dạng tối ưu là **NP-khó (NP-hard)**. Slide 35 tóm tắt tình trạng hiểu biết hiện nay về lớp bài toán này qua ba nhận định. Thứ nhất, dù đã biết rất nhiều bài toán thuộc lớp NPC, chưa ai tìm được thuật toán thời gian đa thức cho **bất kỳ** bài toán nào trong số đó. Thứ hai, cũng chưa ai chứng minh được rằng thuật toán như vậy **không tồn tại**. Thứ ba, phần lớn các nhà khoa học tính toán tin rằng các bài toán NPC là *intractable* (bất khả trị), tức là tin rằng $P \neq NP$. Điều đáng chú ý là các bài toán NPC có thể quy dẫn về nhau trong thời gian đa thức, nên chỉ cần giải nhanh được một bài là giải nhanh được tất cả. Việc hàng chục năm nghiên cứu chưa ai làm được điều đó là lý do khiến niềm tin $P \neq NP$ phổ biến. Hệ quả thực tế là khi gặp một bài toán NP-khó, ta gần như không nên kỳ vọng tìm được một thuật toán vừa chính xác vừa nhanh cho mọi dữ liệu.

Cái giá thứ ba ít được để ý hơn: các phương pháp chính xác dựa trên những **giả định không sát với thực tế**. Chúng giả định rằng toàn bộ dữ liệu vào đã có sẵn từ đầu, trong khi trong nhiều ứng dụng dữ liệu **đến dần** theo thời gian, chẳng hạn luồng dữ liệu mạng, yêu cầu của người dùng tới máy chủ hay chuỗi truy xuất bộ nhớ của chương trình. Chúng giả định rằng dữ liệu vào là chính xác, trong khi số liệu đo đạc hay ước lượng luôn có sai số. Và chúng giả định rằng người dùng cần nghiệm tối ưu tuyệt đối, trong khi nhiều khi **một lời giải đủ tốt là đủ**: một lộ trình giao hàng dài hơn tối ưu 2% nhưng tính xong trong một giây thường có giá trị hơn lộ trình tối ưu phải chờ cả tuần.

### Ý tưởng "thỏa hiệp"

Từ ba giới hạn trên, ta thấy một thực tế: với nhiều bài toán, ta không thể có cùng lúc ba điều là **lời giải chính xác**, **lời giải tối ưu** và **thời gian chạy nhanh**. Ý tưởng "thỏa hiệp" là chủ động **nhượng bộ một tiêu chí** để đổi lấy hiệu quả ở tiêu chí khác, thay vì cố giữ cả ba rồi không giải được bài toán nào trong thời gian cho phép. Điều quan trọng là sự nhượng bộ này phải **có chủ đích và đo được**: ta cần biết mình đã bỏ đi điều gì và mất bao nhiêu.

Slide 36 liệt kê các kỹ thuật đối phó với bài toán NPC theo tinh thần này. Mỗi kỹ thuật nới lỏng một yêu cầu khác nhau, như bảng dưới đây.

| Kỹ thuật | Ý tưởng |
|---|---|
| **Xấp xỉ** | Không tìm nghiệm tối ưu mà tìm lời giải gần với tối ưu nhất có thể. |
| **Ngẫu nhiên** | Dùng phép chọn ngẫu nhiên để thuật toán chạy nhanh hơn, chấp nhận thất bại với xác suất nhỏ. |
| **Hạn chế** | Hạn chế cấu trúc dữ liệu đầu vào để thuật toán chạy nhanh hơn. |
| **Tham số hóa** | Thuật toán chạy nhanh hơn nếu một số tham số của input được cố định. |
| **Heuristic** | Dựa trên kinh nghiệm, cho kết quả chấp nhận được trong nhiều trường hợp nhưng có thể không chứng minh được cả tính nhanh lẫn tính chính xác. |

Đọc bảng theo chiều "nhượng bộ điều gì", ta thấy kỹ thuật xấp xỉ nhượng bộ **tính tối ưu**, kỹ thuật ngẫu nhiên nhượng bộ **tính chắc chắn** (của kết quả hoặc của thời gian chạy), còn kỹ thuật hạn chế và tham số hóa nhượng bộ **tính tổng quát** của bài toán: thay vì giải mọi dữ liệu, ta chỉ giải nhanh một lớp dữ liệu có cấu trúc đặc biệt, ví dụ đồ thị dạng cây hoặc đồ thị có bậc nhỏ. Heuristic là mức thỏa hiệp mạnh nhất, vì nó có thể không đưa ra bảo đảm nào cả, chỉ dựa vào kinh nghiệm rằng phương pháp "thường chạy tốt".

### Bốn phương pháp được trình bày

Bài này đi sâu vào 4 phương pháp: tham lam, trực tuyến, ngẫu nhiên và xấp xỉ. Mỗi phương pháp **nhượng bộ** một điều khác nhau và vì thế cũng cần một **thước đo** khác nhau để đánh giá xem sự nhượng bộ đó có đáng hay không. Bảng sau tóm tắt bốn phương pháp theo ba câu hỏi: nhượng bộ điều gì, đổi lại được gì, và đo bằng gì.

| Phương pháp | Nhượng bộ điều gì | Đổi lại được gì | Thước đo đánh giá |
|---|---|---|---|
| **Tham lam** | Có thể mất tính tối ưu toàn cục (chọn tối ưu cục bộ, không quay lại) | Rất nhanh, thường $O(n\log n)$ thay vì $O(2^n)$ | Chứng minh tính đúng và tính tối ưu |
| **Trực tuyến** | Không biết trước dữ liệu tương lai | Ra quyết định ngay khi dữ liệu đến, xử lý tuyến tính | Tỉ lệ cạnh tranh (competitive ratio) |
| **Ngẫu nhiên** | Tính tất định: kết quả có thể sai với xác suất nhỏ, hoặc thời gian chạy là ngẫu nhiên | Thời gian trung bình tốt, thuật toán đơn giản | Xác suất đúng, kỳ vọng thời gian chạy |
| **Xấp xỉ** | Nghiệm không tối ưu chính xác | Thời gian đa thức cho bài toán NP-khó | Sai số tương đối, hệ số chính xác |

Có thể thấy bốn phương pháp xếp theo một trình tự hợp lý. Phương pháp tham lam vẫn có toàn bộ dữ liệu và với nhiều bài toán vẫn đạt được nghiệm tối ưu; nó chỉ từ bỏ việc xem xét lại các lựa chọn đã làm. Phương pháp trực tuyến mất thêm một thứ nữa là **thông tin về tương lai**, nên phải so mình với một thuật toán "biết trước tương lai". Phương pháp ngẫu nhiên từ bỏ **tính tất định**, chấp nhận rằng kết quả hay thời gian chạy phụ thuộc vào may rủi. Cuối cùng, phương pháp xấp xỉ từ bỏ hẳn **tính tối ưu**, nhưng bù lại có được bảo đảm định lượng về khoảng cách tới tối ưu.

Để dễ so sánh, **mỗi phương pháp được trình bày theo cùng một khung**, lấy khung của phương pháp tham lam làm mẫu. Đầu tiên là **ý tưởng phương pháp**, trả lời câu hỏi phương pháp nhượng bộ điều gì và vì sao sự nhượng bộ đó hợp lý. Tiếp theo là **lược đồ và độ phức tạp**, đưa ra khung thuật toán tổng quát và cách đánh giá chi phí của nó. Phần thứ ba là **chứng minh tính đúng**, xem lời giải có hợp lệ không và "tốt" đến mức nào so với tối ưu. Phần thứ tư là một **bài toán kinh điển**, được giải đầy đủ theo các bước trên để minh họa cho phương pháp. Cuối cùng là **các bài toán khác** mà slide nêu ra.

*[Bổ sung: trong slide, chỉ phương pháp tham lam có đủ khung này. Với ba phương pháp còn lại, phần lược đồ, chứng minh và bài toán kinh điển phần lớn do nhóm bổ sung, và đều được đánh dấu **[Bổ sung]**.]*

---

## 1. Phương pháp tham lam (Greedy)

*(Slide 3–21)*

Phương pháp tham lam là phương pháp đầu tiên và cũng là phương pháp "gần" với các phương pháp chính xác nhất trong bốn phương pháp thỏa hiệp. Nó vẫn nhắm tới lời giải tối ưu, nhưng thay vì xem xét mọi khả năng như vét cạn hay quay lui, nó chỉ đi theo **một** con đường duy nhất được dẫn dắt bởi các lựa chọn "có vẻ tốt nhất" ở từng bước. Phần này trình bày ý tưởng, lược đồ chung, cách chứng minh tính đúng, rồi áp dụng toàn bộ khung đó cho bài toán lập lịch sử dụng tài nguyên.

### 1.1. Ý tưởng phương pháp

*(Slide 4–6)*

**Ý tưởng** của phương pháp tham lam là xây dựng lời giải từng bước một. Ở mỗi giai đoạn, ta chấp nhận lựa chọn **"có vẻ" tốt nhất** tại thời điểm đó, tức là lựa chọn tối ưu cục bộ, và hy vọng rằng chuỗi các lựa chọn cục bộ này sẽ dẫn tới **lời giải tối ưu toàn cục**. Chữ "hy vọng" ở đây rất quan trọng: thuật toán không tự kiểm tra xem các lựa chọn của nó có thực sự dẫn tới tối ưu hay không, mà việc đó phải được chứng minh riêng cho từng bài toán (mục 1.3).

$$\text{Lựa chọn tối ưu cục bộ} \;\Longrightarrow\; \text{Lời giải tối ưu toàn cục (hy vọng)}$$

**Ví dụ mở đầu – Bài toán đổi tiền.** Giả sử cần đổi 78 nghìn đồng bằng các tờ mệnh giá 50, 10, 5 và 1 nghìn sao cho **số tờ ít nhất**. Một người bán hàng bình thường sẽ làm như sau mà không cần suy nghĩ nhiều: trước hết sắp các mệnh giá theo thứ tự giảm dần, sau đó với mỗi mệnh giá lấy tối đa số tờ có thể mà không vượt quá số tiền còn lại. Lý do rất trực quan: mỗi tờ mệnh giá lớn "gánh" được nhiều tiền nhất, nên dùng càng nhiều tờ lớn thì càng ít tờ phải dùng. Với 78 nghìn, ta lấy một tờ 50 (còn 28), hai tờ 10 (còn 8), một tờ 5 (còn 3) và ba tờ 1:

$$78 = 1 \times 50 + 2 \times 10 + 1 \times 5 + 3 \times 1 \quad\Rightarrow\quad 7 \text{ tờ}$$

Mỗi quyết định ở đây chỉ nhìn vào số tiền còn lại và mệnh giá đang xét, không hề cân nhắc các phương án khác. Đó chính là bản chất "tham lam".

**Hai tính chất giúp chiến lược tham lam hiệu quả.** Không phải bài toán nào cũng giải được bằng tham lam. Những bài toán giải được thường có hai tính chất. Thứ nhất là **tính chất lựa chọn tham lam** (greedy-choice property): có thể đạt được giải pháp tối ưu toàn cục bằng cách thực hiện các lựa chọn tối ưu cục bộ, nghĩa là luôn tồn tại một lời giải tối ưu chứa lựa chọn tham lam đầu tiên. Thứ hai là **tính chất cấu trúc con tối ưu** (optimal substructure): giải pháp tối ưu của bài toán chứa trong nó các giải pháp tối ưu của các bài toán con. Hai tính chất này bổ sung cho nhau. Tính chất thứ nhất cho phép ta "chốt" lựa chọn đầu tiên mà không sợ đi sai hướng; sau khi chốt, phần việc còn lại là một bài toán con cùng dạng, và tính chất thứ hai bảo đảm rằng giải tối ưu bài toán con đó rồi ghép với lựa chọn đã chốt sẽ được lời giải tối ưu cho bài toán ban đầu. Lặp lại lập luận này, ta được cả chuỗi lựa chọn tham lam. Tính chất cấu trúc con tối ưu cũng là nền tảng của quy hoạch động; điểm khác là quy hoạch động phải giải **mọi** bài toán con rồi mới chọn, còn tham lam chỉ giải **một** bài toán con duy nhất, nên nhanh hơn nhiều.

**Ba yêu cầu với lựa chọn ở mỗi bước.** Mỗi lựa chọn mà thuật toán tham lam thực hiện phải thỏa ba yêu cầu. Trước hết, lựa chọn phải **khả thi** (feasible), tức là thỏa mãn các ràng buộc của bài toán; chẳng hạn trong bài đổi tiền, không được lấy một tờ có mệnh giá lớn hơn số tiền còn lại. Trong số các lựa chọn khả thi, thuật toán lấy lựa chọn **tối ưu cục bộ** (locally optimal), là lựa chọn tốt nhất theo một tiêu chí được định trước, ví dụ mệnh giá lớn nhất. Cuối cùng, lựa chọn đã thực hiện là **không thể thay đổi** (irrevocable): một khi đã chọn thì các bước sau không được xem xét lại hay hủy bỏ nó, tức là **không có quay lui**.

> Tính "không thể thay đổi" là điểm khác biệt cốt lõi so với quay lui/nhánh cận, và cũng là chỗ thể hiện **sự thỏa hiệp**: ta bỏ qua việc xem xét lại để đổi lấy tốc độ. Quay lui có thể "hối hận" và thử lại, nên nó tìm được tối ưu nhưng phải trả giá bằng thời gian mũ. Tham lam không bao giờ hối hận, nên nó chạy rất nhanh, nhưng nếu bài toán không có hai tính chất nói trên thì một lựa chọn sai ở đầu sẽ không bao giờ được sửa.

### 1.2. Lược đồ và độ phức tạp

*(Slide 7–9)*

#### Lược đồ

**Thành phần của một thuật toán tham lam.** Dữ liệu vào (**Input**) là $A$, tập các đối tượng ứng viên có thể đưa vào lời giải. Dữ liệu ra (**Output**) là một tập $S = \{x_1, x_2, \dots, x_n\}$ với $x_i \in A$, được chọn sao cho hàm mục tiêu $f(S)$ đạt giá trị tối ưu. Để đi từ $A$ tới $S$, thuật toán dựa vào bốn hàm chức năng, mỗi hàm đảm nhận một phần trong ba yêu cầu ở mục 1.1. Hàm lựa chọn `BestSelect(A)` xác định đối tượng tốt nhất ở mỗi giai đoạn; đây là nơi thể hiện **tiêu chí tham lam** (yêu cầu tối ưu cục bộ), và cũng là phần quyết định thuật toán đúng hay sai. Đối tượng tốt nhất chưa chắc đã dùng được, nên hàm kiểm tra tính khả thi `Acceptable(S, x)` cho biết đối tượng vừa chọn có được đưa vào nghiệm hay không, tức là việc thêm $x$ có làm $S$ vi phạm ràng buộc nào của bài toán không (yêu cầu khả thi). Nếu được chấp nhận, hàm `Integrate(S, x)` đưa lựa chọn đó vào nghiệm, và một khi đã đưa vào thì không lấy ra nữa (yêu cầu không thể thay đổi). Cuối cùng, hàm `Is_solution(S)` kiểm tra lời giải đã được xây dựng xong hay chưa, để thuật toán có thể dừng ngay khi đủ mà không phải duyệt hết $A$.

**Lược đồ tổng quát.** Ghép các hàm trên lại, ta được lược đồ dưới đây. Vòng lặp chạy chừng nào còn ứng viên và lời giải chưa hoàn chỉnh; mỗi lần lặp lấy ra ứng viên tốt nhất, loại nó khỏi $A$ để không xét lại lần nữa, rồi đưa vào nghiệm nếu khả thi. Ứng viên bị từ chối cũng bị loại vĩnh viễn: đó là mặt thứ hai của tính "không thể thay đổi".

```text
Greedy(A) ≡                       // Tìm lời giải tối ưu trên bộ dữ liệu A
    S = ∅;
    while (A ≠ ∅ and !Is_solution(S))
        x = BestSelect(A);        // chọn ứng viên tốt nhất theo tiêu chí tham lam
        A = A \ {x};              // ứng viên đã xét không bao giờ được xét lại
        if (Acceptable(S, x))     // thêm x có giữ S khả thi không?
            Integrate(S, x);      // chấp nhận x, không rút lại về sau
    endw;
    return S;
End.
```

Lược đồ này cho thấy cấu trúc của mọi thuật toán tham lam là **một vòng lặp đơn**, mỗi ứng viên được xét đúng một lần. Đây là nguồn gốc tốc độ của phương pháp và là cơ sở để đánh giá độ phức tạp ở phần tiếp theo.

#### Độ phức tạp

*(Slide 9)*

Trong thực tế, hàm `BestSelect` hiếm khi được cài đặt bằng cách tìm kiếm lại trên toàn bộ $A$ ở mỗi bước, vì như vậy sẽ tốn $O(n)$ cho mỗi lần chọn và $O(n^2)$ cho cả thuật toán. Cách làm phổ biến là chuẩn bị dữ liệu trước, thường bằng cách sắp xếp $A$ theo tiêu chí tham lam, để sau đó việc "chọn phần tử tốt nhất" chỉ đơn giản là lấy phần tử kế tiếp. Vì vậy thuật toán tham lam thường có **hai giai đoạn** với chi phí như sau:

| Giai đoạn | Công việc | Chi phí điển hình |
|---|---|---|
| Xử lý dữ liệu (tạo tập $A$) | Sắp xếp | $O(n\log n)$, với $n = \lvert A \rvert$ |
| | Tính toán, cắt tỉa | $O(n)$ |
| Sinh nghiệm tối ưu | Duyệt và chọn | $O(n)$ |

Từ bảng có thể thấy độ phức tạp tổng thể **thường do giai đoạn xử lý dữ liệu quyết định**: giai đoạn sinh nghiệm chỉ là một lần duyệt tuyến tính, nên nếu có sắp xếp thì cả thuật toán là $O(n\log n)$. So với việc sinh mọi cấu hình nghiệm bằng thử sai, vốn tốn $O(2^n)$ vì phải xét mọi tập con của $A$, đây là một cải thiện rất lớn. Ví dụ với $n = 50$, $2^{50} \approx 10^{15}$ phép thử cần khoảng 12 ngày trên một máy thực hiện $10^9$ phép toán mỗi giây, trong khi $n\log_2 n$ chỉ khoảng 300 phép toán.

### 1.3. Chứng minh tính đúng

*(Slide 10–12)*

Tốc độ của phương pháp tham lam đến từ việc không bao giờ xem xét lại, nên câu hỏi tự nhiên là: liệu chiến lược tham lam có luôn cho kết quả tối ưu không? Câu trả lời của slide là *"Có thể là không, đối với một số bài toán!"*

**Phản ví dụ.** Quay lại bài toán đổi tiền, nhưng bây giờ các mệnh giá là 10, 6 và 1, và cần đổi 55. Chiến lược tham lam lấy năm tờ 10 (còn 5), không lấy được tờ 6 nào, rồi phải lấy năm tờ 1, tổng cộng 10 tờ. Tuy nhiên vẫn có những cách đổi tốt hơn:

| Cách đổi | Phân tích | Số tờ |
|---|---|---|
| Tham lam | $55 = 5 \times 10 + 5 \times 1$ | **10** |
| Không tham | $55 = 4 \times 10 + 2 \times 6 + 3 \times 1$ | 9 |
| Không tham (tối ưu) | $55 = 3 \times 10 + 4 \times 6 + 1 \times 1$ | **8** |

Điều đáng chú ý là cách tối ưu dùng **ít** tờ 10 hơn cách tham lam. Lựa chọn "lấy tối đa tờ 10" tưởng là tốt ở bước đầu, nhưng nó để lại số dư 5 không thể đổi bằng tờ 6, buộc phải dùng nhiều tờ 1. Với các mệnh giá 50/10/5/1 (một hệ tiền "chuẩn"), tham lam cho kết quả tối ưu, còn với 10/6/1 thì không. Cùng một thuật toán, chỉ khác dữ liệu mà kết quả khác hẳn, nên **tính đúng của thuật toán tham lam phụ thuộc vào cấu trúc bài toán và dữ liệu**, và luôn phải được chứng minh chứ không thể mặc nhiên thừa nhận.

**Hai khía cạnh của "tính đúng".** Khi nói một thuật toán tham lam "đúng", ta cần tách bạch hai điều. **Tính đúng của lời giải** nghĩa là lời giải thỏa mãn các ràng buộc và yêu cầu của bài toán: trong bài đổi tiền, tổng mệnh giá các tờ đúng bằng số tiền cần đổi. **Tính tối ưu của lời giải** nghĩa là trong các lời giải đúng, đây là lời giải tốt nhất. Phản ví dụ trên cho thấy hai khía cạnh này độc lập: lời giải 10 tờ vẫn là một cách đổi đúng, chỉ là không tối ưu.

**Nhận định.** Từ đó, slide đưa ra hai nhận định. Với cách tổ chức dữ liệu tốt, thuật toán tham lam cho lời giải **đúng và tối ưu**. Với dữ liệu đặc biệt (không điển hình), thuật toán có thể không cho lời giải tối ưu, nhưng lời giải vẫn là một **"lời giải tốt"**, nghĩa là vẫn có những lời giải kém hơn nó; trong ví dụ đổi 55, cách dùng 55 tờ 1 nghìn còn tệ hơn nhiều. Cần lưu ý sự khác biệt về từ ngữ: "tốt" chỉ có nghĩa là không phải tệ nhất, còn "tốt nhất" mới đồng nghĩa với "tối ưu". Chính ở chỗ này phương pháp tham lam thể hiện tính thỏa hiệp: khi bài toán không có cấu trúc phù hợp, ta chấp nhận một lời giải "tốt" để đổi lấy tốc độ.

**Các kỹ thuật chứng minh.** Mỗi khía cạnh của tính đúng có công cụ chứng minh riêng. Để chứng minh **tính đúng của lời giải** được sinh ra, ta dùng **bất biến vòng lặp** (loop invariant): chỉ ra một tính chất luôn đúng sau mỗi lần lặp của lược đồ `Greedy`, và khi vòng lặp kết thúc thì tính chất đó chính là "lời giải hợp lệ". Việc chứng minh **tính tối ưu** khó hơn nhiều. Cách thường dùng là **phản chứng**: giả sử tồn tại lời giải tốt hơn rồi suy ra mâu thuẫn; khó khăn là không dễ tìm ra mâu thuẫn, và với những bài toán mà tham lam không tối ưu thì đương nhiên không có phản chứng nào. Bên trong lập luận phản chứng, hai kỹ thuật cụ thể hay được dùng là **staying ahead** và **exchange arguments**. Kỹ thuật **staying ahead** ("luôn đi trước") chứng minh rằng ở mọi bước, lời giải tham lam không kém lời giải tối ưu theo một thước đo nào đó, nên đến cuối nó cũng không thể kém hơn; chứng minh ở mục 1.4 dùng đúng kỹ thuật này. Kỹ thuật **exchange arguments** ("đổi chỗ") lấy một lời giải tối ưu bất kỳ rồi biến đổi dần nó thành lời giải tham lam, mỗi lần thay một phần tử, sao cho chất lượng không giảm; khi biến đổi xong, lời giải tham lam có chất lượng ít nhất bằng tối ưu. Cuối cùng, ở mức trừu tượng cao nhất, lý thuyết **matroid** và **greedoid** mô tả các cấu trúc tổ hợp mà trên đó tham lam **luôn** cho kết quả tối ưu: nếu chứng minh được bài toán có cấu trúc matroid thì không cần chứng minh riêng cho thuật toán nữa. Bảng sau tóm tắt các kỹ thuật này:

| Kỹ thuật | Dùng để chứng minh |
|---|---|
| **Bất biến vòng lặp** (loop invariant) | Tính đúng của lời giải được sinh ra |
| **Phản chứng** | Tính tối ưu của lời giải. Khó: không dễ tìm được phản chứng, hoặc không có phản chứng. |
| **Staying ahead** | Lời giải tham lam luôn "đi trước", không kém lời giải tối ưu ở mọi bước |
| **Exchange arguments** | Biến đổi dần lời giải tối ưu thành lời giải tham lam mà không làm giảm chất lượng |
| **Matroid, Greedoid** | Các cấu trúc tổ hợp đảm bảo tham lam luôn cho kết quả tối ưu |

> Tài liệu tham khảo được slide gợi ý: *"Proof methods and greedy algorithms"*, Magnus Lie Hetland, 5/2008.

### 1.4. Bài toán kinh điển: Lập lịch sử dụng tài nguyên (Activity Selection)

*(Slide 13–20)*

Bài toán lập lịch sử dụng tài nguyên là ví dụ tiêu biểu để minh họa trọn vẹn phương pháp tham lam: chiến lược rất đơn giản, thuật toán ngắn, nhưng cả tính đúng lẫn tính tối ưu đều chứng minh được một cách chặt chẽ.

#### Phát biểu bài toán

Có $n$ hoạt động cùng muốn dùng **một** tài nguyên, chẳng hạn nhiều cuộc họp cùng đăng ký một phòng họp. Hoạt động thứ $i$ diễn ra từ thời điểm bắt đầu $s_i$ tới thời điểm kết thúc $f_i$ (với $s_i < f_i$), và trong khoảng thời gian đó nó độc chiếm tài nguyên. Hai hoạt động chỉ cùng được thực hiện nếu khoảng thời gian của chúng không chồng lấn, tức là hoạt động này kết thúc trước hoặc đúng lúc hoạt động kia bắt đầu. Yêu cầu là **tìm dãy gồm nhiều hoạt động nhất có thể thực hiện được**, các hoạt động trong dãy đôi một không chồng lấn. Lưu ý rằng mục tiêu là **số lượng** hoạt động, không phải tổng thời gian sử dụng tài nguyên.

**Dữ liệu ví dụ.** Ta sẽ dùng bộ dữ liệu 9 hoạt động sau trong suốt mục này:

| $i$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| $s_i$ | 1 | 2 | 4 | 1 | 5 | 8 | 9 | 11 | 13 |
| $f_i$ | 3 | 5 | 7 | 8 | 9 | 10 | 11 | 14 | 16 |

**Mô hình hóa.** Để làm việc một cách chính xác, ta biểu diễn mỗi hoạt động là một cặp thời điểm. Dữ liệu vào là tập

$$A = \{a_i \mid a_i = (a_i.s,\ a_i.f),\ a_i.s < a_i.f,\ i = 1..n\}.$$

Dữ liệu ra là một dãy $S = \langle a'_1, a'_2, \dots, a'_m \rangle \subseteq A$ thỏa điều kiện nối tiếp $a'_i.s \ge a'_{i-1}.f$ với mọi $i = 2..m$, nghĩa là mỗi hoạt động bắt đầu không sớm hơn lúc hoạt động trước nó kết thúc, và $m$ đạt giá trị lớn nhất. Viết lời giải thành một **dãy** có thứ tự (thay vì một tập) giúp điều kiện không chồng lấn chỉ cần kiểm tra giữa các phần tử liền kề.

#### Chiến lược tham lam

Câu hỏi then chốt là: nên ưu tiên hoạt động nào trước? **Trực giác** là chọn hoạt động **kết thúc sớm nhất**, vì hoạt động đó trả lại tài nguyên sớm nhất, để lại nhiều thời gian nhất cho các hoạt động phía sau. Để hiện thực trực giác này, trước hết ta sắp xếp các hoạt động theo thứ tự **tăng dần của thời gian kết thúc**. Thuật toán bắt đầu với $a_1$, hoạt động kết thúc sớm nhất trong tất cả. Ở bước thứ $i$, khi đã có dãy $\langle a'_1, \dots, a'_{i-1}\rangle$, thuật toán chọn hoạt động $a'_i$ vừa **có thể tiếp nối** sau hoạt động cuối, tức là $a'_i.s \ge a'_{i-1}.f$, vừa **có thời gian kết thúc sớm nhất** trong số các hoạt động còn lại. Vì danh sách đã được sắp theo $f$, hoạt động "kết thúc sớm nhất trong số các hoạt động tiếp nối được" chính là hoạt động **đầu tiên** tiếp nối được khi duyệt từ trái sang phải, nên không cần tìm kiếm gì thêm.

> **[Bổ sung] Vì sao không chọn theo tiêu chí khác?** Một số tiêu chí nghe cũng hợp lý nhưng lại sai. Chọn hoạt động **bắt đầu sớm nhất** thất bại với dữ liệu $(1, 10), (2, 3), (4, 5)$: tiêu chí này chọn $(1, 10)$ và chặn mất hai hoạt động còn lại, trong khi tối ưu là 2. Chọn hoạt động **ngắn nhất** thất bại với $(1, 5), (4, 6), (5, 10)$: hoạt động ngắn nhất $(4, 6)$ chồng lấn với cả hai hoạt động kia, nên chỉ được 1, trong khi $(1, 5)$ và $(5, 10)$ nối tiếp được với nhau. Điều này một lần nữa cho thấy việc chọn đúng tiêu chí tham lam là phần quan trọng nhất, và chỉ có chứng minh mới khẳng định được tiêu chí nào đúng.

#### Thuật toán

Áp dụng lược đồ `Greedy` ở mục 1.2 với tiêu chí "kết thúc sớm nhất", ta có thuật toán sau. Ở đây việc sắp xếp đóng vai trò `BestSelect`, điều kiện `aj.s >= ai.f` đóng vai trò `Acceptable`, còn việc ghép $a_j$ vào cuối dãy là `Integrate`. Biến $i$ lưu chỉ số hoạt động được chọn gần nhất, nên chỉ cần so sánh với một hoạt động thay vì với cả dãy $S$.

```text
Activity_Selector(A) ≡
    Sort(A);            // Sắp A = {a1, a2, ..., an} sao cho ai.f ≤ ai+1.f với mọi i
    S = <a1>;           // Dãy có thứ tự các hoạt động được chọn
    i = 1;              // Chỉ số hoạt động được chọn gần nhất
    for (j = 2..n)
        if (aj.s >= ai.f)   // aj bắt đầu sau khi hoạt động cuối đã chọn kết thúc
            S = S ∪ <aj>;   // Ghép aj vào sau dãy S
            i = j;
        endif;
    endfor;
    return S;
End.
```

#### Chạy tay trên ví dụ

Dữ liệu trong bảng ví dụ đã được sắp theo $f$ tăng dần, nên có thể duyệt trực tiếp. Ở mỗi bước, ta so sánh thời điểm bắt đầu của hoạt động đang xét với thời điểm kết thúc của hoạt động cuối cùng đã chọn:

| Bước | Hoạt động xét $(s, f)$ | Hoạt động cuối đã chọn kết thúc lúc | Điều kiện $s \ge f_{\text{cuối}}$ | Kết quả |
|---|---|---|---|---|
| Khởi tạo | $a_1 = (1, 3)$ | – | – | **Chọn** |
| $j=2$ | $a_2 = (2, 5)$ | 3 | $2 \ge 3$? Không | Bỏ |
| $j=3$ | $a_3 = (4, 7)$ | 3 | $4 \ge 3$? Có | **Chọn** |
| $j=4$ | $a_4 = (1, 8)$ | 7 | $1 \ge 7$? Không | Bỏ |
| $j=5$ | $a_5 = (5, 9)$ | 7 | $5 \ge 7$? Không | Bỏ |
| $j=6$ | $a_6 = (8, 10)$ | 7 | $8 \ge 7$? Có | **Chọn** |
| $j=7$ | $a_7 = (9, 11)$ | 10 | $9 \ge 10$? Không | Bỏ |
| $j=8$ | $a_8 = (11, 14)$ | 10 | $11 \ge 10$? Có | **Chọn** |
| $j=9$ | $a_9 = (13, 16)$ | 14 | $13 \ge 14$? Không | Bỏ |

**Kết quả** là $S = \langle a_1, a_3, a_6, a_8 \rangle$, gồm **4 hoạt động**. Có thể nhận thấy mỗi hoạt động bị loại là do nó bắt đầu trước khi hoạt động vừa chọn kết thúc; chẳng hạn $a_4 = (1, 8)$ tuy bắt đầu rất sớm nhưng kéo dài tới lúc 8, chồng lên cả $a_1$ lẫn $a_3$. Biểu đồ thời gian dưới đây cho thấy bốn hoạt động được chọn nối tiếp nhau, không chồng lấn:

```text
Thời gian:  1  2  3  4  5  6  7  8  9 10 11 12 13 14
a1          [=====]
a3                   [========]
a6                               [=====]
a8                                        [========]
```

Biểu đồ cũng gợi ý vì sao không thể làm tốt hơn: giữa các hoạt động được chọn gần như không có khoảng trống đủ lớn để chen thêm một hoạt động nào khác. Phần chứng minh tính tối ưu bên dưới sẽ biến nhận xét này thành lập luận chặt chẽ.

#### Độ phức tạp

*(Slide 17)*

Thuật toán gồm đúng hai giai đoạn như lược đồ chung ở mục 1.2. Giai đoạn xử lý dữ liệu là bước sắp xếp `Sort(A)`, tốn $O(n\log n)$ nếu dùng một thuật toán sắp xếp hiệu quả như sắp xếp trộn. Giai đoạn sinh nghiệm là vòng lặp `for` duyệt qua $n - 1$ hoạt động, mỗi lần chỉ thực hiện một phép so sánh và có thể một phép ghép vào cuối dãy, nên tốn $O(n)$. **Tổng cộng, thuật toán chạy trong $O(n\log n)$**, và bước sắp xếp là bước chi phối. Nếu dữ liệu đã được sắp sẵn theo thời gian kết thúc, như trong ví dụ, thì thuật toán chỉ còn $O(n)$.

#### Chứng minh tính đúng của lời giải (bất biến vòng lặp)

*(Slide 18–19)*

Trước hết ta chứng minh rằng dãy mà thuật toán trả về là một lời giải hợp lệ, tức là các hoạt động trong đó thực sự nối tiếp nhau. Để phát biểu bất biến, ta cần một khái niệm trung gian. **Định nghĩa:** dãy con hoạt động $S = \langle a_{k_1}, a_{k_2}, \dots, a_{k_m} \rangle$ được gọi là **dãy triển vọng (promising)** nếu nó thỏa mãn yêu cầu chọn hoạt động của bài toán, nghĩa là các hoạt động nối tiếp nhau và không chồng lấn, hay nói cách khác nó là một đoạn con của lời giải cần tìm.

**Bất biến vòng lặp** được phát biểu như sau: sau khi xét các hoạt động từ $a_1$ tới $a_i$, thì $S = \langle a_{k_1}, \dots, a_{k_m} \rangle$, với $a_{k_m}$ là hoạt động cuối cùng được chọn trong số đó, là một dãy triển vọng. Ta chứng minh bất biến theo ba bước quen thuộc.

**Khởi tạo.** Trước vòng lặp, $S = \langle a_1 \rangle$ chỉ có một phần tử. Một dãy một phần tử không thể có hai hoạt động chồng lấn nhau, nên nó hiển nhiên là dãy triển vọng.

**Duy trì.** Giả sử sau lần lặp thứ $i$ ta có dãy triển vọng $S$. Ở lần lặp $i+1$, thuật toán xét $a_{i+1}$ và có hai trường hợp. Nếu $a_{i+1}$ **không** được đưa vào $S$ thì $S$ giữ nguyên, nên vẫn là dãy triển vọng. Nếu $a_{i+1}$ **được** đưa vào thì ta có dãy mới $S' = \langle a_{k_1}, \dots, a_{k_m}, a_{i+1} \rangle$. Phần đầu $\langle a_{k_1}, \dots, a_{k_m} \rangle$ là dãy triển vọng theo giả thiết, còn điều kiện chấp nhận $a_{i+1}.s \ge a_{k_m}.f$ bảo đảm hoạt động mới bắt đầu sau khi hoạt động cuối kết thúc. Vì các hoạt động trong $S$ đã nối tiếp nhau và $a_{k_m}$ là hoạt động kết thúc muộn nhất trong đó (do $A$ đã được sắp theo $f$), $a_{i+1}$ không chồng lấn với bất kỳ hoạt động nào trước đó. Vậy $S'$ vẫn là dãy triển vọng.

**Kết thúc.** Vòng lặp dừng sau đúng $n-1$ lần lặp, khi đã xét hết các hoạt động từ $a_1$ tới $a_n$. Theo bất biến, lúc đó $S$ là một dãy triển vọng, tức là một dãy hoạt động thỏa mãn điều kiện của bài toán.

$\Rightarrow$ **Tính đúng của lời giải được chứng minh.** Cần nhấn mạnh rằng chứng minh này mới chỉ khẳng định lời giải là **hợp lệ**, chưa nói gì về việc nó có nhiều hoạt động nhất hay không. Đó là nội dung của phần tiếp theo.

#### Chứng minh tính tối ưu (phản chứng)

*(Slide 20)*

Gọi lời giải mà thuật toán tìm được là $S = \langle a'_1, a'_2, \dots, a'_k \rangle$, với $a'_1 = a_1$. Ta dùng phương pháp phản chứng: **giả sử** tồn tại một lời giải hợp lệ $S_1 = \langle a''_1, a''_2, \dots, a''_m \rangle$ tốt hơn, tức là $m > k$, và ta sẽ tìm ra điều vô lý. Không mất tổng quát, các hoạt động trong $S_1$ cũng được viết theo thứ tự thời gian.

Chìa khóa của chứng minh là một **nhận xét** theo tinh thần "staying ahead": với mọi $i \le k$, ta có $a'_i.f \le a''_i.f$. Nói cách khác, ở từng vị trí, hoạt động thứ $i$ của lời giải tham lam luôn kết thúc **không muộn hơn** hoạt động thứ $i$ của lời giải $S_1$. Nhận xét này được chứng minh bằng quy nạp theo $i$.

**Cơ sở.** Với $i = 1$, ta có $a'_1 = a_1$ là hoạt động có thời gian kết thúc sớm nhất trong mọi hoạt động, vì $A$ đã được sắp theo $f$. Do đó $a'_1.f \le a''_1.f$.

**Bước quy nạp.** Giả sử $a'_{r-1}.f \le a''_{r-1}.f$. Vì $S_1$ là lời giải hợp lệ nên $a''_r.s \ge a''_{r-1}.f$, và kết hợp với giả thiết quy nạp ta được $a''_r.s \ge a'_{r-1}.f$. Điều này có nghĩa là $a''_r$ là một ứng viên hợp lệ để đặt ngay sau $a'_{r-1}$ trong lời giải tham lam. Thuật toán luôn chọn hoạt động hợp lệ **kết thúc sớm nhất** trong số các ứng viên như vậy, nên hoạt động nó chọn ở vị trí $r$ kết thúc không muộn hơn $a''_r$, tức là $a'_r.f \le a''_r.f$. Nếu ngược lại $a'_r.f > a''_r.f$ thì thuật toán đã phải chọn $a''_r$ vào vị trí $r$ thay vì $a'_r$, mâu thuẫn với cách thuật toán hoạt động.

**Suy ra điều vô lý.** Áp dụng nhận xét với $i = k$, ta có $a'_k.f \le a''_k.f$. Vì $m > k$ nên trong $S_1$ còn có hoạt động $a''_{k+1}$, và nó thỏa

$$a''_{k+1}.s \ge a''_k.f \ge a'_k.f,$$

tức là $a''_{k+1}$ bắt đầu sau khi hoạt động cuối cùng của $S$ kết thúc, và vẫn có thể ghép thêm vào sau $S$. Nhưng thuật toán chỉ dừng khi đã xét hết mọi hoạt động mà không còn hoạt động nào ghép được, nên nó đã phải chọn $a''_{k+1}$ (hoặc một hoạt động kết thúc sớm hơn) vào vị trí $k+1$. Điều này **vô lý** vì $S$ chỉ có $k$ phần tử. Vậy không tồn tại lời giải nào có nhiều hơn $k$ hoạt động, và $S$ là tối ưu. $\blacksquare$

Chứng minh trên minh họa rõ ý tưởng "staying ahead" đã nêu ở mục 1.3: lời giải tham lam không cần giống lời giải tối ưu, nhưng ở mỗi bước nó luôn "đi trước" (kết thúc sớm hơn hoặc bằng), nên không có lời giải nào có thể vượt qua nó về số lượng.

### 1.5. Một số bài toán khác giải bằng tham lam

*(Slide 21)*

Ngoài bài toán lập lịch, phương pháp tham lam còn là nền tảng của nhiều thuật toán kinh điển. Điểm chung của chúng là đều có một tiêu chí chọn cục bộ đơn giản, và đều đã được chứng minh là cho kết quả tối ưu (với bài toán union-find là cho cấu trúc cây hiệu quả).

**Optimal tape storage (lưu trữ trên băng từ).** Có nhiều tệp cần ghi lên một băng từ, mà băng từ chỉ đọc được tuần tự, nên muốn đọc một tệp phải đi qua mọi tệp nằm trước nó. Chiến lược tham lam là sắp các tệp theo độ dài **tăng dần** rồi ghi theo thứ tự đó. Lý do là tệp ở vị trí đầu được "đi qua" trong mọi lần truy xuất các tệp phía sau, nên đặt tệp ngắn lên đầu sẽ giảm tổng, và do đó giảm thời gian truy xuất trung bình.

**Continuous (fractional) knapsack (cái túi liên tục).** Khác với cái túi 0/1, ở bài toán này ta được phép lấy một phần của đồ vật. Chiến lược tham lam là chọn các vật theo tỉ lệ giá trị/khối lượng **giảm dần**, lấy trọn từng vật cho tới khi túi gần đầy, và vật cuối cùng có thể chỉ lấy một phần cho vừa túi. Vì mỗi đơn vị khối lượng của túi đều được dùng cho loại "hàng" đáng giá nhất còn lại, chiến lược này cho kết quả tối ưu. Cũng chiến lược này, khi áp dụng cho cái túi 0/1, chỉ còn là một thuật toán xấp xỉ (mục 4.5.2).

**Union-find (hợp và tìm tập hợp).** Khi gộp hai tập được biểu diễn bằng cây, chiến lược tham lam là hợp theo hạng hoặc theo kích thước: luôn gắn cây nhỏ (hoặc thấp) hơn vào gốc của cây lớn (hoặc cao) hơn. Cách làm này giữ cho chiều cao của cây tăng chậm, nên thao tác tìm gốc luôn nhanh.

**Shortest path (đường đi ngắn nhất, thuật toán Dijkstra).** Thuật toán Dijkstra tìm đường đi ngắn nhất từ một đỉnh nguồn trên đồ thị có trọng số không âm. Ở mỗi bước, nó chọn đỉnh **chưa xét có khoảng cách tạm thời nhỏ nhất**, coi khoảng cách đó là chính thức và dùng nó để cập nhật các đỉnh kề. Lựa chọn này không bao giờ phải sửa lại, vì với trọng số không âm thì không thể có đường vòng nào khác ngắn hơn đi tới đỉnh đó.

**Minimum spanning tree (cây khung nhỏ nhất, thuật toán Prim và Kruskal).** Cả hai thuật toán đều xây cây khung từng cạnh một theo tiêu chí "cạnh nhỏ nhất". Prim bắt đầu từ một đỉnh, mỗi bước thêm cạnh nhỏ nhất nối cây hiện tại với một đỉnh mới. Kruskal xét các cạnh theo trọng số tăng dần và thêm cạnh nhỏ nhất **không tạo chu trình** với các cạnh đã chọn. Cây khung nhỏ nhất cũng là ví dụ điển hình của cấu trúc matroid nhắc tới ở mục 1.3, và thuật toán Prim còn được dùng làm bước con trong thuật toán xấp xỉ cho bài toán người du lịch (mục 4.5.1).

*[Bổ sung: phần mô tả chiến lược tham lam của từng bài toán do nhóm tóm tắt thêm, slide chỉ liệt kê tên bài toán.]*

---

## 2. Phương pháp trực tuyến (Online)

*(Slide 22–33)*

### 2.1. Ý tưởng phương pháp

*(Slide 23)*

Mọi thuật toán ta đã gặp ở phần 1 và ở phương pháp tham lam đều ngầm giả định một điều: trước khi thuật toán bắt đầu chạy, toàn bộ dữ liệu vào đã nằm sẵn trong tay. Thuật toán sắp xếp được nhìn thấy cả dãy số, thuật toán lập lịch được biết mọi hoạt động cùng thời điểm bắt đầu và kết thúc của chúng. Những thuật toán như vậy được gọi là **thuật toán ngoại tuyến (offline)**. Tuy nhiên, trong rất nhiều tình huống thực tế, giả định này không đúng: yêu cầu của người dùng đến một máy chủ, các gói tin đi qua một bộ định tuyến, các lệnh truy xuất bộ nhớ của một chương trình đều xuất hiện **dần dần theo thời gian**, và hệ thống phải phản hồi mỗi yêu cầu ngay khi nó xuất hiện. Thuật toán làm việc trong điều kiện đó được gọi là **thuật toán trực tuyến (online)**. Bảng dưới đây đặt hai loại thuật toán cạnh nhau:

| | Thuật toán ngoại tuyến (offline) | Thuật toán trực tuyến (online) |
|---|---|---|
| **Dữ liệu vào** | Nhập **toàn bộ một lần** trước khi thuật toán chạy | **Không** có toàn bộ trước khi chạy, do giới hạn bộ nhớ hoặc do bản chất dữ liệu (đến dần theo thời gian) |
| **Quyết định** | Dựa trên toàn bộ thông tin | Tại mỗi bước **phải đưa ra phương án** mà không biết dữ liệu tiếp theo |

Điểm khác biệt nằm ở hàng thứ hai. Không có toàn bộ dữ liệu từ đầu chưa phải là vấn đề lớn; vấn đề là thuật toán online **không được phép chờ** tới khi có đủ thông tin rồi mới quyết định. Có hai nguyên nhân dẫn tới tình trạng này. Nguyên nhân thứ nhất là **giới hạn bộ nhớ**: dữ liệu quá lớn để lưu lại toàn bộ rồi mới xử lý, như luồng dữ liệu mạng hay nhật ký truy cập. Nguyên nhân thứ hai là **bản chất của dữ liệu**: tương lai chưa xảy ra, nên dù có bao nhiêu bộ nhớ thì thuật toán cũng không thể biết người dùng sẽ yêu cầu gì vào ngày mai.

**Ý tưởng:** dữ liệu vào được mô hình hóa thành một dãy yêu cầu $\sigma = \langle \sigma_1, \sigma_2, \dots \rangle$ đến **lần lượt**. Khi yêu cầu $\sigma_t$ đến, thuật toán phải quyết định $x_t$ **ngay**, và quyết định này chỉ được dựa vào những gì đã biết, tức là $\sigma_1, \dots, \sigma_t$. Thuật toán không biết các yêu cầu tiếp theo, và thường cũng không biết tổng cộng sẽ có bao nhiêu yêu cầu. Chính vì không biết dãy yêu cầu dài bao nhiêu nên thuật toán không thể "lên kế hoạch" cho cả quá trình như thuật toán offline.

Vậy khi không biết tương lai, thuật toán online lấy gì làm căn cứ? Slide nêu hai cách tiếp cận. Cách thứ nhất là **dự đoán quy luật phân bố** của dữ liệu: nếu biết hoặc ước lượng được dữ liệu thường có dạng như thế nào (ví dụ chương trình hay truy cập lại các trang vừa dùng), thuật toán có thể quyết định sao cho tốt trong trường hợp điển hình. Cách thứ hai là **xử lý theo trường hợp xấu nhất**: thuật toán không giả định gì về tương lai mà tìm quyết định sao cho dù tương lai diễn ra theo hướng bất lợi nhất, kết quả vẫn không quá tệ. Cách thứ hai dẫn tới khái niệm phân tích cạnh tranh ở mục 2.3, và là cách tiếp cận chính của bài này.

**[Bổ sung] Ba đặc trưng của một quyết định online**, đặt cạnh ba yêu cầu với lựa chọn tham lam ở mục 1.1. Ở phương pháp tham lam, mỗi lựa chọn phải khả thi, tối ưu cục bộ và không thể thay đổi. Quyết định online cũng có ba đặc trưng tương tự, nhưng đặc trưng thứ hai mang ý nghĩa khác hẳn:

| Đặc trưng | Ý nghĩa |
|---|---|
| **Khả thi** | Quyết định phải đáp ứng được yêu cầu vừa đến (ví dụ: trang được yêu cầu phải có mặt trong cache). |
| **Chỉ dựa vào quá khứ** | $x_t$ chỉ phụ thuộc $\sigma_1, \dots, \sigma_t$, không được "nhìn trước" $\sigma_{t+1}, \sigma_{t+2}, \dots$ |
| **Không thể thay đổi** | Đã mua giày, đã từ chối ứng viên, đã xóa trang khỏi cache thì không rút lại được. |

Đặc trưng **khả thi** nói rằng thuật toán không được "lờ đi" một yêu cầu: khi chương trình cần một trang bộ nhớ thì trang đó phải được nạp vào cache, khi người chơi ra sân trượt tuyết thì phải có giày, bằng cách thuê hoặc mua. Đặc trưng **chỉ dựa vào quá khứ** là ràng buộc định nghĩa nên thuật toán online: quyết định $x_t$ là một hàm của $\sigma_1, \dots, \sigma_t$, không được phụ thuộc vào các yêu cầu sau. Ở phương pháp tham lam, thuật toán *chọn* chỉ nhìn cục bộ dù có toàn bộ dữ liệu; còn ở đây thuật toán *buộc phải* nhìn cục bộ vì không có thông tin nào khác. Cuối cùng, đặc trưng **không thể thay đổi** phản ánh thực tế rằng hậu quả của quyết định đã xảy ra: tiền mua giày đã trả, ứng viên bị từ chối đã nhận việc ở nơi khác, trang bị xóa khỏi cache muốn dùng lại thì phải nạp lại và chịu thêm một lần miss.

> **[Bổ sung]** Tham lam và online đều **không quay lui**, nhưng khác nhau ở lượng thông tin: thuật toán tham lam có toàn bộ dữ liệu trong tay (dù chỉ dùng thông tin cục bộ để chọn), còn thuật toán online **buộc phải** quyết định khi thiếu thông tin. **Sự thỏa hiệp:** chấp nhận chi phí cao hơn lời giải tối ưu (lời giải tính được khi đã biết toàn bộ dữ liệu) để phản hồi được ngay khi dữ liệu đến.

Nói cách khác, cái mà phương pháp online nhượng bộ không phải là thời gian chạy hay tính chính xác của từng bước, mà là **chất lượng tổng thể** của dãy quyết định. Đây là cái giá không tránh được: dù thuật toán thông minh đến đâu, khi không biết tương lai thì luôn có những tình huống nó ra quyết định kém hơn một người "biết trước". Mục tiêu của thiết kế vì vậy không phải là tránh hoàn toàn cái giá này, mà là giữ nó trong một giới hạn đo được.

### 2.2. Lược đồ và độ phức tạp

*(Slide 24; phần lược đồ là [Bổ sung])*

#### Lược đồ

Để tiện so sánh với phương pháp tham lam, ta mô tả thuật toán online theo cùng một khung: dữ liệu vào, kết quả ra và các hàm chức năng.

**Thành phần của một thuật toán online:** dữ liệu vào là dãy yêu cầu $\sigma = \langle \sigma_1, \sigma_2, \dots, \sigma_n \rangle$, đến lần lượt và có độ dài $n$ không biết trước. Kết quả ra là dãy quyết định $\langle x_1, x_2, \dots, x_n \rangle$, mỗi quyết định ứng với một yêu cầu, sao cho tổng chi phí $ALG(\sigma) = \sum_t cost(x_t)$ càng nhỏ càng tốt (hoặc tổng lợi ích càng lớn càng tốt, với bài toán cực đại). Thuật toán được ghép từ bốn hàm chức năng. Hàm `Receive()` nhận yêu cầu tiếp theo; thuật toán không có cách nào gọi trước để xem các yêu cầu sau. Hàm `Decide(S, σt)` là **quy tắc ra quyết định**, phần cốt lõi của thuật toán; nó chỉ được dùng hai thứ: yêu cầu hiện tại $\sigma_t$ và trạng thái $S$. Trạng thái $S$ đóng vai trò **bản tóm tắt quá khứ**, ví dụ số lần đã chơi trong bài thuê hay mua, hay danh sách các trang trong cache cùng thời điểm dùng gần nhất trong bài thay trang. Hàm `Cost(S, x, σt)` tính chi phí phải trả cho quyết định $x$. Cuối cùng, hàm `Update(S, x, σt)` cập nhật trạng thái sau khi thực hiện quyết định, để lần sau `Decide` có thông tin mới nhất.

Ghép các hàm này lại, ta được lược đồ tổng quát sau:

**Lược đồ tổng quát:**

```text
Online(σ) ≡                        // σ = <σ1, σ2, ...> đến lần lượt
    S = S0;  total = 0;            // trạng thái ban đầu
    while (còn yêu cầu đến)
        σt = Receive();
        x = Decide(S, σt);         // không được biết σt+1, σt+2, ...
        total = total + Cost(S, x, σt);
        S = Update(S, x, σt);      // quyết định x không thay đổi được về sau
    endw;
    return total;
End.
```

So với lược đồ tham lam ở mục 1.2: `BestSelect(A)` chọn trên **toàn bộ** tập $A$ có sẵn từ đầu, còn `Decide(S, σt)` chỉ chọn được dựa trên **phần dữ liệu đã đến**. Hai lược đồ có hình thức rất giống nhau, đều là một vòng lặp, mỗi vòng đưa ra một lựa chọn và không quay lại. Khác biệt nằm ở chỗ thuật toán tham lam có thể sắp xếp $A$ trước rồi mới duyệt (như Activity Selection sắp theo thời gian kết thúc), còn thuật toán online phải xử lý yêu cầu theo đúng thứ tự chúng đến, không được sắp xếp hay sắp đặt lại. Lưu ý thêm rằng vòng lặp `while (còn yêu cầu đến)` không có điều kiện dừng do thuật toán chủ động: thuật toán dừng khi dãy yêu cầu dừng, và nó không biết trước lúc nào điều đó xảy ra.

#### Độ phức tạp

*(Slide 24)*

Vì mỗi yêu cầu được xử lý đúng một lần, lần lượt và liên tiếp, thời gian chạy của thuật toán online là $O(n \cdot T_{Decide})$, trong đó $T_{Decide}$ là chi phí một lần ra quyết định (gồm cả cập nhật trạng thái). Trong thực tế, quy tắc `Decide` thường rất đơn giản, chỉ tốn $O(1)$ hoặc $O(\log k)$ với $k$ là kích thước trạng thái, nên độ phức tạp **tuyến tính theo kích thước dữ liệu vào**. Điều này không phải ngẫu nhiên: một hệ thống phải phản hồi yêu cầu ngay khi nó đến thì không thể dành nhiều thời gian cho mỗi quyết định, nên quy tắc quyết định buộc phải gọn nhẹ. Bảng dưới tổng hợp chi phí của ba bài toán online sẽ gặp trong bài:

| Bài toán | Quy tắc `Decide` | Chi phí mỗi bước | Tổng |
|---|---|---|---|
| Thuê hay mua | So sánh số lần đã chơi với ngưỡng | $O(1)$ | $O(n)$ |
| Thư ký | So sánh ứng viên với người tốt nhất của pha thử | $O(1)$ | $O(n)$ |
| Thay trang LRU (bảng băm + danh sách liên kết kép) | Đưa trang vừa dùng lên đầu danh sách; khi miss và cache đầy thì xóa trang ở cuối | $O(1)$ | $O(n)$ |

*[Bổ sung: bảng chi phí do nhóm tổng hợp.]*

Cả ba bài toán đều có chi phí $O(1)$ cho mỗi bước. Với bài thuê hay mua và bài thư ký, trạng thái chỉ là một vài con số (số lần đã chơi, hạng tốt nhất của pha thử), nên mỗi bước chỉ là một phép so sánh. Với LRU, trạng thái phức tạp hơn vì phải biết trang nào lâu nhất chưa được dùng; nhưng nhờ kết hợp bảng băm (tìm trang trong cache) với danh sách liên kết kép (giữ thứ tự dùng gần đây), mọi thao tác vẫn là hằng số.

Vì thời gian chạy hầu như luôn tuyến tính, với thuật toán online **câu hỏi chính không phải là chạy nhanh hay chậm, mà là quyết định tốt hay dở**. Đó là nội dung của mục 2.3.

### 2.3. Chứng minh tính đúng

*(Slide 24, 26)*

Cũng như với tham lam, "tính đúng" của thuật toán online có hai khía cạnh, nhưng khía cạnh thứ hai cần được hiểu lại cho phù hợp.

Khía cạnh thứ nhất là **tính đúng của lời giải**, hay **tính khả thi**: mọi quyết định đều phải thỏa ràng buộc của bài toán. Khía cạnh này không có gì khác với thuật toán thông thường. *[Bổ sung]* Ta chứng minh nó bằng **bất biến vòng lặp**, với một bất biến phát biểu về trạng thái sau mỗi yêu cầu, ví dụ: "sau mỗi yêu cầu, cache chứa không quá $k$ trang và chứa trang vừa được yêu cầu". Kiểm tra bất biến đúng lúc khởi tạo và được duy trì qua mỗi lần lặp là đủ để kết luận mọi quyết định đều khả thi.

Khía cạnh thứ hai là **chất lượng của lời giải**, thay cho tính tối ưu. Ở đây ta không thể đòi hỏi thuật toán cho kết quả tối ưu, bởi thuật toán online **không** cho ra một kết quả chính xác duy nhất: quyết định nào là đúng phụ thuộc vào tương lai, mà tương lai thì thuật toán không biết. Ví dụ, mua giày ở lần chơi đầu là quyết định tuyệt vời nếu sau đó chơi trăm lần, nhưng là quyết định tồi nếu sau đó không bao giờ chơi nữa. Vì vậy, theo slide, mục tiêu đặt ra là **giảm thiểu các lỗi chiến lược** (minimizes strategic errors): thuật toán sẽ mắc sai lầm, nhưng sai lầm phải được hạn chế. Điều ta quan tâm là **đánh giá hiệu năng** (performance evaluation), tức là tìm kết quả chấp nhận được tốt nhất trong điều kiện thời gian và không gian cho phép. Để đánh giá hiệu năng một cách định lượng, ta cần một thước đo, và thước đo đó là phân tích cạnh tranh.

#### Phân tích cạnh tranh (competitive analysis)

Ý tưởng của phân tích cạnh tranh là so sánh kết quả của thuật toán online với lời giải tối ưu của thuật toán offline, ký hiệu $OPT$. Có thể hình dung $OPT$ là một thuật toán "biết trước tương lai": nó nhận toàn bộ dãy yêu cầu từ đầu nên luôn đưa ra dãy quyết định tốt nhất. Đây là một mốc so sánh lý tưởng mà không thuật toán online nào đạt được trong mọi trường hợp, nhưng chính vì thế nó cho biết thuật toán online kém mức lý tưởng bao nhiêu. Tỉ lệ giữa hai kết quả được gọi là **tỉ lệ cạnh tranh** (competitive ratio):

$$CR = \frac{\text{Online Algorithm Solution}}{\text{Optimal Solution}}$$

Với bài toán cực tiểu chi phí, thuật toán online không thể rẻ hơn lời giải tối ưu nên $CR \ge 1$. $CR$ càng gần 1 thì thuật toán online càng tốt; $CR = 1$ nghĩa là việc không biết tương lai không gây thiệt hại gì.

> **[Bổ sung] Định nghĩa chặt chẽ.** Thuật toán $ALG$ là **$c$-cạnh tranh** ($c$-competitive) nếu tồn tại hằng số $\alpha$ sao cho với **mọi** dãy yêu cầu $\sigma$:
>
> $$ALG(\sigma) \le c \cdot OPT(\sigma) + \alpha.$$
>
> Tỉ lệ cạnh tranh của $ALG$ là giá trị $c$ nhỏ nhất thỏa mãn điều này. Chữ "mọi" là điểm mấu chốt: $CR$ là bảo đảm cho **trường hợp xấu nhất**. Có thể hình dung một **đối thủ** (adversary) biết rõ thuật toán và cố tình tạo ra dãy yêu cầu tệ nhất cho nó.

Hằng số cộng $\alpha$ trong định nghĩa cho phép bỏ qua một chi phí cố định không phụ thuộc vào độ dài dãy yêu cầu, chẳng hạn chi phí nạp đầy cache lúc ban đầu. Còn hình ảnh "đối thủ" giúp ta suy nghĩ về trường hợp xấu nhất một cách cụ thể: muốn biết thuật toán tệ đến đâu, ta đặt mình vào vị trí một kẻ biết rõ thuật toán sẽ làm gì và cố gắng dựng dãy yêu cầu khiến nó trả giá đắt nhất so với $OPT$.

**[Bổ sung] Phản ví dụ: vì sao cần phân tích cạnh tranh?** Để thấy tại sao cần một thước đo như vậy, hãy xét bài toán thuê hay mua (mục 2.4) với giá mua 500 và giá thuê 50 một lần. Có hai chiến lược "hiển nhiên" mà ai cũng có thể nghĩ tới ngay, nhưng cả hai đều có thể rất tệ:

| Chiến lược | Dữ liệu xấu nhất | Chi phí thuật toán | Chi phí tối ưu | Tỉ lệ |
|---|---|---|---|---|
| Mua ngay lần đầu | Chỉ chơi 1 lần | 500 | 50 | 10 |
| Luôn thuê | Chơi $N$ lần, $N$ lớn | $50N$ | 500 | $N/10 \to \infty$ |

Chiến lược "mua ngay" sẽ tốn gấp 10 lần mức cần thiết nếu người chơi chỉ đi một lần rồi bỏ. Chiến lược "luôn thuê" còn tệ hơn: nếu người chơi đi rất nhiều lần, tổng tiền thuê tăng mãi trong khi lẽ ra chỉ cần bỏ ra 500 để mua, nên tỉ lệ không bị chặn. Mỗi chiến lược tốt với **một** kiểu tương lai và tệ với kiểu còn lại. Phân tích cạnh tranh giúp tìm chiến lược **cân bằng**, không quá tệ với bất kỳ tương lai nào. Đó cũng là cách nhìn thận trọng phù hợp khi ta thực sự không có thông tin gì về tương lai.

**[Bổ sung] Các kỹ thuật chứng minh.** Tương tự phương pháp tham lam có một bộ kỹ thuật chứng minh riêng (mục 1.3), phân tích thuật toán online cũng dựa trên một số kỹ thuật quen thuộc, mỗi kỹ thuật phục vụ một mục đích:

| Kỹ thuật | Dùng để chứng minh |
|---|---|
| **Bất biến vòng lặp** | Tính khả thi của các quyết định |
| **Phân tích trường hợp xấu nhất** | Cận trên $ALG \le c \cdot OPT$: tìm dãy yêu cầu làm tỉ lệ lớn nhất rồi chặn nó (bài thuê hay mua) |
| **Chia pha** (phase partitioning) | Chia dãy yêu cầu thành các pha; trong mỗi pha $ALG$ tốn không quá $c$, còn $OPT$ tốn ít nhất 1 (LRU với cache $k$ trang là $k$-cạnh tranh) |
| **Hàm thế** (potential function) | Phân tích khấu trừ: chứng minh $ALG_t + \Delta\Phi_t \le c \cdot OPT_t$ ở từng bước, cộng lại được $ALG \le c \cdot OPT + \alpha$ (danh sách move-to-front) |
| **Lập luận đối thủ** (adversary argument) | Cận dưới: **mọi** thuật toán online tất định đều có $CR \ge c$; từ đó chứng minh một thuật toán là tốt nhất có thể |
| **Phân tích xác suất** | Thuật toán online có dùng yếu tố ngẫu nhiên (bài thư ký, mục 2.5.1) |

Các kỹ thuật này chia thành hai nhóm theo hướng của bất đẳng thức cần chứng minh. Nhóm thứ nhất chứng minh **cận trên** cho một thuật toán cụ thể, tức là khẳng định "thuật toán này không bao giờ tệ hơn $c$ lần tối ưu". Phân tích trường hợp xấu nhất làm điều đó trực tiếp khi số kiểu dãy yêu cầu đủ ít để xét hết, như bài thuê hay mua. Khi dãy yêu cầu phức tạp hơn, chia pha cho phép so sánh $ALG$ và $OPT$ trên từng đoạn rồi cộng lại; còn hàm thế là kỹ thuật tổng quát hơn, dùng một đại lượng $\Phi$ đo "khoảng cách" giữa trạng thái của $ALG$ và của $OPT$ để bù trừ các bước $ALG$ tốn nhiều với các bước nó tốn ít. Nhóm thứ hai chứng minh **cận dưới**: lập luận đối thủ cho thấy *mọi* thuật toán tất định đều không thể tốt hơn một ngưỡng nào đó. Khi cận trên của một thuật toán trùng với cận dưới chung, ta kết luận thuật toán đó là tốt nhất có thể; mục 2.4 làm đúng điều này cho bài thuê hay mua. Cuối cùng, khi thuật toán online dùng yếu tố ngẫu nhiên, như bài thư ký, chất lượng được đo bằng xác suất hoặc kỳ vọng và cần đến phân tích xác suất.

### 2.4. Bài toán kinh điển: Thuê hay mua (Buy vs. Rent / Ski Rental)

*(Slide 25–27)*

#### Phát biểu

Một người mới tập trượt tuyết đứng trước lựa chọn: giá **mua** giày trượt tuyết là **500 USD**, còn giá **thuê** là **50 USD/lần**. Nên thuê hay mua?

Nếu biết chắc mình sẽ đi chơi bao nhiêu lần thì câu hỏi này rất dễ: đi ít hơn 10 lần thì thuê, đi từ 10 lần trở lên thì mua ngay từ đầu. Cái khó là câu trả lời phụ thuộc vào **số lần sẽ đi chơi**, nhưng con số này **không biết trước**: người chơi có thể thích môn này và đi mãi, cũng có thể bị chấn thương hay chán sau vài lần. Quá trình ra quyết định diễn ra như sau. Tại mỗi lần chơi, nếu trước đó đã mua giày thì không còn gì phải quyết định nữa, và thuật toán coi như kết thúc. Nếu chưa mua, người chơi phải quyết định lần này **thuê hay mua**, và căn cứ duy nhất có được là **số lần đã chơi** cho tới thời điểm đó.

#### Mô hình hóa

Đây là bài toán tối ưu (cực tiểu tổng chi phí) với dữ liệu vào đến lần lượt, mỗi lần chơi là một yêu cầu, nên ta giải bằng thuật toán online. Dữ liệu vào gồm giá thuê và giá mua. Kết quả cần tìm là $t$, **thời điểm mua đạt hiệu quả cao nhất**: chiến lược là thuê ở $t-1$ lần đầu và mua ở lần thứ $t$. Mọi chiến lược tất định đều có dạng này, vì quyết định chỉ phụ thuộc vào số lần đã chơi, nên chiến lược được xác định hoàn toàn bởi lần chơi mà nó chọn mua.

**Quan điểm xử lý** là phân tích cạnh tranh: với mỗi giá trị $t$, ta xác định $CR$ theo $t$, rồi tìm $t$ để $CR$ nhỏ nhất. Nói cách khác, ta không tìm chiến lược tốt nhất cho một tương lai cụ thể, mà tìm chiến lược có trường hợp xấu nhất ít tệ nhất.

*[Bổ sung]* Để lập luận được tổng quát, ta dùng ký hiệu: $B$ là giá mua, $r$ là giá thuê một lần ($B = 500$, $r = 50$), $N$ là số lần chơi thực tế (thuật toán không biết $N$). Chi phí tối ưu offline, khi biết trước $N$, là $OPT(N) = \min(rN,\ B)$: chơi ít thì thuê hết, chơi nhiều thì mua ngay từ đầu.

#### Thuật toán

*[Bổ sung: viết lại chiến lược của slide theo lược đồ online ở mục 2.2.]*

Ánh xạ vào lược đồ online, trạng thái $S$ chỉ gồm bộ đếm $k$ là số lần đã chơi, quy tắc `Decide` là phép so sánh $k$ với ngưỡng $t$, và chi phí mỗi bước là $r$ (nếu thuê) hoặc $B$ (nếu mua). Ngưỡng $t$ được chọn bằng $B/r$; lý do của lựa chọn này sẽ được chứng minh ở phần tỉ lệ cạnh tranh bên dưới.

```text
Ski_Rental(B, r) ≡                    // B: giá mua, r: giá thuê một lần
    t = B / r;                        // ngưỡng: mua ở lần chơi thứ t (500/50 = 10)
    k = 0;  total = 0;
    while (còn lần chơi mới)          // mỗi lần chơi là một yêu cầu online
        k = k + 1;
        if (k < t)
            total = total + r;        // thuê
        else
            total = total + B;        // mua ở lần thứ t
            break;                    // đã có giày: kết thúc
        endif;
    endw;
    return total;
End.
```

(Giả sử $B$ chia hết cho $r$; nếu không thì lấy $t = \lceil B/r \rceil$.)

#### Chạy tay trên ví dụ

*[Bổ sung]* Để thấy rõ chiến lược "mua ở lần thứ 10" ứng xử thế nào, ta so sánh nó với hai chiến lược hiển nhiên ở mục 2.3 theo số lần chơi thực tế $N$. Cột cuối cùng là chi phí của người "biết trước tương lai":

| $N$ | Mua ở lần 10 | Mua ngay lần 1 | Luôn thuê | Tối ưu $\min(50N, 500)$ |
|---|---|---|---|---|
| 1 | 50 | 500 | 50 | 50 |
| 5 | 250 | 500 | 250 | 250 |
| 9 | 450 | 500 | 450 | 450 |
| 10 | 950 | 500 | 500 | 500 |
| 20 | 950 | 500 | 1000 | 500 |
| 100 | 950 | 500 | 5000 | 500 |
| **Tỉ lệ xấu nhất** | **1.9** | 10 | không bị chặn | 1 |

Đọc bảng theo từng hàng, ta thấy khi $N \le 9$, chiến lược "mua ở lần 10" trùng với chiến lược luôn thuê và đạt đúng chi phí tối ưu. Từ $N = 10$ trở đi, nó trả $9 \times 50 = 450$ tiền thuê cộng 500 tiền mua, tổng 950, và giữ nguyên mức này bất kể người chơi đi thêm bao nhiêu lần. Trường hợp bất lợi nhất là $N = 10$: tối ưu chỉ tốn 500, còn thuật toán tốn 950, gấp 1.9 lần. Như vậy chiến lược "mua ở lần 10" không phải lúc nào cũng rẻ nhất, nhưng **không bao giờ tốn quá 1.9 lần** chi phí tối ưu, trong khi hai chiến lược còn lại đều có những tương lai khiến chúng tốn gấp 10 lần hoặc hơn.

#### Độ phức tạp

Mỗi lần chơi, thuật toán chỉ tăng một bộ đếm và so sánh với ngưỡng, nên tốn $O(1)$ mỗi bước và $O(N)$ tổng cộng. Bộ nhớ cần dùng là $O(1)$, vì toàn bộ quá khứ được tóm tắt trong một con số $k$.

#### Chứng minh tính đúng của lời giải

Ta cần chứng minh dãy quyết định luôn khả thi, tức là lần chơi nào cũng có giày. Với các lần chơi $k < t$, thuật toán thuê giày nên người chơi có giày. Tại lần $k = t$, thuật toán mua giày, và đôi giày này được dùng cho mọi lần chơi sau đó. Vậy dù dãy yêu cầu dài bao nhiêu, mọi lần chơi đều được đáp ứng, và dãy quyết định luôn khả thi.

#### Chứng minh tỉ lệ cạnh tranh (cận trên)

*(Slide 27)*

Theo định nghĩa, $CR$ là tỉ lệ trong **trường hợp xấu nhất**, nên trước tiên ta phải xác định trường hợp xấu nhất là gì. Slide chỉ ra đó là khi người chơi dừng hẳn ngay sau lần mua giày, tức là tổng số lần chơi đúng bằng $t$: thuật toán vừa bỏ ra một khoản lớn để mua thì không còn lần chơi nào để khai thác khoản đầu tư đó.

*[Bổ sung] Vì sao đây là trường hợp xấu nhất?* Ta xét hai khả năng của $N$. Nếu $N < t$, thuật toán chỉ thuê và tốn $rN$; vì $rN < rt = B$ nên chi phí tối ưu cũng là $OPT = rN$, và tỉ lệ bằng 1, tức là thuật toán không thiệt gì. Nếu $N \ge t$, chi phí thuật toán cố định bằng $r(t-1) + B$ vì nó đã dừng quyết định sau khi mua, còn $OPT = \min(rN, B)$ không giảm khi $N$ tăng. Tỉ số giữa một tử số cố định và một mẫu số không giảm sẽ lớn nhất khi mẫu số nhỏ nhất, tức là khi $N = t$. Như vậy chỉ cần xét $N = t$ là đủ.

Khi $N = t$, chi phí của thuật toán online là $50(t-1) + 500$, gồm $t-1$ lần thuê và một lần mua, còn chi phí tối ưu offline (biết trước sẽ chơi $t$ lần) là $\min(50t,\ 500)$.

Tính thử hai giá trị đầu tiên của $t$ để thấy xu hướng. Với $t = 1$ (mua ngay), $CR = \dfrac{500}{50} = 10$. Với $t = 2$, $CR = \dfrac{50 + 500}{100} = 5.5$. Tỉ lệ giảm khi ta trì hoãn việc mua, nhưng không thể giảm mãi, vì trì hoãn quá lâu thì tiền thuê đã tích lũy sẽ vượt giá mua. Tổng quát, ta tách theo việc $50t$ nhỏ hơn hay lớn hơn 500:

$$
CR(t) =
\begin{cases}
\dfrac{500 + 50(t-1)}{50t} = 1 + \dfrac{9}{t}, & t \le 10 \quad (\text{giảm dần theo } t)\\[3mm]
\dfrac{500 + 50(t-1)}{500} = 0.9 + \dfrac{t}{10}, & t \ge 10 \quad (\text{tăng dần theo } t)
\end{cases}
$$

Nhánh thứ nhất giảm dần theo $t$, nhánh thứ hai tăng dần theo $t$, và hai nhánh gặp nhau tại $t = 10$ với cùng giá trị $1 + 0.9 = 0.9 + 1 = 1.9$. Do đó $CR$ đạt **giá trị nhỏ nhất bằng 1.9 tại $t = 10$**: **mua giày ở lần chơi thứ 10.** Chiến lược này không bao giờ tốn quá 1.9 lần chi phí tối ưu, dù tương lai ra sao.

*[Bổ sung]* Tổng quát với giá mua $B$ và giá thuê $r$: mua ở lần thứ $t = B/r$ (khi tổng tiền thuê vừa bằng giá mua) cho

$$CR = \frac{r(t-1) + B}{B} = \frac{2B - r}{B} = 2 - \frac{r}{B}.$$

Với $B = 500$, $r = 50$: $CR = 2 - 0.1 = 1.9$, khớp với kết quả trên. Công thức này cho một cách hiểu rất trực quan: trong trường hợp xấu nhất, thuật toán trả gần gấp đôi tối ưu, vì nó trả tiền thuê gần bằng giá mua *rồi* mới trả thêm giá mua. Khi giá thuê càng nhỏ so với giá mua, tỉ lệ càng tiến sát 2.

#### [Bổ sung] Chứng minh tính tối ưu (cận dưới, lập luận đối thủ)

Phần trên chỉ cho biết chiến lược "mua ở lần $B/r$" là tốt nhất **trong họ chiến lược thuê $t-1$ lần rồi mua**. Câu hỏi tự nhiên tiếp theo là: liệu có cách nào khác, thông minh hơn, đạt tỉ lệ nhỏ hơn không? Mệnh đề sau trả lời là không, ít nhất với thuật toán tất định.

**Mệnh đề:** không có thuật toán online **tất định** nào cho bài toán thuê hay mua có tỉ lệ cạnh tranh nhỏ hơn $2 - \dfrac{r}{B}$.

**Chứng minh.** Thuật toán tất định chỉ quyết định dựa trên số lần đã chơi, nên nó hoàn toàn được xác định bởi một số $t$: lần chơi mà nó mua giày ($t = \infty$ nếu không bao giờ mua). Đối thủ biết $t$ nên chọn $N = t$, tức là cho người chơi dừng ngay sau khi mua. Khi đó $ALG = r(t-1) + B$ và $OPT = \min(rt, B)$. Ta xét ba trường hợp.

- Nếu $t = \infty$: $ALG = rN$ còn $OPT \le B$, tỉ lệ tăng vô hạn theo $N$.
- Nếu $rt \le B$: $\dfrac{ALG}{OPT} = \dfrac{r(t-1) + B}{rt} = 1 + \dfrac{B - r}{rt} \ge 1 + \dfrac{B - r}{B} = 2 - \dfrac{r}{B}$.
- Nếu $rt \ge B$: $\dfrac{ALG}{OPT} = \dfrac{r(t-1) + B}{B} \ge \dfrac{(B - r) + B}{B} = 2 - \dfrac{r}{B}$.

Trường hợp thứ nhất là chiến lược "luôn thuê", đối thủ chỉ cần kéo dài dãy lần chơi là tỉ lệ lớn tùy ý. Ở trường hợp thứ hai, thuật toán mua quá sớm: mẫu số $rt$ còn nhỏ hơn giá mua, và bất đẳng thức có được nhờ thay $rt$ bằng giá trị lớn hơn là $B$. Ở trường hợp thứ ba, thuật toán mua quá muộn: tiền thuê đã trả $r(t-1)$ ít nhất là $B - r$, và đó chính là phần thiệt hại. Trong mọi trường hợp tỉ lệ đều $\ge 2 - \dfrac{r}{B}$, dấu bằng xảy ra khi $rt = B$. Kết hợp với cận trên vừa chứng minh, ta kết luận "mua ở lần thứ $B/r$" là **chiến lược tất định tốt nhất**. $\blacksquare$

**Tính thỏa hiệp.** Theo slide, chiến lược này dựa trên **luật dự báo** (predicting perspective): *"nếu đã chơi 10 lần thì khả năng rất cao là sẽ còn 10 lần chơi tiếp theo"*. Cách hiểu này giải thích vì sao thời điểm mua lại là lúc tiền thuê vừa bằng giá mua: đến lúc đó, người chơi đã "chứng tỏ" mình gắn bó với môn này đủ lâu để việc mua trở nên hợp lý. Thuật toán chấp nhận trả tối đa gần gấp đôi chi phí tối ưu, đổi lại không cần biết gì về tương lai mà vẫn tránh được những thiệt hại không giới hạn của hai chiến lược cực đoan.

> **[Bổ sung] Mở rộng và ứng dụng.**
> - Nếu cho phép **chọn ngẫu nhiên** thời điểm mua, tỉ lệ cạnh tranh kỳ vọng giảm xuống không quá $\dfrac{e}{e-1} \approx 1.58$, tốt hơn mọi thuật toán tất định. Đây là ví dụ kết hợp phương pháp online với phương pháp ngẫu nhiên (mục 3).
> - Khuôn "trả chi phí nhỏ nhiều lần hay trả một lần chi phí lớn" xuất hiện ở nhiều nơi: khóa trong hệ điều hành (tiếp tục chờ quay vòng hay cho tiến trình ngủ), tắt ổ đĩa hoặc màn hình khi máy rảnh để tiết kiệm điện, thuê máy chủ đám mây theo giờ hay đặt trước dài hạn.

Lý do ngẫu nhiên hóa giúp ích được là đối thủ, dù biết rõ thuật toán, không biết trước kết quả của các lần "gieo xúc xắc". Khi thời điểm mua là ngẫu nhiên, đối thủ không thể chọn đúng $N$ để người chơi dừng ngay sau lần mua, nên trường hợp xấu nhất ở lập luận trên không còn xảy ra chắc chắn nữa.

### 2.5. Các bài toán online khác

#### 2.5.1. Bài toán "Thư ký" (Secretary Problem)

*(Slide 28–30)*

##### Phát biểu

Một công ty cần tuyển **một** thư ký và có $n$ người đến phỏng vấn. Hai ứng viên chỉ so sánh được với nhau sau khi đã phỏng vấn cả hai, nghĩa là ta không có thang điểm tuyệt đối, chỉ biết người này hơn hay kém người kia. Mỗi lần phỏng vấn một người, và sau buổi phỏng vấn phải **quyết định ngay** có tuyển người đó hay không; người đã bị từ chối thì không được gọi lại. **Làm sao tuyển được người tốt nhất?** Slide gợi ý một tên gọi dễ hiểu hơn cho bài toán này là *bài toán tuyển dụng*.

Đây là một bài toán online điển hình: yêu cầu (ứng viên) đến lần lượt, quyết định (tuyển hay không) không thể thay đổi, và thuật toán không biết những người phía sau tốt hay kém. Cái khó nằm ở thế giằng co: tuyển quá sớm thì có thể bỏ lỡ người giỏi hơn ở phía sau, còn chờ quá lâu thì có thể đã từ chối mất người giỏi nhất.

##### Ý tưởng thuật toán

Thuật toán gồm hai pha. Trong **pha thử**, ta phỏng vấn $n/e$ người đầu tiên (với thứ tự phỏng vấn ngẫu nhiên) và **không tuyển ai**. Mục đích của pha này là lấy "chuẩn so sánh": sau pha thử, ta biết được mức độ tốt nhất trong một mẫu khá lớn các ứng viên. Sang **pha tuyển**, ta phỏng vấn lần lượt những người tiếp theo và **chấp nhận người đầu tiên tốt hơn tất cả** những người đã phỏng vấn trước đó.

Pha thử là cái giá ta chủ động trả: ta chấp nhận khả năng người giỏi nhất nằm ngay trong pha thử và bị bỏ lỡ, để đổi lấy một tiêu chuẩn đáng tin cậy cho pha tuyển. Có thể chứng minh chiến lược này chọn được người tốt nhất với xác suất $1/e \approx 37\%$.

##### Mô hình hóa và chứng minh

Để chứng minh, ta mô hình hóa như sau. $n$ ứng viên được xếp hạng $1, 2, \dots, n$, trong đó hạng 1 là tốt nhất. Thứ tự phỏng vấn là một hoán vị ngẫu nhiên $\pi$ của $\{1, \dots, n\}$, với $\pi[j]$ là hạng của người được phỏng vấn thứ $j$. Gọi $t$ là độ dài pha thử. Trong **pha thử**, ta tính $m = \min(\pi[1], \dots, \pi[t])$, tức là hạng của người tốt nhất trong pha thử. Trong **pha tuyển**, ta tìm $j > t$ đầu tiên mà $\pi[j] < m$, rồi tuyển người đó.

Thuật toán thành công (chọn đúng người tốt nhất ở vị trí $j$) khi đồng thời xảy ra hai sự kiện. Thứ nhất, người tốt nhất phải đứng ở vị trí $j$; vì hoán vị là ngẫu nhiên nên xác suất này là $\dfrac{1}{n}$. Thứ hai, không ai được tuyển trước vị trí $j$; điều này xảy ra khi và chỉ khi người tốt nhất trong $j-1$ người đầu tiên nằm trong nhóm thử $\{1, \dots, t\}$. Thật vậy, nếu người tốt nhất trong số $j-1$ người đầu thuộc pha thử thì không ai ở các vị trí $t+1, \dots, j-1$ vượt được chuẩn $m$; ngược lại, nếu người đó thuộc pha tuyển thì họ sẽ được tuyển trước $j$. Người tốt nhất trong $j-1$ người đầu có khả năng như nhau ở mỗi vị trí, nên xác suất này là $\dfrac{t}{j-1}$. Cộng theo mọi vị trí $j$ có thể của người tốt nhất trong pha tuyển:

$$
P(t) = \sum_{j=t+1}^{n} P\big(\pi[j] = 1 \text{ và được chọn}\big)
     = \sum_{j=t+1}^{n} \frac{1}{n}\cdot\frac{t}{j-1}
     = \frac{t}{n}\sum_{j=t}^{n-1}\frac{1}{j}
     \approx \frac{t}{n}\big(\ln n - \ln t\big) = \frac{t}{n}\ln\frac{n}{t}
$$

Phép xấp xỉ ở bước cuối dùng tính chất tổng điều hòa $\sum_{j=t}^{n-1} \frac{1}{j} \approx \ln n - \ln t$ khi $n$ và $t$ đủ lớn. Bây giờ ta cần chọn $t$ để $P(t)$ lớn nhất. Đặt $x = t/n$ là tỉ lệ ứng viên dành cho pha thử, thì $P \approx x \ln \frac{1}{x} = -x\ln x$, và ta cần cực đại hóa $g(x) = -x\ln x$:

$$g'(x) = -\ln x - 1 = 0 \;\Rightarrow\; x = \frac{1}{e} \;\Rightarrow\; g\!\left(\tfrac{1}{e}\right) = \frac{1}{e}$$

$\Rightarrow$ **Chọn $t = n/e$ thì xác suất chọn được người tốt nhất là $1/e \approx 37\%$.** Kết quả này không phụ thuộc vào $n$. Điều đáng chú ý là dù có 10 hay 10 000 ứng viên, chỉ với một quy tắc đơn giản, ta vẫn có hơn một phần ba cơ hội tuyển đúng người giỏi nhất. Để so sánh, nếu tuyển một người ngẫu nhiên thì xác suất chỉ là $1/n$, tiến về 0 khi $n$ lớn.

##### Các trường hợp thất bại

Xác suất thành công $1/e$ cũng có nghĩa là thuật toán thất bại trong khoảng 63% trường hợp. Có hai kiểu thất bại. Kiểu thứ nhất là khi **người tốt nhất nằm trong pha thử** ($\pi[j] = 1$ với $j \le t$): khi đó chuẩn $m = 1$ đã bị đặt quá cao, không ai ở pha tuyển vượt qua được, nên không tuyển được người tốt nhất (thực tế thuật toán sẽ không tuyển ai, hoặc phải nhận người cuối cùng). Kiểu thứ hai là khi **gặp ứng viên "hơi tốt hơn" trước**: tồn tại $k$ đứng trước người tốt nhất với $\pi[k] > \pi[j] = 1$ nhưng $\pi[k] < \min(\pi[1..t])$, tức là người này kém người tốt nhất nhưng vẫn vượt chuẩn của pha thử. Người này được tuyển trước, và người tốt nhất đến sau thì đã muộn. Hai kiểu thất bại kéo về hai hướng ngược nhau: pha thử càng dài thì kiểu thứ nhất càng dễ xảy ra, pha thử càng ngắn thì chuẩn càng thấp và kiểu thứ hai càng dễ xảy ra. Giá trị $t = n/e$ chính là điểm cân bằng giữa hai rủi ro này.

Slide để ngỏ câu hỏi **"Giải pháp?"** cho các trường hợp này. Đây có thể là câu hỏi thảo luận với lớp, chẳng hạn: chấp nhận mục tiêu "tuyển được người trong top-$k$" thay vì đúng người tốt nhất. Đây lại là một dạng thỏa hiệp nữa: nới lỏng mục tiêu để tăng xác suất thành công.

#### 2.5.2. Bài toán "Thay trang và bộ đệm" (Paging and Caching)

*(Slide 31–32)*

##### Bối cảnh

Trong máy tính, bộ nhớ được tổ chức phân cấp: **Hard disk → Memory → Cache**, theo chiều dung lượng giảm dần và tốc độ tăng dần. Ổ cứng chứa được nhiều dữ liệu nhưng truy xuất chậm; cache rất nhanh nhưng chỉ chứa được ít dữ liệu. Trong quá trình xử lý, dữ liệu được chia thành các trang (page) và được chuyển từ bộ nhớ cấp thấp lên cấp cao (cache) khi cần dùng.

Mỗi khi cần xử lý một page, hệ thống tìm nó trong cache trước. Nếu page đã có trong cache thì xử lý được ngay, trường hợp này gọi là **hit**. Nếu không có, hệ thống phải nạp page từ cấp thấp hơn lên, tốn thời gian hơn nhiều; trường hợp này gọi là **miss**. Khi nạp mà cache **đã đầy**, hệ thống phải xóa bớt một page để lấy chỗ cho page mới. **Vấn đề đặt ra là: xóa page nào?**

Đây là một quyết định **online**, vì tại thời điểm xảy ra miss, hệ thống không biết chương trình sẽ yêu cầu những page nào tiếp theo. Mục tiêu là **giảm số miss trong tương lai**: page bị xóa nên là page ít có khả năng được dùng lại sớm, vì nếu xóa nhầm một page sắp được dùng thì sẽ phải chịu thêm một lần miss để nạp lại nó.

##### Mô hình thuật toán online

Theo khung chung của thuật toán online, dữ liệu vào là dãy các yêu cầu truy xuất page, đến lần lượt. Kết quả ra là dãy quyết định: mỗi khi xảy ra miss mà cache đầy, thuật toán quyết định xóa page nào để giảm thiểu số miss có thể xảy ra trong tương lai. Chi phí của thuật toán chính là tổng số lần miss. Trạng thái $S$ ở đây là tập các page đang ở trong cache cùng với những thông tin mà chiến lược cần (thứ tự nạp, thời điểm dùng gần nhất, số lần dùng...).

##### Một số chiến lược thay trang

Mỗi chiến lược thay trang là một quy tắc `Decide` khác nhau, dựa trên một giả định khác nhau về hành vi của chương trình:

| Chiến lược | Page bị xóa |
|---|---|
| **FIFO** (First-In First-Out) | Page được nạp vào cache **sớm nhất** |
| **LIFO** (Last-In First-Out) | Page được nạp vào cache **gần đây nhất** |
| **CLOCK** | Xấp xỉ LRU: các page xếp vòng tròn, mỗi page có một bit "đã dùng"; kim đồng hồ quay qua, xóa page đầu tiên có bit bằng 0 (gặp bit bằng 1 thì đặt về 0 rồi đi tiếp) |
| **LRU** (Least Recently Used) | Page **lâu nhất chưa được dùng** |
| **LFU** (Least Frequently Used) | Page **được dùng ít lần nhất** |

FIFO xử lý cache như một hàng đợi: page vào trước thì ra trước, với giả định rằng page đã ở trong cache lâu thì có lẽ đã hết vai trò. Cách này đơn giản nhưng không để ý tới việc page đó có đang được dùng thường xuyên hay không. LIFO làm ngược lại, xóa page vừa nạp vào. LRU dựa trên **tính cục bộ theo thời gian** (temporal locality) của chương trình: page vừa được dùng gần đây thì nhiều khả năng sẽ sớm được dùng lại, nên page lâu nhất không được đụng tới là ứng viên tốt nhất để xóa. LFU dựa vào tần suất thay vì độ gần đây: page ít được dùng nhất bị xóa trước. Cuối cùng, CLOCK là một cách xấp xỉ LRU với chi phí cài đặt thấp: thay vì phải duy trì thứ tự dùng chính xác của mọi page, nó chỉ cần một bit cho mỗi page, và bit bằng 1 cho page "một cơ hội thứ hai" trước khi bị xóa.

**[Bổ sung] Ví dụ chạy tay.** Xét cache chứa $k = 3$ page và dãy yêu cầu $A, B, C, A, D, B, A, C$. Bảng dưới ghi nội dung cache sau mỗi yêu cầu theo ba chiến lược: LRU, FIFO và thuật toán tối ưu offline của Belady (xóa page sẽ được dùng muộn nhất trong tương lai, xem ghi chú bên dưới).

| Bước | Yêu cầu | LRU | FIFO | Belady (offline) |
|---|---|---|---|---|
| 1 | $A$ | $\{A\}$ miss | $\{A\}$ miss | $\{A\}$ miss |
| 2 | $B$ | $\{A, B\}$ miss | $\{A, B\}$ miss | $\{A, B\}$ miss |
| 3 | $C$ | $\{A, B, C\}$ miss | $\{A, B, C\}$ miss | $\{A, B, C\}$ miss |
| 4 | $A$ | hit | hit | hit |
| 5 | $D$ | xóa $B$ → $\{A, C, D\}$ miss | xóa $A$ → $\{B, C, D\}$ miss | xóa $C$ → $\{A, B, D\}$ miss |
| 6 | $B$ | xóa $C$ → $\{A, D, B\}$ miss | hit | hit |
| 7 | $A$ | hit | xóa $B$ → $\{C, D, A\}$ miss | hit |
| 8 | $C$ | xóa $D$ → $\{A, B, C\}$ miss | hit | xóa $D$ → $\{A, B, C\}$ miss |
| | **Tổng số miss** | **6** | **5** | **5** |

Ở bước 5, LRU xóa $B$ vì $B$ được dùng lần cuối ở bước 2, lâu hơn $C$ (bước 3) và $A$ (bước 4); FIFO xóa $A$ vì $A$ được nạp sớm nhất, dù $A$ vừa được dùng ở bước 4; còn Belady nhìn trước thấy $B$ và $A$ sắp được dùng nên xóa $C$. Ví dụ cho thấy hai điều. Thứ nhất, không chiến lược online nào luôn thắng: trên dãy này FIFO lại ít miss hơn LRU, dù trên các chương trình thực tế LRU thường tốt hơn. Thứ hai, thuật toán biết trước tương lai luôn đạt số miss ít nhất, và đó là mốc để đánh giá các chiến lược online.

> **[Bổ sung]** Mốc so sánh offline là thuật toán tối ưu của Belady: xóa page **sẽ được dùng muộn nhất trong tương lai**, nhưng điều này chỉ làm được khi biết trước toàn bộ dãy yêu cầu. Theo kết quả kinh điển của Sleator & Tarjan, với cache $k$ page thì LRU và FIFO là **$k$-competitive**.

**[Bổ sung] Phác thảo chứng minh LRU là $k$-cạnh tranh** bằng kỹ thuật chia pha (mục 2.3). Ta chia dãy yêu cầu thành các pha liên tiếp: mỗi pha kéo dài tối đa sao cho trong pha chỉ có $k$ page khác nhau được yêu cầu, và pha mới bắt đầu khi xuất hiện page khác nhau thứ $k+1$. Trong một pha, LRU miss không quá $k$ lần. Lý do là một page đã được yêu cầu trong pha sẽ không bị xóa cho tới hết pha: nếu nó là page lâu nhất chưa dùng trong cache tại một lần miss, thì $k-1$ page còn lại trong cache cùng với page đang gây miss đều đã được yêu cầu trong pha sau nó, tức là pha có tới $k+1$ page khác nhau, mâu thuẫn. Vậy mỗi page khác nhau trong pha gây nhiều nhất một miss. Mặt khác, gọi $p$ là yêu cầu đầu tiên của một pha; từ ngay sau $p$ tới hết yêu cầu đầu tiên của pha kế tiếp có ít nhất $k$ page khác nhau và khác $p$. Ngay sau khi phục vụ $p$, cache của $OPT$ chứa $p$ và chỉ còn $k-1$ chỗ, nên trong đoạn đó $OPT$ phải miss ít nhất một lần. Các đoạn này rời nhau, nên nếu có $m$ pha thì $OPT \ge m - 1$, còn $LRU \le k \cdot m \le k \cdot OPT + k$. Đây đúng là định nghĩa $k$-cạnh tranh với hằng số $\alpha = k$.

Ngược lại, LIFO không có tỉ lệ cạnh tranh bị chặn. Sau khi cache đầy với các page $1, \dots, k$, dãy yêu cầu $k+1, k, k+1, k, \dots$ khiến LIFO miss ở mọi bước: mỗi lần nó xóa đúng page vừa nạp, cũng là page sẽ được yêu cầu ngay sau đó. Trong khi đó, thuật toán tối ưu chỉ cần xóa page 1 một lần rồi hit mãi. Ví dụ này cho thấy giá trị của phân tích cạnh tranh: nó phân biệt được chiến lược "an toàn" như LRU với chiến lược có thể bị dữ liệu xấu khai thác vô hạn như LIFO.

#### 2.5.3. Một số bài toán online và ứng dụng

*(Slide 33)*

Ngoài các bài toán đã trình bày, slide giới thiệu thêm ba bài toán online tiêu biểu. Bài toán thứ nhất là **cấu trúc dữ liệu tự tổ chức** (Self-Organizing Data Structure): cấu trúc dữ liệu tự sắp xếp lại sau mỗi lần truy xuất để các lần truy xuất sau hiệu quả hơn, mà không biết trước dãy truy xuất. Ví dụ quen thuộc là danh sách "move-to-front": mỗi khi một phần tử được tìm thấy, nó được chuyển lên đầu danh sách, với hy vọng phần tử vừa dùng sẽ sớm được dùng lại. Bài toán thứ hai là **bài toán k-server** (The k-Server Problem): điều phối $k$ server phục vụ các yêu cầu truy cập qua mạng sao cho tổng chi phí/thời gian nhỏ nhất. Mỗi yêu cầu xuất hiện tại một vị trí, và thuật toán phải quyết định server nào di chuyển tới phục vụ. Đây là dạng tổng quát của bài toán bộ đệm và thay trang: nếu coi mỗi page là một vị trí và mỗi ô cache là một server, thì việc đưa một server tới phục vụ yêu cầu chính là việc nạp page vào thay cho page cũ. Bài toán thứ ba, **hệ thống tác vụ metric** (Metrical Task System), còn tổng quát hơn nữa: đó là một mô hình chung để mô hình hóa các bài toán online, trong đó hệ thống chuyển giữa các trạng thái với chi phí chuyển đổi và phải xử lý mỗi tác vụ với chi phí phụ thuộc vào trạng thái hiện tại.

Về **lĩnh vực ứng dụng**, slide nêu các mạng lớn, nơi các bộ chuyển mạch (network switches) phải định tuyến gói tin ngay khi chúng đến và giao thức TCP phải điều chỉnh tốc độ truyền mà không biết trước tình trạng tắc nghẽn sắp tới. Một ứng dụng khác là đấu giá cạnh tranh (competitive auctions), nơi người bán phải định giá hoặc chấp nhận giá thầu khi người mua đến lần lượt. Cuối cùng, slide để ngỏ các lĩnh vực tài chính, thương mại, mạng xã hội ("???") như một hướng mở để thảo luận; đây đều là những lĩnh vực mà quyết định phải được đưa ra liên tục trên dòng dữ liệu đến theo thời gian thực.

---

## 3. Phương pháp ngẫu nhiên (Randomized)

*(Slide 37–47)*

### 3.1. Ý tưởng phương pháp

*(Slide 38–41)*

Mọi thuật toán ta gặp từ đầu bài tới giờ đều là **tất định** (deterministic): với cùng một dữ liệu vào, thuật toán luôn đi qua đúng một chuỗi bước và cho ra đúng một kết quả. **Thuật toán ngẫu nhiên** (randomized algorithm) phá bỏ giả định này bằng cách đưa **yếu tố ngẫu nhiên** vào các bước thực hiện. Ngoài dữ liệu vào, thuật toán còn nhận thêm một nguồn **số ngẫu nhiên** và dùng chúng để quyết định hành vi của mình: chọn phần tử nào làm chốt, lấy mẫu những điểm nào, thử với vectơ nào. Sơ đồ dưới đây (slide 38) cho thấy nguồn số ngẫu nhiên là một "đầu vào thứ hai", đi vào thuật toán song song với dữ liệu:

```text
              ┌─────────────────┐
  INPUT  ───► │                 │ ───► OUTPUT
              │    ALGORITHM    │
              │                 │
              └────────▲────────┘
                       │
                RANDOM NUMBERS
```

Về mặt cú pháp, thuật toán ngẫu nhiên chỉ khác thuật toán thông thường ở chỗ có thêm các lệnh sinh số ngẫu nhiên, và kết quả của lệnh đó tham gia vào điều khiển luồng thực hiện. Ở dạng bên trái, giá trị ngẫu nhiên quyết định nhánh nào được thực hiện; ở dạng bên phải, nó trở thành tham số của một thao tác:

```text
x ← random()                 x ← random()
if (x = 0)                   do A with x
    do A ...
else  { x = 1 }
    do B ...
```

Hệ quả trực tiếp là hai lần chạy trên **cùng một dữ liệu** có thể đi theo hai con đường khác nhau, tốn thời gian khác nhau, thậm chí cho kết quả khác nhau. Tùy theo loại bài toán, slide phân biệt hai cách tận dụng điều này. Với **bài toán tối ưu**, thuật toán ngẫu nhiên vẫn đưa ra lời giải tốt nhất, nhưng thời gian chạy nay là một đại lượng ngẫu nhiên, và ta thiết kế sao cho **thời gian trung bình** là tốt nhất. Với **bài toán quyết định** (trả lời "có" hoặc "không"), thuật toán chấp nhận rằng lời giải **có thể sai**, nhưng chỉ với **xác suất nhỏ**, và xác suất này phụ thuộc vào thời gian thực hiện: cho thuật toán chạy lâu hơn thì xác suất sai giảm đi.

Từ đây có thể thấy rõ **tính thỏa hiệp** của phương pháp: ta chấp nhận một kết quả không còn chắc chắn tuyệt đối, hoặc là kết quả có thể sai, hoặc là thời gian chạy không cố định, để đổi lấy **hiệu quả về thời gian** thực hiện thuật toán. Điều làm cho sự thỏa hiệp này đáng giá là phần "không chắc chắn" có thể được định lượng bằng xác suất và đẩy xuống nhỏ tùy ý, như các mục sau sẽ chỉ ra.

#### Thuật toán Monte Carlo và Las Vegas

*(Slide 40–41)*

Hai cách tận dụng yếu tố ngẫu nhiên vừa nêu tương ứng với hai họ thuật toán mang tên hai thành phố nổi tiếng về sòng bạc. Bảng sau tóm tắt khác biệt giữa chúng theo cách trình bày của slide:

| | **Monte Carlo** | **Las Vegas** |
|---|---|---|
| Áp dụng cho | Bài toán **quyết định** | Bài toán **tối ưu** |
| Kết quả | **Luôn** cho ra lời giải, nhưng **có thể sai** | Lời giải nhận được là **tốt nhất (đúng)** |
| Thời gian | Xác suất cho lời giải đúng tỉ lệ với thời gian thực hiện | Thời gian thực hiện **trung bình** có giới hạn (tốt) |
| Ví dụ theo slide | QuickSort ngẫu nhiên, kiểm tra số nguyên tố, nhân ma trận | Phân tích số nguyên ra thừa số nguyên tố, căn bậc 2 modulo $p$, bài toán tám hậu |

Điểm mấu chốt nằm ở chỗ mỗi loại "đặt cược" vào đâu. Thuật toán **Monte Carlo** cố định thời gian chạy và chấp nhận rủi ro về **kết quả**: hết số bước định trước thì nó dừng và trả lời, dù câu trả lời có thể sai. Thuật toán **Las Vegas** thì ngược lại, cố định tính đúng và chấp nhận rủi ro về **thời gian**: nó không bao giờ trả lời sai, nhưng có thể phải chạy lâu hơn dự tính nếu các lựa chọn ngẫu nhiên không may. Đây là cách ghi nhớ đơn giản nhất để phân biệt hai loại.

> **[Bổ sung] Lưu ý khi trình bày:** theo cách phân loại phổ biến trong giáo trình quốc tế (CLRS, Motwani & Raghavan), **QuickSort ngẫu nhiên thường được xếp vào Las Vegas**, vì nó luôn sắp xếp đúng, chỉ có thời gian chạy là ngẫu nhiên (kỳ vọng $O(n\log n)$, chứng minh ở mục 3.4). Ví dụ Monte Carlo điển hình là **kiểm tra số nguyên tố Miller–Rabin** (có thể kết luận sai "là số nguyên tố" với xác suất $\le 4^{-k}$ sau $k$ lần thử) và **kiểm tra tích ma trận Freivalds** (kiểm tra $AB = C$ trong $O(n^2)$, chứng minh ở mục 3.3). Nên trình bày theo slide nhưng chuẩn bị sẵn điểm này nếu bị hỏi.

#### [Bổ sung] Vì sao yếu tố ngẫu nhiên giúp ích?

Thoạt nghe, việc "tung đồng xu" trong thuật toán có vẻ phản trực giác: làm sao một quyết định tùy tiện lại tốt hơn một quyết định được tính toán cẩn thận? Câu trả lời nằm ở ba cơ chế sau.

Cơ chế thứ nhất là **vô hiệu hóa dữ liệu xấu**. Một thuật toán tất định có hành vi hoàn toàn đoán trước được, nên luôn có thể dựng sẵn một dữ liệu vào khiến nó chạy chậm nhất. Chẳng hạn QuickSort luôn chọn phần tử cuối làm chốt sẽ mất $O(n^2)$ khi gặp một mảng đã sắp xếp, mà mảng đã sắp xếp lại rất hay gặp trong thực tế. Khi lựa chọn được thực hiện ngẫu nhiên, không còn dữ liệu cố định nào **luôn** xấu cho thuật toán: trường hợp xấu chỉ xảy ra khi việc "gieo xúc xắc" không may, và xác suất của điều đó là nhỏ. Nói cách khác, ta chuyển rủi ro từ phía dữ liệu (mà ta không kiểm soát) sang phía các lựa chọn ngẫu nhiên (mà ta phân tích được).

Cơ chế thứ hai là **bằng chứng dồi dào**. Ở một số bài toán quyết định, nếu câu trả lời đúng là "không" thì tồn tại rất nhiều bằng chứng cho điều đó, chiếm một tỉ lệ đáng kể trong số các khả năng. Khi ấy ta không cần tìm bằng chứng một cách có hệ thống, chỉ cần lấy ngẫu nhiên vài lần là gần như chắc chắn gặp một bằng chứng. Thuật toán Freivalds (mục 3.3) và kiểm tra Miller–Rabin hoạt động theo đúng nguyên lý này.

Cơ chế thứ ba là **lấy mẫu đại diện**. Một mẫu ngẫu nhiên nhỏ thường phản ánh khá tốt tính chất của toàn bộ dữ liệu, nên ta có thể ước lượng một đại lượng nào đó trên mẫu rồi dùng nó cho cả tập. Bài toán cặp điểm gần nhất (mục 3.5) là ví dụ: mẫu $n^{2/3}$ điểm đủ để ước lượng kích thước lưới phù hợp cho toàn bộ $n$ điểm.

> **Phân biệt hai khái niệm dễ nhầm.** "Thời gian trung bình" của thuật toán **tất định** là trung bình theo **phân bố của dữ liệu vào**, nên phải giả định dữ liệu ngẫu nhiên. "Thời gian kỳ vọng" của thuật toán **ngẫu nhiên** là trung bình theo **các lựa chọn ngẫu nhiên của chính thuật toán**, và đúng với **mọi** dữ liệu vào, kể cả dữ liệu xấu nhất.

Sự phân biệt trên chính là lý do cơ chế thứ nhất có giá trị: thuật toán ngẫu nhiên không cần ai "hứa" rằng dữ liệu sẽ đẹp, vì sự ngẫu nhiên đã được thuật toán tự tạo ra.

### 3.2. Lược đồ và độ phức tạp

*[Bổ sung: slide không có lược đồ chung cho thuật toán ngẫu nhiên.]*

#### Lược đồ

Để đặt phương pháp ngẫu nhiên vào cùng khung với phương pháp tham lam và trực tuyến, ta mô tả một thuật toán ngẫu nhiên qua các thành phần của nó. **Dữ liệu vào** gồm dữ liệu $x$ của bài toán cùng với một nguồn số ngẫu nhiên `Random()`. **Kết quả** là một lời giải $y$; với thuật toán Las Vegas thì $y$ luôn đúng, còn với Monte Carlo thì $y$ đúng với xác suất cao. Bên trong, thuật toán được ghép từ bốn hàm chức năng. Hàm `Random()` sinh ra lựa chọn ngẫu nhiên, ví dụ chọn chốt, chọn mẫu hay chọn vectơ thử. Hàm `Attempt(x, r)` thực hiện thuật toán với lựa chọn ngẫu nhiên $r$ đã sinh. Với Las Vegas, ta cần thêm hàm `Verify(x, y)` để kiểm tra lời giải vừa xây dựng có đúng hay không; với Monte Carlo, ta dùng hàm `Test(x, r)` thực hiện một phép thử ngẫu nhiên và trả về "NO" khi tìm được bằng chứng.

**Lược đồ Las Vegas** đơn giản là lặp cho tới khi chắc chắn có lời giải đúng. Mỗi vòng lặp là một lần "thử vận may"; vòng lặp chỉ thoát ra khi lời giải đã được kiểm chứng, nên kết quả trả về luôn đúng, còn số vòng lặp là ngẫu nhiên.

```text
LasVegas(x) ≡
    repeat
        r = Random();              // lựa chọn ngẫu nhiên
        y = Attempt(x, r);         // thử xây dựng lời giải
    until (Verify(x, y));          // chỉ dừng khi y chắc chắn đúng
    return y;                      // luôn đúng; số vòng lặp là ngẫu nhiên
End.
```

Cần lưu ý rằng nhiều thuật toán Las Vegas không có vòng lặp tường minh như trên mà dùng yếu tố ngẫu nhiên ngay bên trong quá trình tính toán, như QuickSort ngẫu nhiên ở mục 3.4. Tính chất cốt lõi vẫn giữ nguyên: kết quả luôn đúng, chỉ thời gian chạy là ngẫu nhiên.

**Lược đồ Monte Carlo** mà ta xét ở đây thuộc loại **sai một phía** (one-sided error), tức là một trong hai câu trả lời luôn đúng. Thuật toán lặp một số lần cố định $k$; mỗi lần thực hiện một phép thử ngẫu nhiên độc lập. Chỉ cần một lần thử tìm được bằng chứng là ta chắc chắn trả lời "NO". Nếu sau cả $k$ lần vẫn không thấy bằng chứng nào, ta trả lời "YES", và đây là câu trả lời duy nhất có thể sai.

```text
MonteCarlo(x, k) ≡                 // k: số lần thử độc lập
    for (i = 1..k)
        r = Random();
        if (Test(x, r) == "NO")    // tìm được bằng chứng: chắc chắn "NO"
            return "NO";
    endfor;
    return "YES";                  // có thể sai, với xác suất ≤ ε^k
End.
```

#### Độ phức tạp

Vì hai lược đồ đặt rủi ro ở hai chỗ khác nhau, cách đánh giá độ phức tạp của chúng cũng khác nhau, như bảng sau cho thấy:

| | **Las Vegas** | **Monte Carlo** |
|---|---|---|
| Thời gian | Biến ngẫu nhiên $T$, đánh giá bằng **kỳ vọng** $E[T]$ | Tất định: $k$ lần thử, mỗi lần tốn $C$, tổng $O(k \cdot C)$ |
| Xác suất sai | 0 | $\le \varepsilon^k$ nếu mỗi lần thử sai với xác suất $\le \varepsilon$ |

Với thuật toán **Las Vegas**, thời gian chạy $T$ là một biến ngẫu nhiên, nên ta không nói "thuật toán chạy trong bao lâu" mà nói "trung bình thuật toán chạy trong bao lâu". Trong trường hợp đơn giản nhất, mỗi lần thử tốn $C$ và thành công với xác suất $p$, các lần thử độc lập với nhau. Khi đó số lần thử cho tới lần thành công đầu tiên có phân bố hình học với kỳ vọng $1/p$, nên $E[T] = C/p$. Chẳng hạn nếu mỗi lần thử thành công với xác suất $1/2$ thì trung bình chỉ cần hai lần thử.

Với thuật toán **Monte Carlo**, thời gian chạy hoàn toàn xác định, còn đại lượng ngẫu nhiên là tính đúng của kết quả. Nếu mỗi lần thử độc lập chỉ sai với xác suất không quá $\varepsilon$ thì cả $k$ lần cùng sai với xác suất không quá $\varepsilon^k$. Do đó, để xác suất sai không quá một ngưỡng $\delta$ cho trước, chỉ cần $k = \left\lceil \log(1/\delta) / \log(1/\varepsilon) \right\rceil$ lần thử. Với $\varepsilon = 1/2$, $k = 20$ lần thử cho xác suất sai $\le 2^{-20} \approx 10^{-6}$, và $k = 40$ cho khoảng $10^{-12}$, nhỏ hơn rất nhiều so với xác suất phần cứng máy tính gặp lỗi trong lúc chạy. Đây là điểm mạnh nổi bật của Monte Carlo: **sai số giảm theo hàm mũ, trong khi thời gian chỉ tăng tuyến tính.**

Ngoài hai cách đánh giá trên, một số thuật toán được đánh giá theo kiểu **"với xác suất cao"**: thuật toán chạy trong thời gian $O(f(n))$ với xác suất rất gần 1, thường có dạng $1 - $ một đại lượng giảm nhanh về 0 khi $n$ tăng. Bài toán cặp điểm gần nhất ở mục 3.5 được đánh giá theo cách này.

### 3.3. Chứng minh tính đúng

*[Bổ sung]*

Với thuật toán tất định, chứng minh tính đúng chỉ cần trả lời một câu hỏi: kết quả có đúng không. Với thuật toán ngẫu nhiên, "tính đúng" gồm hai phần gắn với nhau: kết quả có đúng không (chắc chắn, hay đúng với xác suất bao nhiêu), và thời gian chạy ra sao (theo kỳ vọng, hay với xác suất cao). Cách chứng minh hai phần này khác nhau theo loại thuật toán:

| | **Las Vegas** | **Monte Carlo** |
|---|---|---|
| Tính đúng của kết quả | Chứng minh như thuật toán tất định (bất biến vòng lặp, quy nạp), cho **mọi** lựa chọn ngẫu nhiên | Chứng minh (1) một chiều trả lời luôn đúng; (2) chiều còn lại sai với xác suất $\le \varepsilon < 1$ |
| Thời gian | Chặn kỳ vọng $E[T]$ | Suy ra trực tiếp từ số lần thử |

Với Las Vegas, phần tính đúng không có gì mới: vì kết quả phải đúng với **mọi** kết quả gieo ngẫu nhiên, ta có thể coi các lựa chọn ngẫu nhiên là tùy ý và dùng lại các kỹ thuật quen thuộc như bất biến vòng lặp hay quy nạp. Toàn bộ phần xác suất dồn vào việc chặn thời gian kỳ vọng. Với Monte Carlo thì ngược lại, thời gian là hiển nhiên, còn công sức nằm ở việc chặn xác suất sai của một lần thử; sau đó việc lặp lại sẽ khuếch đại độ chính xác.

**Các công cụ xác suất thường dùng.** Các chứng minh về thuật toán ngẫu nhiên dựa vào một bộ công cụ xác suất khá nhỏ, được tóm tắt dưới đây:

| Công cụ | Phát biểu | Dùng để |
|---|---|---|
| **Biến chỉ báo + tuyến tính của kỳ vọng** | $X = \sum X_i \Rightarrow E[X] = \sum P(X_i = 1)$, không cần các $X_i$ độc lập | Tính kỳ vọng số phép toán (QuickSort ngẫu nhiên) |
| **Bất đẳng thức Markov** | $P(T \ge a \cdot E[T]) \le 1/a$ với $T \ge 0$ | Chuyển chặn kỳ vọng thành chặn xác suất |
| **Lặp độc lập** | $P(\text{sai cả } k \text{ lần}) \le \varepsilon^k$ | Khuếch đại độ chính xác của Monte Carlo |
| **Chặn hợp** (union bound) | $P(A_1 \cup \dots \cup A_m) \le \sum P(A_i)$ | Chặn xác suất xảy ra ít nhất một sự kiện xấu |
| **Bất đẳng thức Chernoff** | Tổng nhiều biến ngẫu nhiên độc lập rất hiếm khi lệch xa kỳ vọng | Kết quả "với xác suất cao" (cặp điểm gần nhất) |

Mỗi công cụ giải quyết một loại câu hỏi riêng. Khi cần đếm **trung bình** một thuật toán làm bao nhiêu thao tác, ta tách tổng số thao tác thành tổng của nhiều **biến chỉ báo** (mỗi biến bằng 1 nếu một sự kiện nhỏ xảy ra, bằng 0 nếu không), rồi dùng **tính tuyến tính của kỳ vọng**. Ưu điểm lớn của cách này là không đòi hỏi các biến độc lập với nhau, nên rất hợp với những thuật toán có các bước phụ thuộc lẫn nhau như QuickSort. Khi đã biết kỳ vọng mà muốn một phát biểu dạng "hiếm khi chạy quá lâu", ta dùng **bất đẳng thức Markov**: một biến ngẫu nhiên không âm vượt quá $a$ lần kỳ vọng của nó với xác suất không quá $1/a$. Khi một lần thử Monte Carlo có xác suất sai $\varepsilon$, việc **lặp độc lập** $k$ lần đẩy xác suất sai xuống $\varepsilon^k$. Khi có nhiều "sự kiện xấu" có thể xảy ra và ta muốn chắc rằng không sự kiện nào xảy ra, **chặn hợp** cho phép cộng xác suất của từng sự kiện mà không cần biết chúng liên quan với nhau thế nào. Cuối cùng, khi cần khẳng định một tổng nhiều đại lượng ngẫu nhiên độc lập gần như chắc chắn nằm sát giá trị kỳ vọng, ta dùng **bất đẳng thức Chernoff**; đây là công cụ đứng sau các kết quả "với xác suất cao" như ở bài cặp điểm gần nhất.

**Chuyển đổi giữa hai loại.** Hai họ thuật toán không tách rời nhau mà có thể chuyển đổi qua lại. Từ một thuật toán Las Vegas có thời gian kỳ vọng $E[T]$, ta có thể tạo ra một thuật toán Monte Carlo bằng cách "cắt ngang": cho thuật toán chạy tối đa $2E[T]$ bước, nếu tới lúc đó chưa xong thì dừng và trả về một kết quả bất kỳ. Thuật toán mới có thời gian chạy cố định, và theo bất đẳng thức Markov với $a = 2$, xác suất phải dừng sớm (tức là có thể trả lời sai) không quá $1/2$. Theo chiều ngược lại, nếu ta kiểm tra được một lời giải có đúng hay không, thì từ một thuật toán Monte Carlo ta có thể tạo ra thuật toán Las Vegas: cứ chạy Monte Carlo, kiểm tra kết quả, và lặp lại cho tới khi kết quả đúng. Đây chính là lược đồ Las Vegas ở mục 3.2 với `Attempt` là thuật toán Monte Carlo.

#### Ví dụ chứng minh cho Monte Carlo: kiểm tra tích ma trận (Freivalds)

Đây là ví dụ "nhân ma trận" mà slide 41 xếp vào loại Monte Carlo. Nó minh họa trọn vẹn quy trình chứng minh đã nêu: một chiều luôn đúng, chiều còn lại sai với xác suất bị chặn, rồi khuếch đại bằng cách lặp.

**Bài toán.** Cho ba ma trận $A, B, C$ cỡ $n \times n$, ta cần kiểm tra $AB = C$ hay không. Cách tất định hiển nhiên là nhân $AB$ rồi so sánh với $C$, tốn $O(n^3)$ (hoặc khoảng $O(n^{2.37})$ với thuật toán nhân ma trận nhanh nhất hiện biết). Ý tưởng của Freivalds là không nhân hai ma trận với nhau mà nhân cả hai vế với một vectơ ngẫu nhiên $r$: nếu $AB = C$ thì chắc chắn $A(Br) = Cr$, và tính $A(Br)$ theo thứ tự từ phải sang trái chỉ cần các phép nhân ma trận với vectơ, mỗi phép tốn $O(n^2)$.

```text
Freivalds(A, B, C, k) ≡
    for (i = 1..k)
        Chọn ngẫu nhiên vectơ r ∈ {0, 1}^n;   // mỗi thành phần bằng 0 hoặc 1 với xác suất 1/2
        if (A·(B·r) ≠ C·r)                    // 3 phép nhân ma trận với vectơ: O(n²)
            return "AB ≠ C";                  // chắc chắn đúng
    endfor;
    return "AB = C";                          // có thể sai
End.
```

**Thời gian.** Mỗi lần thử gồm ba phép nhân ma trận với vectơ ($Br$, rồi $A(Br)$, và $Cr$) cùng một phép so sánh hai vectơ, tổng cộng $O(n^2)$. Với $k$ lần thử, thuật toán tốn $O(k n^2)$, nhanh hơn hẳn $O(n^3)$ khi $k$ là hằng số hoặc nhỏ so với $n$.

**Một chiều luôn đúng.** Nếu thực sự $AB = C$ thì $ABr = Cr$ với **mọi** vectơ $r$, nên phép so sánh không bao giờ phát hiện khác biệt và thuật toán không bao giờ trả lời sai "AB ≠ C". Nói cách khác, khi thuật toán trả lời "AB ≠ C", nó đã tìm được một bằng chứng cụ thể (vectơ $r$ làm hai vế khác nhau), nên câu trả lời này chắc chắn đúng.

**Chiều còn lại sai với xác suất $\le 1/2$ mỗi lần thử.** Giả sử $AB \ne C$, đặt $D = AB - C \ne 0$; khi đó có ít nhất một phần tử $d_{ij} \ne 0$. Thuật toán chỉ sai khi vectơ được chọn "không may" làm $Dr = 0$. Nếu $Dr = 0$ thì nói riêng dòng $i$ của $Dr$ phải bằng 0, tức là $\sum_{l} d_{il} r_l = 0$. Vì $d_{ij} \ne 0$ nên ta rút được $r_j$:
$$r_j = -\frac{1}{d_{ij}} \sum_{l \ne j} d_{il} r_l.$$
Bây giờ hãy tưởng tượng các thành phần của $r$ được chọn lần lượt, trong đó $r_j$ được chọn sau cùng. Khi mọi $r_l$ với $l \ne j$ đã được cố định, vế phải là một số cố định. Trong hai giá trị có thể của $r_j \in \{0, 1\}$, **có nhiều nhất một** giá trị bằng đúng số đó. Vì $r_j$ nhận mỗi giá trị với xác suất $1/2$, xác suất để dòng $i$ bằng 0 không quá $1/2$, và do đó $P(Dr = 0) \le 1/2$. Lập luận này đúng bất kể các $r_l$ khác được chọn thế nào, nên đó là chặn cho toàn bộ phép thử.

**Khuếch đại.** Các lần thử dùng các vectơ $r$ độc lập, nên xác suất cả $k$ lần đều không phát hiện được $AB \ne C$ không quá $(1/2)^k = 2^{-k}$. Với $k = 20$, xác suất sai đã dưới một phần triệu, trong khi chi phí vẫn chỉ là $O(20 n^2)$. $\blacksquare$

Ví dụ này thể hiện rõ cơ chế "bằng chứng dồi dào" ở mục 3.1: khi $AB \ne C$, ít nhất một nửa số vectơ $r \in \{0,1\}^n$ là bằng chứng, nên chọn ngẫu nhiên vài vectơ là gần như chắc chắn gặp bằng chứng.

### 3.4. Bài toán kinh điển: Sắp xếp nhanh ngẫu nhiên (Randomized QuickSort)

*(Slide 41 có nêu QuickSort ngẫu nhiên; phần trình bày chi tiết là [Bổ sung])*

#### Phát biểu

Cho dãy $A$ gồm $n$ phần tử, ta cần sắp xếp dãy theo thứ tự tăng dần.

QuickSort là thuật toán sắp xếp được dùng rộng rãi vì nhanh trong thực tế, nhưng bản tất định của nó có một điểm yếu nghiêm trọng. Nếu luôn chọn phần tử cuối làm chốt, thuật toán chạy $O(n\log n)$ trên dữ liệu "bình thường", nhưng mất $O(n^2)$ khi dữ liệu **đã được sắp sẵn**: mỗi lần phân hoạch chỉ tách ra được đúng một phần tử, và đây lại là tình huống rất hay gặp trong thực tế. Tệ hơn, đổi sang quy tắc chọn chốt tất định khác (phần tử đầu, phần tử giữa...) cũng không giải quyết được vấn đề: với **bất kỳ** quy tắc chọn chốt tất định nào, người ta đều dựng được một dãy khiến thuật toán chạy $O(n^2)$, vì quy tắc đã biết trước thì dữ liệu xấu cũng dựng được trước.

#### Ý tưởng

Giải pháp là chọn chốt **ngẫu nhiên đều** trong đoạn đang xét. Khi đó không còn dãy vào nào "luôn xấu", vì không ai biết trước chốt sẽ là phần tử nào. Thời gian chạy chỉ còn phụ thuộc vào may rủi của các lần chọn chốt, và như sẽ chứng minh, kỳ vọng của nó là $O(n\log n)$ **với mọi dãy vào**. Đây chính là cơ chế "vô hiệu hóa dữ liệu xấu" đã nêu ở mục 3.1.

#### Thuật toán

Thuật toán gồm hai thủ tục. `RQuickSort` chọn chốt ngẫu nhiên, đưa nó về cuối đoạn, rồi gọi `Partition` để phân hoạch và đệ quy trên hai nửa. `Partition` là thủ tục phân hoạch Lomuto quen thuộc, lấy phần tử cuối đoạn làm chốt.

```text
RQuickSort(A, l, h) ≡                 // Sắp đoạn A[l..h]
    if (l < h)
        k = Random(l, h);             // chọn ngẫu nhiên đều một chỉ số trong [l..h]
        swap(A[k], A[h]);             // đưa chốt về cuối đoạn
        p = Partition(A, l, h);
        RQuickSort(A, l, p - 1);
        RQuickSort(A, p + 1, h);
    endif;
End.

Partition(A, l, h) ≡                  // Phân hoạch theo chốt x = A[h]
    x = A[h];  i = l - 1;
    for (j = l..h-1)
        if (A[j] ≤ x)
            i = i + 1;
            swap(A[i], A[j]);
        endif;
    endfor;
    swap(A[i+1], A[h]);               // đặt chốt vào đúng vị trí
    return i + 1;
End.
```

Lời gọi ban đầu là `RQuickSort(A, 1, n)`. So với QuickSort thông thường, thuật toán chỉ thêm **hai dòng**: chọn một chỉ số ngẫu nhiên và đổi chỗ phần tử ở chỉ số đó với phần tử cuối. Phần còn lại, kể cả `Partition`, giữ nguyên. Chính vì vậy việc "ngẫu nhiên hóa" gần như không tốn thêm công sức cài đặt.

#### Chạy tay trên ví dụ

Xét $A = \langle 3, 8, 2, 5, 1, 4, 7, 6 \rangle$ với $n = 8$. Bảng dưới đây ghi lại một lần chạy cụ thể, với các chốt mà bộ sinh số ngẫu nhiên đã chọn. Mỗi lần gọi `Partition` trên đoạn độ dài $m$ cần đúng $m - 1$ phép so sánh (chốt được so sánh với từng phần tử còn lại).

| Lời gọi | Đoạn đang xét | Chốt (chọn ngẫu nhiên) | Sau `Partition` | Số phép so sánh |
|---|---|---|---|---|
| 1 | $\langle 3, 8, 2, 5, 1, 4, 7, 6 \rangle$ | 4 | $\langle 3, 2, 1 \rangle\ \mathbf{4}\ \langle 8, 6, 7, 5 \rangle$ | 7 |
| 2 | $\langle 3, 2, 1 \rangle$ | 2 | $\langle 1 \rangle\ \mathbf{2}\ \langle 3 \rangle$ | 2 |
| 3 | $\langle 8, 6, 7, 5 \rangle$ | 7 | $\langle 6, 5 \rangle\ \mathbf{7}\ \langle 8 \rangle$ | 3 |
| 4 | $\langle 6, 5 \rangle$ | 6 | $\langle 5 \rangle\ \mathbf{6}$ | 1 |

Kết quả thu được là $\langle 1, 2, 3, 4, 5, 6, 7, 8 \rangle$ sau tổng cộng **13** phép so sánh. Lần chạy này khá "may mắn": chốt đầu tiên là 4, gần với trung vị, nên dãy được chia thành hai nửa cân đối. Để so sánh, nếu chạy QuickSort chọn chốt cuối trên dãy đã sắp $\langle 1, 2, \dots, 8 \rangle$ thì mỗi lần phân hoạch chỉ tách được một phần tử, và cần $7 + 6 + \dots + 1 = 28$ phép so sánh. Ở một lần chạy khác trên cùng dãy, các chốt có thể khác và số phép so sánh cũng khác, nhưng **kết quả luôn là dãy đã sắp**. Đây đúng là đặc trưng của thuật toán Las Vegas: kết quả cố định, chỉ có chi phí là ngẫu nhiên.

#### Độ phức tạp (kỳ vọng)

Thời gian chạy của QuickSort tỉ lệ với tổng số phép so sánh $X$, vì mọi công việc khác (đổi chỗ, gọi đệ quy) đều bị chặn bởi số phép so sánh cộng $O(n)$. Vậy ta chỉ cần tính $E[X]$. Để đơn giản, giả sử các phần tử đôi một khác nhau, và gọi $z_1 < z_2 < \dots < z_n$ là các phần tử theo thứ tự tăng dần (tức là theo thứ tự trong dãy kết quả, không phải thứ tự trong dãy vào).

Việc đếm trực tiếp $X$ rất khó vì các lần chọn chốt ảnh hưởng lẫn nhau. Mẹo ở đây là đếm theo **từng cặp phần tử** bằng **biến chỉ báo**. Với mỗi cặp $i < j$, đặt $X_{ij} = 1$ nếu $z_i$ và $z_j$ được so sánh với nhau trong suốt quá trình chạy, ngược lại $X_{ij} = 0$. Một cặp được so sánh nhiều nhất một lần, vì phép so sánh chỉ xảy ra khi một trong hai phần tử đang là chốt, và sau lần phân hoạch đó chốt nằm cố định ở vị trí cuối cùng, không tham gia các lời gọi sau. Do đó tổng số phép so sánh là $X = \sum_{i<j} X_{ij}$.

Câu hỏi còn lại là: **khi nào $z_i$ và $z_j$ được so sánh?** Xét tập $Z_{ij} = \{z_i, z_{i+1}, \dots, z_j\}$ gồm hai phần tử này và mọi phần tử có giá trị nằm giữa chúng. Chừng nào chưa có phần tử nào của $Z_{ij}$ được chọn làm chốt, cả tập vẫn nằm chung trong một đoạn, vì mọi chốt được chọn trước đó hoặc nhỏ hơn tất cả, hoặc lớn hơn tất cả các phần tử của $Z_{ij}$, nên không tách chúng ra. Gọi $z$ là phần tử **đầu tiên** của $Z_{ij}$ được chọn làm chốt. Nếu $z = z_i$ hoặc $z = z_j$ thì hai phần tử được so sánh với nhau, vì chốt được so sánh với mọi phần tử trong đoạn. Nếu $z_i < z < z_j$ thì lần phân hoạch theo $z$ đưa $z_i$ sang đoạn bên trái và $z_j$ sang đoạn bên phải, và từ đó hai phần tử **không bao giờ** được so sánh với nhau nữa.

Vì chốt được chọn ngẫu nhiên đều trong đoạn chứa cả $Z_{ij}$, mỗi phần tử trong $j - i + 1$ phần tử của $Z_{ij}$ có khả năng như nhau là phần tử đầu tiên được chọn. Trong đó chỉ có 2 trường hợp thuận lợi ($z_i$ hoặc $z_j$), nên
$$P(X_{ij} = 1) = \frac{2}{j - i + 1}.$$
Công thức này cũng cho ta một trực giác: hai phần tử có giá trị gần nhau ($j - i$ nhỏ) rất dễ được so sánh, còn hai phần tử cách xa nhau thì hiếm khi.

Cuối cùng, áp dụng **tính tuyến tính của kỳ vọng** (không cần các $X_{ij}$ độc lập) và đặt $k = j - i$:
$$E[X] = \sum_{i=1}^{n-1}\sum_{j=i+1}^{n} \frac{2}{j-i+1} = \sum_{i=1}^{n-1}\sum_{k=1}^{n-i} \frac{2}{k+1} < \sum_{i=1}^{n-1} 2H_n = O(n\log n),$$
với $H_n = 1 + \frac12 + \dots + \frac1n \approx \ln n$ là số điều hòa thứ $n$. Tính chính xác hơn, $E[X] \approx 2n\ln n \approx 1.39\, n\log_2 n$, tức là QuickSort ngẫu nhiên chỉ tốn khoảng 39% phép so sánh nhiều hơn cận dưới $n\log_2 n$ của mọi thuật toán sắp xếp dựa trên so sánh.

Bảng sau đặt hai phiên bản QuickSort cạnh nhau để thấy rõ cái được của việc ngẫu nhiên hóa:

| | QuickSort tất định (chốt cuối) | QuickSort ngẫu nhiên |
|---|---|---|
| Trường hợp xấu nhất | $O(n^2)$, gặp ngay với dãy đã sắp | $O(n^2)$, nhưng chỉ khi các lần chọn chốt cực kỳ không may |
| Trung bình / kỳ vọng | $O(n\log n)$ **nếu** dữ liệu vào ngẫu nhiên | $O(n\log n)$ với **mọi** dữ liệu vào |
| Bộ nhớ phụ (ngăn xếp đệ quy) | $O(n)$ trong trường hợp xấu nhất | $O(\log n)$ kỳ vọng |

Điều đáng chú ý là trường hợp xấu nhất $O(n^2)$ **không biến mất**: nếu lần nào cũng chọn trúng phần tử nhỏ nhất hoặc lớn nhất làm chốt, thuật toán vẫn chạy chậm như bản tất định. Điều thay đổi là trường hợp xấu không còn gắn với một dữ liệu cụ thể nào, mà chỉ xảy ra khi chuỗi lựa chọn ngẫu nhiên cực kỳ không may, với xác suất nhỏ không đáng kể khi $n$ lớn. Đây là ý nghĩa thực tế của dòng "trung bình / kỳ vọng" trong bảng: bản tất định chỉ nhanh khi người dùng "hợp tác" đưa dữ liệu ngẫu nhiên, còn bản ngẫu nhiên tự bảo đảm điều đó.

#### Chứng minh tính đúng (bất biến vòng lặp)

Vì QuickSort ngẫu nhiên là thuật toán Las Vegas, tính đúng của nó được chứng minh như với thuật toán tất định: ta chứng minh `Partition` đúng bằng bất biến vòng lặp, rồi chứng minh `RQuickSort` đúng bằng quy nạp.

**Bất biến của `Partition`.** Ở đầu mỗi lần lặp với chỉ số $j$, ba điều sau đồng thời đúng: mọi phần tử trong $A[l..i]$ đều $\le x$; mọi phần tử trong $A[i+1..j-1]$ đều $> x$; và $A[h] = x$. Hình dung đoạn $A[l..h]$ được chia thành bốn vùng: vùng "$\le x$" ở đầu, tiếp theo là vùng "$> x$", sau đó là vùng chưa xét $A[j..h-1]$, và chốt nằm ở cuối.

**Khởi tạo.** Trước lần lặp đầu tiên, $i = l - 1$ và $j = l$, nên cả hai vùng "$\le x$" và "$> x$" đều rỗng, bất biến đúng một cách hiển nhiên; chốt $x$ được đặt ở $A[h]$ ngay từ đầu.

**Duy trì.** Xét phần tử $A[j]$ đang được xét. Nếu $A[j] > x$, thuật toán chỉ tăng $j$, và vùng "$> x$" dài thêm đúng phần tử đó, nên bất biến vẫn đúng. Nếu $A[j] \le x$, thuật toán tăng $i$ rồi đổi chỗ $A[i]$ với $A[j]$. Sau phép đổi chỗ, phần tử $\le x$ vừa xét nằm ở cuối vùng "$\le x$", còn phần tử $> x$ trước đây ở vị trí $A[i]$ (phần tử đầu của vùng "$> x$") được chuyển về cuối vùng "$> x$". Cả hai vùng vẫn giữ đúng tính chất, và bất biến được duy trì. Phần tử $A[h]$ không bị đụng tới vì $j$ chỉ chạy tới $h - 1$.

**Kết thúc.** Vòng lặp dừng khi $j = h$, lúc đó vùng chưa xét rỗng và đoạn được chia thành ba phần: $A[l..i] \le x$, $A[i+1..h-1] > x$ và $A[h] = x$. Phép đổi chỗ cuối cùng giữa $A[i+1]$ và $A[h]$ đưa chốt về vị trí $p = i+1$, đưa phần tử $> x$ ở $A[i+1]$ ra cuối đoạn, và ta có $A[l..p-1] \le A[p] < A[p+1..h]$. Vậy `Partition` trả về đúng vị trí cuối cùng của chốt.

**Tính đúng của `RQuickSort`** được chứng minh bằng quy nạp theo độ dài đoạn. Đoạn có độ dài 0 hoặc 1 hiển nhiên đã được sắp, và thuật toán không làm gì với nó. Với đoạn dài hơn, sau `Partition` chốt nằm đúng vị trí cuối cùng của nó trong dãy đã sắp, mọi phần tử bên trái không lớn hơn chốt và mọi phần tử bên phải lớn hơn chốt. Hai đoạn hai bên đều ngắn hơn đoạn ban đầu, nên theo giả thiết quy nạp chúng được sắp đúng sau hai lời gọi đệ quy. Ghép lại, cả đoạn được sắp. $\blacksquare$

Điểm quan trọng của chứng minh này là nó **không phụ thuộc vào chốt nào được chọn**: dù bộ sinh số ngẫu nhiên trả về chỉ số nào, mọi lập luận ở trên vẫn đúng. Vì vậy thuật toán **luôn đúng**, chỉ thời gian chạy là ngẫu nhiên, và QuickSort ngẫu nhiên là thuật toán **Las Vegas**.

**Tính thỏa hiệp** của bài toán kinh điển này có thể tóm lại như sau: ta chấp nhận thời gian chạy là một đại lượng ngẫu nhiên, có thể chậm nhưng chỉ với xác suất rất nhỏ, để đổi lấy kỳ vọng $O(n\log n)$ trên **mọi** dữ liệu, và cái giá phải trả chỉ là hai dòng lệnh thêm vào so với bản tất định.

### 3.5. Bài toán trong slide: Cặp điểm gần nhất (Closest-pair Problem)

*(Slide 42–47)*

#### Phát biểu

Cho tập $n$ điểm trong mặt phẳng, ta cần tìm **cặp điểm gần nhau nhất** theo khoảng cách Euclid. Bài toán này có nhiều ứng dụng trong đồ họa, hệ thống thông tin địa lý hay điều khiển giao thông (phát hiện hai đối tượng sắp va chạm).

Bài toán đã có hai lời giải truyền thống. Cách **vét cạn** (brute-force) xét mọi cặp điểm và tính khoảng cách, tốn $O(n^2)$ vì có $n(n-1)/2$ cặp. Cách **chia để trị** chia tập điểm làm đôi theo một đường thẳng đứng, giải đệ quy hai nửa, rồi xử lý các cặp nằm sát đường chia, đạt $O(n\log n)$. Phương pháp ngẫu nhiên dưới đây cho phép xuống tới thời gian tuyến tính, với xác suất rất cao.

#### Ý tưởng phương pháp ngẫu nhiên

Trực giác là hai điểm ở rất xa nhau không thể là cặp gần nhất, nên không cần tính khoảng cách giữa chúng. Vì vậy ta chia mặt phẳng thành một số **miền** (ô lưới) khác nhau, phân các điểm vào miền tương ứng, và chỉ tính khoảng cách giữa các điểm **trong cùng một miền**. Cách làm này gần giống chia để trị, vì cũng chia bài toán thành nhiều bài toán con, nhưng khác ở chỗ **không có bước tổng hợp**: kết quả cuối cùng chỉ là giá trị nhỏ nhất trong các miền.

Vấn đề then chốt là chia miền thế nào, cụ thể là dùng lưới với kích thước ô bao nhiêu. Nếu ô quá lớn, mỗi ô chứa rất nhiều điểm và việc so sánh trong ô lại tốn gần $O(n^2)$. Nếu ô quá nhỏ, cặp gần nhất có thể bị tách sang hai ô khác nhau. Kích thước lý tưởng là xấp xỉ khoảng cách nhỏ nhất, nhưng đó lại chính là điều ta đang đi tìm. Lời giải của slide là **dùng yếu tố ngẫu nhiên để chọn kích thước lưới**: lấy một mẫu ngẫu nhiên các điểm, tính khoảng cách nhỏ nhất trong mẫu, và dùng nó làm kích thước ô. Đây là cơ chế "lấy mẫu đại diện" đã nêu ở mục 3.1.

#### Thuật toán

Thuật toán nhận **dữ liệu vào** là tập $S = \{x_1, x_2, \dots, x_n\} \subset \mathbb{R}^2$ và trả về **kết quả** $d = \min\{d(x_i, x_j)\},\ i \ne j$. Thuật toán gồm năm bước:

| Bước | Nội dung |
|---|---|
| **Step 1** | Chọn **ngẫu nhiên** tập con $S_1 = \{x_{i_1}, x_{i_2}, \dots, x_{i_m}\}$ với $m = n^{2/3}$. Tìm khoảng cách nhỏ nhất trong $S_1$, ký hiệu $\delta$. |
| **Step 2** | Thiết lập lưới vuông $T$ với ô kích thước $\delta \times \delta$. |
| **Step 3** | Từ $T$, thiết lập 4 lưới vuông $T_1, T_2, T_3, T_4$ với ô kích thước gấp đôi, $2\delta \times 2\delta$. Bốn lưới này lệch nhau một ô của $T$ theo chiều ngang và/hoặc chiều dọc. |
| **Step 4** | Với mỗi lưới $T_i$, tìm phân hoạch $S = S_1^{(i)} \cup S_2^{(i)} \cup \dots \cup S_k^{(i)}$ ($i = 1..4$), trong đó mỗi $S_k^{(i)}$ là phần giao khác rỗng của $S$ với một ô lưới của $T_i$. |
| **Step 5** | Với mỗi cặp $x_p, x_q \in S_k^{(i)}$, tính $d(x_p, x_q)$. Trả về khoảng cách bé nhất tìm được. |

Step 1 là bước duy nhất dùng yếu tố ngẫu nhiên: nó cho ta một ước lượng $\delta$ cho khoảng cách nhỏ nhất, chỉ dựa trên một mẫu nhỏ. Step 2 và Step 3 dựng lưới dựa trên ước lượng đó. Lý do phải dùng tới bốn lưới lệch nhau thay vì chỉ một lưới là để không bỏ sót những cặp điểm nằm sát đường biên giữa hai ô. Step 4 phân các điểm vào ô, và Step 5 chỉ so sánh các điểm trong cùng một ô.

**Ví dụ minh họa (slide 45–46).** Với $n = 11$ điểm, ta lấy ngẫu nhiên $m = 5$ điểm $S_1 = \{x_1, \dots, x_5\}$ và tìm được $\delta = d(x_1, x_2)$. Từ đó dựng lưới $T$ cạnh $\delta$, rồi dựng 4 lưới $T_1..T_4$ cạnh $2\delta$, và chỉ so sánh các điểm nằm cùng ô trong từng lưới. Số cặp phải xét giảm đi rõ rệt so với việc xét toàn bộ $11 \cdot 10 / 2 = 55$ cặp.

**[Bổ sung] Vì sao thuật toán luôn cho kết quả đúng?** Gọi $d^*$ là khoảng cách nhỏ nhất thực sự trong $S$. Vì $S_1 \subseteq S$, khoảng cách nhỏ nhất trong $S_1$ không thể nhỏ hơn khoảng cách nhỏ nhất trong cả tập, tức là $\delta \ge d^*$; do đó cặp điểm gần nhất cách nhau không quá $\delta$. Hai điểm cách nhau không quá $\delta$ thì nằm trong cùng một ô hoặc hai ô kề nhau (kể cả kề theo đường chéo) của lưới $T$, vì mỗi ô có cạnh đúng bằng $\delta$. Mỗi ô của các lưới $T_1..T_4$ có cạnh $2\delta$, gồm $2\times 2$ ô của $T$, và bốn lưới được dịch chuyển lệch nhau một ô của $T$ theo các hướng khác nhau. Nhờ vậy, với bất kỳ khối $2 \times 2$ ô kề nhau nào của $T$, **có ít nhất một lưới** trong bốn lưới nhận khối đó làm một ô, tức là chứa trọn cặp điểm gần nhất trong cùng một ô. Suy ra cặp gần nhất chắc chắn được xét ở Step 5, và thuật toán luôn trả về đúng $d^*$.

Lập luận trên không hề phụ thuộc vào việc mẫu $S_1$ được chọn thế nào: dù $\delta$ lớn hay nhỏ, miễn $\delta \ge d^*$ thì kết quả vẫn đúng. Yếu tố ngẫu nhiên chỉ ảnh hưởng tới **thời gian chạy**: nếu mẫu không may cho ra $\delta$ quá lớn thì mỗi ô chứa nhiều điểm và Step 5 phải xét nhiều cặp. Theo bảng ở mục 3.1, thuật toán này mang **tính chất Las Vegas**: kết quả luôn đúng, thời gian là ngẫu nhiên.

#### Đánh giá thuật toán

*(Slide 47)*

Chi phí của từng bước được slide đánh giá như sau:

| Bước | Chi phí |
|---|---|
| Step 1 | Lấy ngẫu nhiên $n^{2/3}$ điểm: $O(n)$. Tìm khoảng cách nhỏ nhất trong $n^{2/3}$ điểm bằng chia để trị: $O(n^{2/3}\log n^{2/3})$. **Tổng: $O(n)$** |
| Step 2–4 | Dựng lưới và phân hoạch (dùng băm): $O(n)$ |
| Step 5 | Số khoảng cách phải tính trong các phân hoạch là $O(n)$ **với xác suất** $\ge 1 - 2e^{-cn^{1/6}}$ |

Ở Step 1, kích thước mẫu $m = n^{2/3}$ được chọn khéo léo: mẫu đủ nhỏ để việc giải bài toán trên mẫu bằng chia để trị tốn $O(n^{2/3}\log n)$, vẫn nhỏ hơn $O(n)$, nhưng cũng đủ lớn để $\delta$ ước lượng tốt khoảng cách nhỏ nhất của toàn bộ tập. Ở Step 2–4, việc dựng lưới và phân điểm vào ô có thể làm bằng bảng băm: mỗi điểm được ánh xạ vào ô của nó bằng phép chia tọa độ cho $\delta$ (hoặc $2\delta$) và lấy phần nguyên, nên chỉ tốn $O(1)$ cho mỗi điểm, tổng $O(n)$. Step 5 là bước duy nhất mà chi phí phụ thuộc vào may rủi: số cặp phải xét bằng tổng bình phương số điểm trong các ô, và slide khẳng định con số này là $O(n)$ với xác suất ít nhất $1 - 2e^{-cn^{1/6}}$, trong đó $c$ là một hằng số dương. Khi $n$ lớn, đại lượng $2e^{-cn^{1/6}}$ tiến về 0 rất nhanh, nên xác suất thất bại gần như bằng 0.

$\Rightarrow$ Thuật toán chạy trong thời gian **tuyến tính $O(n)$ với xác suất rất cao**, nhanh hơn $O(n\log n)$ của chia để trị. Đây là cái giá của thỏa hiệp: thời gian tuyến tính không được đảm bảo tuyệt đối mà chỉ đạt được với xác suất gần 1. Ngay cả trong trường hợp hiếm hoi mẫu không may, thuật toán vẫn trả về đúng cặp điểm gần nhất, chỉ chậm hơn mà thôi.

---

## 4. Phương pháp xấp xỉ (Approximation)

*(Slide 48–54)*

Ba phương pháp trước đã cho thấy ba kiểu thỏa hiệp khác nhau: tham lam bỏ việc xem xét lại các lựa chọn, trực tuyến chấp nhận thiếu thông tin về tương lai, ngẫu nhiên chấp nhận rủi ro về kết quả hoặc thời gian. Phương pháp xấp xỉ nhượng bộ ở một chỗ trực diện hơn cả: ta **không đòi hỏi nghiệm tối ưu nữa**, mà chỉ đòi hỏi một nghiệm gần tối ưu, với điều kiện độ "gần" này được bảo đảm bằng chứng minh. Đây là lựa chọn tự nhiên khi gặp các bài toán tối ưu NP-khó, nơi mà việc tìm nghiệm tối ưu chính xác có lẽ không bao giờ làm được trong thời gian đa thức.

### 4.1. Ý tưởng phương pháp

*(Slide 49–52)*

Để thấy vì sao cần phương pháp xấp xỉ, hãy nhắc lại vị trí của các bài toán khó trong lý thuyết độ phức tạp. Trong lớp NP, các bài toán **quyết định** khó nhất được gọi là **NP-đầy đủ (NPC)**: mọi bài toán trong NP đều quy được về chúng trong thời gian đa thức. Mỗi bài toán quyết định loại này thường có một **dạng tối ưu** tương ứng. Chẳng hạn, câu hỏi "có phủ đỉnh nào gồm không quá $k$ đỉnh không?" là bài toán quyết định, còn "tìm phủ đỉnh nhỏ nhất" là bài toán tối ưu. Dạng tối ưu ít nhất cũng khó như dạng quyết định, vì biết nghiệm tối ưu thì trả lời ngay được câu hỏi quyết định, nên các bài toán tối ưu này được xếp vào lớp **NP-khó (NP-hard)**. Hiện nay chưa ai tìm được thuật toán thời gian đa thức cho bất kỳ bài toán nào trong số đó.

Vậy **phải làm gì với những bài toán như vậy?** Một lựa chọn là vẫn tìm nghiệm tối ưu bằng các thuật toán thử sai có cải tiến, điển hình là **nhánh cận**. Nhánh cận cắt được nhiều nhánh vô ích và trên nhiều bộ dữ liệu chạy khá nhanh, nhưng nó **không đảm bảo** giải được bài toán trong thời gian chấp nhận được: với những dữ liệu không thuận lợi, số nhánh phải duyệt vẫn tăng theo hàm mũ. Hướng tiếp cận còn lại là **giải xấp xỉ**, tức là từ bỏ yêu cầu tối ưu tuyệt đối với hy vọng đổi lấy thời gian chạy nhanh hơn hẳn.

Việc từ bỏ này không chỉ là bất đắc dĩ mà còn có lý do thực tế. Thứ nhất, **đôi khi một lời giải đủ tốt là đủ**: một lộ trình giao hàng dài hơn tối ưu vài phần trăm nhưng tính xong trong một giây thường có giá trị hơn một lộ trình tối ưu phải chờ nhiều ngày. Thứ hai, trong thực tế **dữ liệu vào có thể không thật chính xác**: khoảng cách, chi phí, thời gian đều là số đo hoặc ước lượng có sai số. Khi bản thân dữ liệu đã sai lệch vài phần trăm, việc dốc sức tìm nghiệm "tối ưu tuyệt đối" trên dữ liệu đó không có nhiều ý nghĩa, vì nghiệm tối ưu trên dữ liệu sai chưa chắc đã tối ưu trên dữ liệu thật.

Thuật toán xấp xỉ thường được xây dựng dựa trên **cảm nhận, kinh nghiệm (heuristic)** về bài toán: ta quan sát cấu trúc của bài toán, đoán xem lựa chọn nào "có vẻ hợp lý", rồi biến trực giác đó thành quy tắc. Slide nhấn mạnh bản chất của khái niệm này: *một heuristic là một quy tắc được rút ra từ kinh nghiệm, chứ không phải một khẳng định được chứng minh bằng toán học.*

**[Bổ sung] Ý tưởng tóm gọn:** với bài toán tối ưu NP-khó, thay vì tìm nghiệm tối ưu (mất thời gian mũ), ta tìm trong thời gian **đa thức** một nghiệm khả thi mà giá trị **được bảo đảm** không tệ hơn nghiệm tối ưu quá một hệ số $\rho$. Như vậy, thứ bị nhượng bộ là tính tối ưu, thứ thu về là thời gian đa thức, và hệ số $\rho$ chính là thước đo cho biết ta đã nhượng bộ bao nhiêu.

> **[Bổ sung] Phân biệt heuristic và thuật toán xấp xỉ.** Heuristic chỉ "thường cho kết quả tốt", không kèm bảo đảm nào. Thuật toán xấp xỉ theo nghĩa chặt có **bảo đảm được chứng minh**: với mọi input, nghiệm tìm được không tệ hơn nghiệm tối ưu quá hệ số $\rho$. Nói cách khác, heuristic có thể là điểm xuất phát để thiết kế, nhưng chỉ khi chứng minh được hệ số $\rho$ thì ta mới có một thuật toán xấp xỉ. Chứng minh hệ số này là nội dung của mục 4.3.

#### Mục tiêu và khó khăn

*(Slide 52)*

Một thuật toán xấp xỉ phải đồng thời đạt hai **mục tiêu**. Mục tiêu thứ nhất là thời gian chạy phải **đa thức**; nếu không, ta chẳng được lợi gì so với việc tìm nghiệm tối ưu bằng thử sai. Mục tiêu thứ hai là nghiệm tìm được phải **đủ tốt**, tức là gần với nghiệm tối ưu; nếu không, một thuật toán trả về nghiệm khả thi bất kỳ cũng đạt mục tiêu thứ nhất nhưng hoàn toàn vô dụng. Hai mục tiêu này kéo về hai phía ngược nhau, và thiết kế thuật toán xấp xỉ chính là tìm điểm cân bằng giữa chúng.

Mục tiêu thứ hai dẫn tới một **khó khăn** mang tính nghịch lý: ta phải chứng minh nghiệm tìm được gần với nghiệm tối ưu, **trong khi lại không biết nghiệm tối ưu!** Nếu tính được nghiệm tối ưu để so sánh thì ta đã không cần thuật toán xấp xỉ.

> **[Bổ sung]** Cách vượt qua khó khăn này thường là tìm một **cận** cho nghiệm tối ưu (cận dưới với bài toán cực tiểu, cận trên với bài toán cực đại) mà tính được dễ dàng, rồi so sánh nghiệm xấp xỉ với cận đó thay vì so với nghiệm tối ưu. Nếu nghiệm xấp xỉ không vượt quá $\rho$ lần cận dưới, mà cận dưới lại không vượt quá nghiệm tối ưu, thì nghiệm xấp xỉ cũng không vượt quá $\rho$ lần nghiệm tối ưu, dù ta chưa từng biết nghiệm tối ưu là gì. Ví dụ ở mục 4.4 minh họa kỹ thuật này.

### 4.2. Lược đồ và độ phức tạp

*[Bổ sung: slide nhấn mạnh rằng thiết kế thuật toán xấp xỉ phụ thuộc vào từng bài toán, không có lược đồ chung. Phần dưới đây tổng hợp các khuôn mẫu thiết kế thường gặp.]*

#### Lược đồ

Khác với tham lam, thuật toán xấp xỉ không có một lược đồ duy nhất dùng được cho mọi bài toán. Tuy vậy, rất nhiều thuật toán xấp xỉ đi theo cùng một mạch suy nghĩ, và mạch suy nghĩ này gắn chặt với cách vượt qua khó khăn ở mục 4.1: muốn có cận cho nghiệm tối ưu thì hãy giải một bài toán dễ hơn.

Một thuật toán xấp xỉ nhận **input** là một thể hiện $I$ của bài toán tối ưu NP-khó, và trả về **output** là một nghiệm khả thi $s_a$ sao cho $f(s_a)$ không tệ hơn $f(s^*)$ quá hệ số $\rho$. Để đi từ $I$ tới $s_a$, thuật toán dùng ba hàm chức năng. Hàm `Relax(I)` **nới lỏng** những ràng buộc "khó" của bài toán, ví dụ bỏ yêu cầu biến phải nhận giá trị nguyên, hoặc bỏ yêu cầu lời giải phải là một chu trình, để được một bài toán giải được trong thời gian đa thức. Hàm `Solve(R)` giải tối ưu bài toán đã nới lỏng. Vì bài toán nới lỏng có ít ràng buộc hơn, tập nghiệm của nó rộng hơn tập nghiệm của bài toán gốc, nên giá trị nghiệm tối ưu của nó là một **cận** của nghiệm tối ưu gốc: cận dưới với bài toán cực tiểu, cận trên với bài toán cực đại. Tuy nhiên nghiệm này thường không khả thi với bài toán gốc, nên cuối cùng hàm `Repair(I, s)` **sửa** hoặc **làm tròn** nó thành một nghiệm khả thi, sao cho giá trị không xấu đi quá $\rho$ lần.

Ghép ba bước lại, ta có **lược đồ "nới lỏng – giải – sửa"**:

```text
Approx(I) ≡                       // I: bài toán tối ưu NP-khó
    R = Relax(I);                 // bài toán dễ hơn, giải được trong thời gian đa thức
    s = Solve(R);                 // f(s) là cận của nghiệm tối ưu (dùng khi chứng minh)
    sa = Repair(I, s);            // biến s thành nghiệm khả thi của I
    return sa;
End.
```

Điểm hay của lược đồ này là nó tự mang theo cách chứng minh: bước `Solve` cung cấp cận, bước `Repair` là chỗ duy nhất có thể làm nghiệm xấu đi, nên chỉ cần chặn mức xấu đi ở bước này là có ngay hệ số $\rho$. Lấy ví dụ bài toán TSP có bất đẳng thức tam giác: bài toán nới lỏng là **cây khung nhỏ nhất**, vì bỏ một cạnh khỏi chu trình thì được một cây khung; bước sửa là đi vòng quanh cây rồi "đi tắt" qua các đỉnh đã thăm (mục 4.5.1).

Ngoài lược đồ trên, các thuật toán xấp xỉ còn được xây dựng theo một vài khuôn mẫu khác. Bảng dưới đây tổng hợp bốn kỹ thuật thiết kế thường gặp:

| Kỹ thuật | Ý tưởng | Ví dụ |
|---|---|---|
| **Tham lam** | Chọn cục bộ như phương pháp tham lam; không còn tối ưu nhưng chặn được sai số | Vertex Cover (mục 4.4), Knapsack (mục 4.5.2), Set Cover (hệ số $\ln n$) |
| **Nới lỏng và sửa / làm tròn** | Giải bài toán dễ hơn rồi chuyển thành nghiệm khả thi | TSP qua cây khung nhỏ nhất, Vertex Cover qua quy hoạch tuyến tính |
| **Tìm kiếm cục bộ** | Bắt đầu từ một nghiệm, cải thiện dần tới khi không cải thiện được nữa | Max-Cut (hệ số $\tfrac12$), 2-opt cho TSP |
| **Làm thô dữ liệu + quy hoạch động** | Làm tròn dữ liệu để quy hoạch động chạy trong thời gian đa thức | FPTAS cho Knapsack |

Có thể rút ra hai nhận xét từ bảng này. Một là các phương pháp thiết kế đã học không loại trừ nhau: tham lam ở mục 1 xuất hiện lại ở đây như một công cụ xây dựng thuật toán xấp xỉ, chỉ khác là ta không còn đòi hỏi nó cho nghiệm tối ưu mà chỉ đòi hỏi chặn được sai số. Hai là cùng một bài toán có thể được xấp xỉ bằng nhiều kỹ thuật khác nhau, như Vertex Cover vừa có thuật toán tham lam vừa có thuật toán làm tròn nghiệm quy hoạch tuyến tính, và việc chọn kỹ thuật nào tùy thuộc vào cấu trúc bài toán cũng như hệ số mong muốn.

#### Độ phức tạp

Với thuật toán xấp xỉ, yêu cầu bắt buộc về thời gian là phải **đa thức**, đúng như mục tiêu 1 ở slide 52. Nhưng câu chuyện độ phức tạp không dừng ở đó. Với nhiều bài toán, ta có thể **điều chỉnh** giữa độ chính xác và thời gian chạy: chịu chạy lâu hơn thì được nghiệm gần tối ưu hơn. Đây chính là "thỏa hiệp có kiểm soát", trong đó người dùng tự chọn mức nhượng bộ phù hợp với nhu cầu của mình. Bảng sau phân loại thuật toán xấp xỉ theo mức độ kiểm soát này:

| Loại thuật toán | Bảo đảm chất lượng | Thời gian |
|---|---|---|
| **$\rho$-xấp xỉ** | Hệ số $\rho$ cố định (ví dụ 2) | Đa thức theo $n$ |
| **PTAS** (Polynomial-Time Approximation Scheme) | Hệ số $1 + \varepsilon$ (hoặc $1 - \varepsilon$ với bài toán cực đại), $\varepsilon > 0$ tùy chọn | Đa thức theo $n$ khi cố định $\varepsilon$, ví dụ $O(n^{1/\varepsilon})$ |
| **FPTAS** (Fully PTAS) | Hệ số $1 \pm \varepsilon$ | Đa thức theo cả $n$ và $1/\varepsilon$, ví dụ $O(n^3/\varepsilon)$ cho Knapsack |

Thuật toán $\rho$-xấp xỉ cho một mức chất lượng cố định và không thể điều chỉnh. PTAS cho phép chọn $\varepsilon$ nhỏ tùy ý, nhưng $\varepsilon$ có thể xuất hiện ở số mũ của $n$: với $\varepsilon = 0{,}1$, thời gian $O(n^{1/\varepsilon})$ đã là $O(n^{10})$, đa thức về mặt lý thuyết nhưng khó dùng trong thực tế. FPTAS là trường hợp tốt nhất, vì thời gian chỉ tăng đa thức theo $1/\varepsilon$, nên giảm $\varepsilon$ đi mười lần chỉ làm thời gian tăng khoảng mười lần. Dù ở loại nào, quy luật chung vẫn là: muốn nghiệm càng gần tối ưu ($\varepsilon$ càng nhỏ) thì phải trả thời gian càng lớn.

### 4.3. Chứng minh tính đúng

*(Slide 52–53)*

Cũng như với phương pháp tham lam, "tính đúng" của một thuật toán xấp xỉ gồm hai khía cạnh. Khía cạnh thứ nhất là **tính đúng của lời giải**: nghiệm trả về phải **khả thi**, tức là thỏa mọi ràng buộc của bài toán. Phần này không có gì đặc biệt so với các thuật toán khác và thường được chứng minh bằng bất biến vòng lặp. Khía cạnh thứ hai là **chất lượng của lời giải**, đóng vai trò thay cho tính tối ưu: vì đã chấp nhận không tối ưu, câu hỏi bây giờ là nghiệm gần tối ưu đến mức nào. Để trả lời câu hỏi đó, ta cần các đại lượng đo lường được trình bày dưới đây.

#### Đánh giá thuật toán xấp xỉ

*(Slide 53)*

Gọi $s^*$ là nghiệm chính xác (tối ưu), $s_a$ là nghiệm xấp xỉ, và $f$ là hàm mục tiêu. Slide đưa ra hai đại lượng để đo khoảng cách giữa $s_a$ và $s^*$.

Đại lượng thứ nhất là **sai số tương đối (relative error)**, cho biết nghiệm xấp xỉ lệch khỏi nghiệm tối ưu bao nhiêu phần so với chính nghiệm tối ưu. Sai số này càng nhỏ càng tốt, lý tưởng là tiến về 0:

$$re(s_a) = \frac{f(s_a) - f(s^*)}{f(s^*)}$$

Đại lượng thứ hai là **hệ số chính xác (accuracy ratio)**, đo trực tiếp tỉ số giữa hai giá trị, càng gần 1 càng tốt:

$$r(s_a) = \frac{f(s_a)}{f(s^*)}$$

Hai đại lượng này thực ra là một, vì $re(s_a) = r(s_a) - 1$. Cách đọc chúng phụ thuộc vào loại bài toán. Với **bài toán cực đại**, nghiệm xấp xỉ không thể vượt nghiệm tối ưu, nên $f(s_a) \le f(s^*)$ và $r(s_a) \le 1$; hệ số **càng lớn càng tốt**, tiến tới 1 từ phía dưới. Đây là cách diễn đạt trong slide. Với **bài toán cực tiểu** thì ngược lại, $f(s_a) \ge f(s^*)$ nên $r(s_a) \ge 1$, và hệ số **càng nhỏ càng tốt**, tiến tới 1 từ phía trên. *[Bổ sung]* Để không phải phân biệt hai trường hợp, nhiều giáo trình quy ước lấy tỉ số theo chiều sao cho luôn $\ge 1$ (với bài toán cực đại thì lấy $f(s^*)/f(s_a)$). Nếu với **mọi** input mà $r(s_a) \le \rho$ thì thuật toán được gọi là **$\rho$-xấp xỉ** ($\rho$-approximation algorithm). Chữ "mọi" ở đây có vai trò giống như trong định nghĩa tỉ lệ cạnh tranh ở mục 2.3: hệ số $\rho$ là một bảo đảm cho trường hợp xấu nhất, không phải con số đo trên vài bộ dữ liệu thử.

#### [Bổ sung] Các bước chứng minh hệ số xấp xỉ

Khó khăn nêu ở slide 52 là phải so sánh với $f(s^*)$ mà ta **không biết**. Cách làm chuẩn để vượt qua khó khăn đó, viết cho bài toán cực tiểu (bài toán cực đại làm tương tự với cận trên), gồm bốn bước nối tiếp nhau.

Bước đầu tiên là **tìm một cận dưới** $LB$ của nghiệm tối ưu, tức là một đại lượng mà ta tính được hoặc lập luận được, thỏa $LB \le f(s^*)$. Cận này không cần tính ra trong thuật toán; nó chỉ cần tồn tại trong chứng minh. Bước thứ hai là **chặn nghiệm xấp xỉ theo cận đó**, chứng minh $f(s_a) \le \rho \cdot LB$. Đây thường là bước đòi hỏi hiểu rõ thuật toán nhất, vì phải chỉ ra mỗi phần chi phí của nghiệm xấp xỉ được "trả" bởi một phần của cận. Bước thứ ba là **kết luận** bằng cách ghép hai bất đẳng thức: $f(s_a) \le \rho \cdot LB \le \rho \cdot f(s^*)$, tức là $r(s_a) \le \rho$. Như vậy $f(s^*)$ chỉ xuất hiện như một đại lượng trung gian và không bao giờ cần được tính. Bước cuối cùng, không bắt buộc nhưng nên có, là đưa ra một **ví dụ chặt**: một input mà $f(s_a) = \rho \cdot f(s^*)$ (hoặc tỉ số tiến tới $\rho$). Ví dụ chặt cho thấy không thể phân tích tốt hơn $\rho$ cho thuật toán này, nghĩa là hệ số đã chứng minh phản ánh đúng chất lượng của thuật toán chứ không phải do lập luận còn lỏng.

Chìa khóa của cả quá trình là bước 1: chọn được một cận vừa dễ lập luận, vừa đủ sát để bước 2 thành công. Bảng dưới đây liệt kê các cận thường dùng cho những bài toán quen thuộc:

| Bài toán | Cận của nghiệm tối ưu | Lý do |
|---|---|---|
| Vertex Cover | $\lvert M \rvert \le OPT$, với $M$ là một matching | Mỗi cạnh của $M$ cần một đỉnh riêng để phủ |
| TSP có bất đẳng thức tam giác | $w(\text{MST}) \le OPT$ | Bỏ một cạnh của chu trình tối ưu thì được một cây khung |
| Knapsack 0/1 (cực đại) | $OPT \le$ giá trị tối ưu của túi liên tục | Túi liên tục là bài toán nới lỏng, có nhiều lựa chọn hơn |
| Bin Packing | $\left\lceil \sum s_i \right\rceil \le OPT$ (thùng có kích thước 1) | Tổng kích thước đồ vật không vượt quá tổng sức chứa |

Có thể thấy ba trong bốn cận trên đến từ đúng ý tưởng nới lỏng ở mục 4.2: cây khung là chu trình bị bỏ ràng buộc "khép kín", túi liên tục là túi 0/1 bị bỏ ràng buộc "lấy trọn hoặc không lấy", và cận Bin Packing là bài toán bị bỏ ràng buộc "mỗi vật nằm trọn trong một thùng". Riêng cận matching của Vertex Cover đến từ một lập luận tổ hợp trực tiếp, sẽ được trình bày chi tiết ở mục 4.4.

> **Giới hạn của phương pháp:** không phải bài toán NP-khó nào cũng xấp xỉ tốt được. Ví dụ TSP **tổng quát** (không có bất đẳng thức tam giác) không có thuật toán $\rho$-xấp xỉ thời gian đa thức với bất kỳ hằng số $\rho$ nào, trừ khi $P = NP$. Lý do là nếu có một thuật toán như vậy, ta có thể dùng nó để giải bài toán chu trình Hamilton (một bài toán NP-đầy đủ) trong thời gian đa thức, bằng cách gán trọng số rất lớn cho những cặp đỉnh không có cạnh. Như vậy, mức độ "xấp xỉ được" cũng là một thước đo độ khó, và giữa các bài toán NP-khó có sự khác biệt rất lớn về mặt này.

### 4.4. Bài toán kinh điển: Phủ đỉnh (Vertex Cover)

*(Slide 54 nêu tên bài toán; phần trình bày chi tiết là [Bổ sung])*

#### Phát biểu

Cho đồ thị vô hướng $G = (V, E)$. Tìm tập đỉnh $C \subseteq V$ **nhỏ nhất** sao cho mọi cạnh đều có ít nhất một đầu mút thuộc $C$. Ta nói mỗi đỉnh trong $C$ "phủ" tất cả các cạnh kề với nó, và yêu cầu là phủ hết mọi cạnh bằng ít đỉnh nhất. Đây là bài toán NP-khó; dạng quyết định của nó ("có phủ đỉnh nào gồm không quá $k$ đỉnh không?") nằm trong danh sách 21 bài toán NP-đầy đủ của Karp.

Bài toán này xuất hiện tự nhiên trong nhiều tình huống giám sát. Nếu coi ngã tư là đỉnh và con đường là cạnh, thì việc đặt ít camera nhất ở các ngã tư sao cho quan sát được mọi con đường chính là tìm phủ đỉnh nhỏ nhất. Tương tự, trong một mạng máy tính, đặt ít thiết bị giám sát nhất ở các nút mạng sao cho theo dõi được mọi đường truyền cũng là bài toán phủ đỉnh.

**Mô hình hóa:** **input** là đồ thị $G = (V, E)$; **output** là tập đỉnh $C \subseteq V$ sao cho với mọi $(u, v) \in E$ thì $u \in C$ hoặc $v \in C$, và $\lvert C \rvert$ nhỏ nhất có thể.

#### Chiến lược

Ý tưởng của thuật toán xuất phát từ một quan sát đơn giản về một cạnh bất kỳ. Lấy một cạnh $(u, v)$ chưa được phủ. Để phủ được cạnh này, nghiệm tối ưu **chắc chắn** phải chứa $u$ hoặc $v$, nhưng ta không biết là đỉnh nào. Nếu đoán sai, ta có thể bị dẫn đi rất xa khỏi tối ưu. Vì không biết, ta **lấy cả hai**. Làm vậy có thể thừa một đỉnh so với cách chọn đúng, nhưng chắc chắn trong hai đỉnh vừa lấy có ít nhất một đỉnh "trúng" nghiệm tối ưu, nên trong mỗi cặp ta thừa nhiều nhất một đỉnh. Đó là lý do nghiệm thu được không bao giờ lớn quá gấp đôi nghiệm tối ưu. Sau khi lấy $u$ và $v$, mọi cạnh kề với $u$ hoặc $v$ đều đã được phủ, nên ta xóa chúng đi rồi lặp lại với phần đồ thị còn lại cho tới khi hết cạnh.

> Chiến lược có vẻ "tự nhiên" hơn là tham lam chọn **đỉnh bậc lớn nhất**, vì đỉnh bậc lớn phủ được nhiều cạnh nhất trong một lần chọn. Nhưng nó lại có bảo đảm kém hơn: có những đồ thị mà nó cho nghiệm gấp khoảng $\ln n$ lần tối ưu, và tỉ số này tăng không giới hạn khi $n$ lớn. Điều này cho thấy thiết kế thuật toán xấp xỉ phải đi kèm chứng minh, không thể chỉ dựa vào trực giác.

#### Thuật toán

Chiến lược trên được viết thành thuật toán như sau. Tập $E'$ lưu các cạnh chưa được phủ; mỗi vòng lặp lấy một cạnh trong $E'$, đưa cả hai đầu mút vào $C$ và loại khỏi $E'$ các cạnh vừa được phủ.

```text
Approx_Vertex_Cover(G) ≡
    C = ∅;
    E' = E;                              // các cạnh chưa được phủ
    while (E' ≠ ∅)
        Chọn một cạnh bất kỳ (u, v) ∈ E';
        C = C ∪ {u, v};                  // lấy cả hai đầu mút
        Xóa khỏi E' mọi cạnh kề với u hoặc v;   // các cạnh này đã được phủ
    endw;
    return C;
End.
```

Lưu ý rằng thuật toán cho phép chọn cạnh **bất kỳ**; kết quả cụ thể có thể khác nhau tùy thứ tự chọn, nhưng bảo đảm hệ số 2 chứng minh ở dưới đúng với mọi cách chọn.

#### Chạy tay trên ví dụ

Xét đồ thị 7 đỉnh sau, trong đó đỉnh 1 nằm ở trung tâm và nối với ba đỉnh 2, 3, 4, mỗi đỉnh này lại nối với một đỉnh "lá":

```text
        5           6
        |           |
        2 —— 1 —— 3
             |
             4 —— 7
```

Tập cạnh là $E = \{(1,2), (1,3), (1,4), (2,5), (3,6), (4,7)\}$. Ta chạy thuật toán, mỗi bước chọn cạnh đầu tiên còn lại theo thứ tự liệt kê:

| Bước | Cạnh được chọn | $C$ | Cạnh bị xóa khỏi $E'$ | $E'$ còn lại |
|---|---|---|---|---|
| 1 | $(1, 2)$ | $\{1, 2\}$ | $(1,2), (1,3), (1,4), (2,5)$ | $(3,6), (4,7)$ |
| 2 | $(3, 6)$ | $\{1, 2, 3, 6\}$ | $(3,6)$ | $(4,7)$ |
| 3 | $(4, 7)$ | $\{1, 2, 3, 4, 6, 7\}$ | $(4,7)$ | $\varnothing$ |

Ở bước 1, việc lấy đỉnh 1 xóa được cùng lúc ba cạnh nối với tâm, còn đỉnh 2 phủ thêm cạnh $(2, 5)$. Hai cạnh còn lại $(3, 6)$ và $(4, 7)$ không chung đỉnh với nhau, nên mỗi cạnh tốn thêm một bước và hai đỉnh.

**Kết quả:** $\lvert C \rvert = 6$. Trong khi đó nghiệm tối ưu là $C^* = \{2, 3, 4\}$ với $\lvert C^* \rvert = 3$: ba đỉnh này phủ cả ba cạnh nối với tâm lẫn ba cạnh nối với lá. *[Bổ sung]* Không thể làm tốt hơn 3 đỉnh, vì ba cạnh $(2,5), (3,6), (4,7)$ đôi một không chung đỉnh nên cần ba đỉnh khác nhau để phủ chúng. Vậy hệ số chính xác ở đây là $r = 6/3 = 2$. Ví dụ này đạt đúng hệ số 2, tức là cận 2 chứng minh dưới đây **không thể cải thiện** đối với thuật toán này (ví dụ chặt).

#### Độ phức tạp

Thoạt nhìn, thao tác "xóa khỏi $E'$ mọi cạnh kề với $u$ hoặc $v$" có vẻ tốn kém. Tuy nhiên, thuật toán có thể cài đặt tương đương bằng một lần duyệt danh sách cạnh: thay vì xóa cạnh, ta chỉ cần nhận biết một cạnh đã được phủ hay chưa bằng cách kiểm tra hai đầu mút của nó có thuộc $C$ không.

```text
for (mỗi cạnh (u, v) ∈ E)
    if (u ∉ C and v ∉ C)          // cạnh chưa được phủ
        C = C ∪ {u, v};
endfor;
```

Hai cách cài đặt cho cùng một kết quả nếu cạnh được xét theo cùng thứ tự, vì một cạnh "còn trong $E'$" khi và chỉ khi chưa đầu mút nào của nó thuộc $C$. Nếu lưu $C$ bằng một mảng đánh dấu theo đỉnh, mỗi phép kiểm tra và mỗi phép thêm đỉnh tốn $O(1)$. Khởi tạo mảng mất $O(\lvert V \rvert)$ và duyệt cạnh mất $O(\lvert E \rvert)$, nên tổng cộng là **$O(\lvert V \rvert + \lvert E \rvert)$**, tức là tuyến tính theo kích thước đồ thị. So với việc tìm phủ đỉnh nhỏ nhất bằng cách thử mọi tập con đỉnh, tốn $O(2^{\lvert V \rvert} \cdot \lvert E \rvert)$, đây là cái lợi về thời gian mà ta thu được nhờ thỏa hiệp.

#### Chứng minh tính đúng của lời giải

Ta cần chứng minh tập $C$ trả về là một phủ đỉnh, tức là mọi cạnh đều có ít nhất một đầu mút trong $C$. Công cụ là **bất biến vòng lặp**: *mọi cạnh đã bị xóa khỏi $E'$ đều có ít nhất một đầu mút thuộc $C$.*

Lúc **khởi tạo**, $E' = E$ nên chưa có cạnh nào bị xóa và bất biến đúng một cách hiển nhiên. Để thấy bất biến được **duy trì**, xét một vòng lặp chọn cạnh $(u, v)$: các cạnh bị xóa ở vòng này đều kề với $u$ hoặc $v$, mà cả $u$ lẫn $v$ vừa được đưa vào $C$, nên các cạnh này đều có đầu mút trong $C$; các cạnh đã bị xóa từ trước vẫn có đầu mút trong $C$ vì $C$ chỉ được thêm phần tử chứ không bị bớt. Khi **kết thúc**, vòng lặp dừng vì $E' = \varnothing$, nghĩa là mọi cạnh của $E$ đều đã bị xóa, và theo bất biến thì mọi cạnh đều được phủ. Vòng lặp chắc chắn dừng vì mỗi lần lặp xóa ít nhất cạnh $(u, v)$ khỏi $E'$. Vậy $C$ là một phủ đỉnh.

#### Chứng minh hệ số xấp xỉ 2

Chứng minh đi theo đúng bốn bước đã nêu ở mục 4.3. Trước hết ta cần một đối tượng để làm cận dưới. Gọi $M$ là tập các cạnh được chọn qua các vòng lặp, tức là các cạnh $(u, v)$ ở dòng "Chọn một cạnh bất kỳ". Các cạnh trong $M$ đôi một không chung đỉnh: khi một cạnh $(u, v)$ được chọn, mọi cạnh kề $u$ hoặc $v$ đều bị xóa khỏi $E'$ ngay lập tức, nên không cạnh nào có chung đầu mút với $(u, v)$ có thể được chọn về sau. Một tập cạnh đôi một không chung đỉnh như vậy được gọi là một **matching** (cặp ghép).

**Bước 1 (cận dưới).** Mọi phủ đỉnh, kể cả phủ tối ưu $C^*$, phải chứa ít nhất một đầu mút của mỗi cạnh trong $M$, vì nếu không thì cạnh đó không được phủ. Hơn nữa, các đầu mút này đôi một khác nhau, vì $M$ là matching nên hai cạnh khác nhau của $M$ không có đầu mút chung. Như vậy $C^*$ chứa ít nhất $\lvert M \rvert$ đỉnh khác nhau, tức là $\lvert C^* \rvert \ge \lvert M \rvert$. Ta có một cận dưới cho nghiệm tối ưu mà không cần biết $C^*$ là gì.

**Bước 2 (chặn nghiệm xấp xỉ).** Mỗi lần chọn một cạnh của $M$, thuật toán thêm đúng hai đỉnh mới vào $C$. Hai đỉnh này chưa có trong $C$ từ trước, vì nếu một trong hai đã thuộc $C$ thì cạnh đó đã bị xóa khỏi $E'$ và không thể được chọn. Ngoài các đầu mút của các cạnh trong $M$, thuật toán không thêm đỉnh nào khác. Do đó $\lvert C \rvert = 2\lvert M \rvert$.

**Bước 3 (kết luận).** Ghép hai kết quả trên, ta được $\lvert C \rvert = 2\lvert M \rvert \le 2\lvert C^* \rvert$, tức là $r = \dfrac{\lvert C \rvert}{\lvert C^* \rvert} \le 2$. Bất đẳng thức này đúng với mọi đồ thị và mọi thứ tự chọn cạnh, nên thuật toán là **2-xấp xỉ**.

**Bước 4 (ví dụ chặt).** Đồ thị ở phần chạy tay cho $r = 2$, nên hệ số 2 không thể giảm đối với thuật toán này. $\blacksquare$

Ví dụ này cho thấy cách vượt qua khó khăn ở slide 52: **không cần biết $C^*$, chỉ cần một cận dưới ($\lvert M \rvert$) cho nó.** Đáng chú ý là cận dưới $\lvert M \rvert$ được chính thuật toán tạo ra trong quá trình chạy: các cạnh mà thuật toán chọn vừa quyết định nghiệm xấp xỉ, vừa là bằng chứng cho thấy nghiệm tối ưu không thể nhỏ hơn bao nhiêu.

> **[Bổ sung] Thêm thông tin:** sau nhiều thập kỷ nghiên cứu, chưa ai tìm được thuật toán thời gian đa thức cho Vertex Cover với hệ số $2 - \varepsilon$ ($\varepsilon > 0$ là hằng số). Nếu giả thuyết Unique Games đúng thì điều đó là không thể. Thuật toán đơn giản ở trên gần như là tốt nhất có thể.

### 4.5. Các bài toán xấp xỉ khác

*(Slide 54)*

Như đã nói ở mục 4.2, thiết kế thuật toán xấp xỉ **phụ thuộc vào từng bài toán**; mỗi bài toán có cách xây dựng riêng, và cái chung giữa chúng là cách chứng minh qua cận của nghiệm tối ưu chứ không phải một lược đồ cố định. Ngoài Vertex Cover, slide nêu thêm hai bài toán dưới đây. Bài toán người du lịch là bài toán cực tiểu, minh họa lược đồ "nới lỏng – giải – sửa"; bài toán cái túi là bài toán cực đại, minh họa việc dùng tham lam kèm một bước sửa nhỏ để chặn sai số. *[Bổ sung: thuật toán và chứng minh tóm tắt do nhóm thêm.]*

#### 4.5.1. Người du lịch (TSP) có bất đẳng thức tam giác: thuật toán 2-xấp xỉ

**Bài toán:** cho đồ thị đầy đủ với trọng số cạnh $w$ thỏa bất đẳng thức tam giác $w(u, v) \le w(u, x) + w(x, v)$. Tìm chu trình đi qua mỗi đỉnh đúng một lần có tổng trọng số nhỏ nhất. Điều kiện bất đẳng thức tam giác có nghĩa là đi thẳng từ $u$ tới $v$ không bao giờ dài hơn đi vòng qua một điểm trung gian $x$. Điều kiện này thỏa mãn một cách tự nhiên khi trọng số là khoảng cách địa lý thực, và như sẽ thấy, nó chính là điều kiện giúp bài toán xấp xỉ được.

Thuật toán đi theo lược đồ "nới lỏng – giải – sửa". Bài toán nới lỏng là tìm **cây khung nhỏ nhất** (MST), giải được bằng thuật toán tham lam Prim. Bước sửa biến cây thành chu trình bằng cách duyệt cây theo chiều sâu và thăm các đỉnh theo thứ tự gặp lần đầu:

```text
Approx_TSP(G, w) ≡
    T = MST(G, w);              // cây khung nhỏ nhất, ví dụ bằng Prim (tham lam)
    L = Preorder(T, r);         // thứ tự thăm đỉnh khi duyệt cây theo chiều sâu từ gốc r
    H = L + <r>;                // đi theo thứ tự L rồi quay về r
    return H;
End.
```

Về **thời gian**, thuật toán Prim trên đồ thị đầy đủ $n$ đỉnh (dùng mảng khoảng cách) tốn $O(n^2)$, việc duyệt cây theo thứ tự trước tốn $O(n)$, nên tổng thời gian là $O(n^2)$. Đây là thời gian tuyến tính theo kích thước đầu vào, vì đồ thị đầy đủ có khoảng $n^2/2$ cạnh.

Để chứng minh hệ số 2, ta lại đi theo các bước ở mục 4.3. Gọi $H^*$ là chu trình tối ưu. Về **cận dưới**, nếu bỏ một cạnh bất kỳ khỏi $H^*$ thì ta được một đường đi qua mọi đỉnh, và đường đi này là một cây khung. Vì trọng số không âm và $T$ là cây khung nhỏ nhất, $w(T) \le w(H^*)$. Về **chặn nghiệm**, hãy hình dung việc đi vòng quanh cây $T$ theo đúng trình tự duyệt chiều sâu, đi xuống rồi quay lên: mỗi cạnh của cây được đi đúng hai lần, nên hành trình này dài $2w(T)$. Hành trình đó thăm mọi đỉnh nhưng có thể đi qua một đỉnh nhiều lần. Chu trình $H$ chính là hành trình vòng quanh cây, nhưng bỏ qua những đỉnh đã thăm: mỗi khi hành trình sắp quay lại một đỉnh cũ, ta "đi tắt" thẳng tới đỉnh mới tiếp theo. Mỗi lần đi tắt như vậy thay một đoạn đường vòng bằng một cạnh nối thẳng, và theo bất đẳng thức tam giác thì cạnh nối thẳng không dài hơn đoạn vòng. Do đó

$$w(H) \le 2w(T) \le 2w(H^*).$$

Đây là một ví dụ trọn vẹn của lược đồ "nới lỏng – giải – sửa" (mục 4.2): $w(T)$ là cận dưới do bước giải bài toán nới lỏng cung cấp, còn bước sửa (đi vòng rồi đi tắt) làm chi phí tăng nhiều nhất gấp đôi. Ví dụ này cũng cho thấy **thuật toán xấp xỉ có thể dùng thuật toán tham lam (Prim) làm bước con**: tham lam giải tối ưu bài toán nới lỏng, còn phần xấp xỉ nằm ở bước sửa. Bằng cách sửa khéo hơn, ghép thêm một matching hoàn hảo nhỏ nhất trên các đỉnh bậc lẻ của cây thay vì đi mỗi cạnh hai lần, thuật toán Christofides cải tiến hệ số lên $1.5$.

#### 4.5.2. Cái túi 0/1 (Knapsack): thuật toán tham lam với hệ số 1/2

**Bài toán:** có $n$ đồ vật, vật $i$ có khối lượng $w_i$ và giá trị $v_i$; túi chứa được tối đa khối lượng $W$ (giả sử mỗi vật riêng lẻ đều vừa túi, vì vật nào quá nặng thì có thể loại ngay từ đầu). Chọn tập đồ vật có tổng khối lượng $\le W$ và tổng giá trị lớn nhất. Đây là bài toán cực đại, nên hệ số chính xác $r \le 1$ và càng gần 1 càng tốt.

Ở mục 1.5 ta đã biết rằng với **túi liên tục** (được lấy một phần vật), chiến lược tham lam theo tỉ lệ giá trị/khối lượng cho nghiệm tối ưu. Với túi 0/1, mỗi vật chỉ được lấy trọn hoặc bỏ, nên chiến lược này không còn tối ưu. Thuật toán dưới đây vẫn dùng tham lam theo tỉ lệ, nhưng bổ sung một bước so sánh với vật có giá trị lớn nhất để bảo đảm không bao giờ quá tệ:

```text
Approx_Knapsack(w, v, W) ≡
    Sắp các vật theo v[i]/w[i] giảm dần;
    S = ∅;  weight = 0;
    for (i = 1..n)
        if (weight + w[i] ≤ W)
            S = S ∪ {i};  weight = weight + w[i];
        else
            break;                      // gặp vật đầu tiên không vừa: dừng
        endif;
    endfor;
    j = chỉ số vật có giá trị lớn nhất;
    if (V(S) ≥ v[j]) return S;          // lấy phương án tốt hơn trong hai phương án
    else return {j};
End.
```

Về **thời gian**, bước sắp xếp tốn $O(n\log n)$, còn vòng lặp và việc tìm vật có giá trị lớn nhất đều tốn $O(n)$, nên tổng thời gian là $O(n\log n)$.

Câu hỏi tự nhiên là **vì sao phải so với vật có giá trị lớn nhất?** Câu trả lời đến từ một phản ví dụ. Xét hai vật $(w, v) = (1, 2)$ và $(W, W)$. Vật thứ nhất có tỉ lệ giá trị/khối lượng bằng 2, vật thứ hai chỉ bằng 1, nên tham lam theo tỉ lệ lấy vật thứ nhất trước. Sau đó túi còn trống $W - 1$, không đủ chỗ cho vật thứ hai, và thuật toán dừng với giá trị 2. Trong khi đó nghiệm tối ưu là lấy riêng vật thứ hai, được giá trị $W$. Khi $W$ lớn, tỉ số $2/W$ tiến về 0, nghĩa là tham lam thuần túy có thể tệ tùy ý. Nguyên nhân là tham lam theo tỉ lệ bị "lừa" bởi những vật nhỏ có tỉ lệ cao nhưng giá trị thấp, chiếm mất chỗ của một vật lớn có giá trị cao. Bước so sánh với $v_{\max}$ chính là để vá lỗ hổng này.

*[Bổ sung] Ví dụ số.* Cho $W = 10$ và ba vật: $A = (6, 12)$ với tỉ lệ 2, $B = (5, 9)$ và $C = (5, 9)$ cùng tỉ lệ $1{,}8$. Thuật toán lấy $A$ (khối lượng 6), rồi gặp $B$ không vừa ($6 + 5 = 11 > 10$) nên dừng, được $V(S) = 12$. Vật có giá trị lớn nhất cũng chính là $A$ với $v_{\max} = 12$, nên thuật toán trả về giá trị 12. Nghiệm tối ưu là $\{B, C\}$ với giá trị 18. Hệ số chính xác là $12/18 = 2/3$, đúng là không nhỏ hơn $1/2$ như bảo đảm dưới đây.

**Chặn nghiệm.** Ta dùng túi liên tục làm bài toán nới lỏng để có **cận trên** cho nghiệm tối ưu, đúng như dòng Knapsack trong bảng cận ở mục 4.3. Gọi $k$ là vật đầu tiên không vừa túi, tức là vật khiến vòng lặp dừng; khi đó $S = \{1, \dots, k-1\}$. Nghiệm tối ưu của **túi liên tục** trên cùng dữ liệu là lấy trọn các vật $1..k-1$ và một phần vật $k$ cho vừa đầy túi. Vì túi liên tục cho phép mọi lựa chọn của túi 0/1 và còn nhiều hơn, giá trị tối ưu của nó không nhỏ hơn $OPT$. Phần vật $k$ được lấy có giá trị không quá $v_k$, mà $v_k$ lại không quá $v_{\max}$. Ghép lại, ta được chuỗi bất đẳng thức

$$OPT \le V_{\text{liên tục}} \le V(\{1..k-1\}) + v_k \le V(S) + v_{\max} \le 2\max\big(V(S),\ v_{\max}\big).$$

Bất đẳng thức cuối cùng đúng vì tổng hai số không vượt quá hai lần số lớn hơn. Thuật toán trả về đúng phương án có giá trị $\max\big(V(S), v_{\max}\big)$, nên nghiệm trả về có giá trị $\ge \tfrac{1}{2} OPT$, tức là hệ số chính xác $r \ge \tfrac12$. Trực giác của chứng minh là: phần mà tham lam bỏ lỡ so với túi liên tục chỉ là "một mẩu" của một vật, và mẩu đó không thể đáng giá hơn vật quý nhất.

**Tốt hơn nữa:** Knapsack có **FPTAS**, tức là có thể đạt hệ số gần 1 tùy ý với thời gian đa thức (xem bảng ở mục 4.2). Ý tưởng là kết hợp kỹ thuật "làm thô dữ liệu" với quy hoạch động. Quy hoạch động theo giá trị giải chính xác Knapsack, nhưng thời gian của nó phụ thuộc vào độ lớn của các giá trị, nên có thể rất lớn. Nếu làm tròn giá trị các vật về bội số của $\varepsilon v_{\max}/n$ thì các giá trị sau làm tròn chỉ còn là những số nguyên nhỏ, quy hoạch động chạy trong thời gian đa thức, và sai số do làm tròn được kiểm soát chặt. Kết quả là ta được nghiệm có giá trị $\ge (1 - \varepsilon) OPT$ trong thời gian $O(n^3/\varepsilon)$. Đây là minh họa rõ nhất cho "thỏa hiệp có kiểm soát": người dùng tự chọn $\varepsilon$, và trả thời gian tương ứng với độ chính xác mình cần.

---

## Tổng kết

### Bảng so sánh bốn phương pháp

Sau khi đi qua bốn phương pháp theo cùng một khung, ta có thể đặt chúng cạnh nhau để thấy rõ điểm chung và điểm riêng. Bảng dưới đây tổng hợp lại toàn bộ bài theo các hàng tương ứng với các bước của khung trình bày: ý tưởng, chỗ thỏa hiệp, lược đồ, độ phức tạp, cách chứng minh, và bài toán minh họa.

| | **Tham lam** | **Trực tuyến** | **Ngẫu nhiên** | **Xấp xỉ** |
|---|---|---|---|---|
| **Ý tưởng chính** | Chọn tối ưu cục bộ ở mỗi bước, không quay lui | Ra quyết định ngay khi dữ liệu đến, không biết tương lai | Dùng lựa chọn ngẫu nhiên trong các bước | Tìm nghiệm gần tối ưu trong thời gian đa thức |
| **Thỏa hiệp ở đâu** | Có thể mất tối ưu toàn cục | Thiếu thông tin về tương lai | Có thể sai (Monte Carlo) hoặc thời gian ngẫu nhiên (Las Vegas) | Không đạt tối ưu chính xác |
| **Lược đồ** | `BestSelect` – `Acceptable` – `Integrate` trên toàn bộ dữ liệu | `Receive` – `Decide` – `Update` trên từng yêu cầu | Las Vegas: lặp tới khi đúng; Monte Carlo: $k$ lần thử độc lập | Nới lỏng – giải – sửa; hoặc tham lam, tìm kiếm cục bộ |
| **Độ phức tạp điển hình** | $O(n\log n)$ thay vì $O(2^n)$ | Tuyến tính | Đánh giá theo kỳ vọng hoặc "với xác suất cao" | Đa thức; PTAS/FPTAS đổi độ chính xác lấy thời gian |
| **Chứng minh tính đúng** | Bất biến vòng lặp (lời giải đúng); phản chứng, staying ahead, exchange (tính tối ưu) | Bất biến (khả thi); $CR$: cận trên qua trường hợp xấu nhất, cận dưới qua lập luận đối thủ | Las Vegas: đúng như thuật toán tất định, chặn $E[T]$; Monte Carlo: chặn xác suất sai, khuếch đại $\varepsilon^k$ | Bất biến (khả thi); cận của nghiệm tối ưu cho hệ số $\rho$ |
| **Bài toán kinh điển** | Activity Selection | Thuê hay mua | QuickSort ngẫu nhiên | Vertex Cover |
| **Kết quả của bài toán kinh điển** | Tối ưu, $O(n\log n)$ | $CR = 2 - r/B = 1.9$, tốt nhất trong các thuật toán tất định | Luôn đúng, kỳ vọng $\approx 2n\ln n$ phép so sánh | 2-xấp xỉ, $O(\lvert V\rvert + \lvert E\rvert)$, hệ số chặt |
| **Các ví dụ khác** | Dijkstra, Prim/Kruskal, túi liên tục | Thư ký (xác suất $1/e$), thay trang (LRU $k$-cạnh tranh) | Freivalds, Miller–Rabin, cặp điểm gần nhất ($O(n)$ với xác suất cao) | TSP có bất đẳng thức tam giác (2-xấp xỉ), Knapsack (hệ số 1/2, FPTAS) |

Đọc bảng theo hàng "Lược đồ", ta thấy cả bốn phương pháp đều có cấu trúc rất gọn: một vòng lặp đơn giản, không quay lui, không duyệt toàn bộ không gian cấu hình. Chính vì vậy mà hàng "Độ phức tạp điển hình" đều là đa thức, thậm chí tuyến tính. Ngược lại, hàng "Chứng minh tính đúng" lại là nơi các phương pháp khác nhau nhiều nhất. Với tham lam, ta vẫn chứng minh được tính tối ưu, chỉ là phải chứng minh riêng cho từng bài toán. Với ba phương pháp còn lại, khái niệm "tối ưu" được thay bằng một đại lượng định lượng khác: tỉ lệ cạnh tranh so với thuật toán biết trước tương lai, xác suất đúng hoặc kỳ vọng thời gian chạy, và hệ số xấp xỉ so với nghiệm tối ưu. Nói cách khác, độ khó của bài toán không biến mất mà được chuyển từ khâu **tính toán** sang khâu **phân tích**: thuật toán thì đơn giản, nhưng chứng minh nó tốt đến đâu thì đòi hỏi lập luận cẩn thận.

### Thông điệp chính

Thông điệp đầu tiên của bài là **không có thuật toán "hoàn hảo" cho mọi bài toán**. Khi bài toán thuộc lớp NP-khó, hoặc khi dữ liệu không có đầy đủ ngay từ đầu, việc đòi hỏi đồng thời lời giải chính xác, tối ưu và nhanh thường là không thực tế. Người thiết kế thuật toán khi đó phải đặt ra câu hỏi: trong bối cảnh cụ thể này, ta có thể **nhượng bộ điều gì** mà ít ảnh hưởng nhất tới người dùng? Nếu cấu trúc bài toán cho phép, tham lam có thể vẫn cho nghiệm tối ưu. Nếu dữ liệu đến dần, phương pháp trực tuyến là lựa chọn bắt buộc. Nếu chấp nhận được rủi ro nhỏ, ngẫu nhiên hóa giúp thuật toán vừa đơn giản vừa nhanh. Nếu chỉ cần nghiệm đủ tốt, thuật toán xấp xỉ cho thời gian đa thức kèm bảo đảm chất lượng.

Thông điệp thứ hai là **thỏa hiệp phải có kiểm soát**. Điểm phân biệt bốn phương pháp này với một heuristic tùy tiện là mỗi phương pháp đều đi kèm một **thước đo** cho biết ta đã mất bao nhiêu: chứng minh tối ưu với tham lam, tỉ lệ cạnh tranh $CR$ với thuật toán trực tuyến, xác suất và kỳ vọng với thuật toán ngẫu nhiên, hệ số xấp xỉ với thuật toán xấp xỉ. Nhờ có khung trình bày chung, ta thấy cả bốn phương pháp đều trả lời cùng ba câu hỏi: thuật toán làm gì (lược đồ), chạy nhanh đến đâu (độ phức tạp), và kết quả tốt đến đâu (chứng minh). Chỉ có thước đo "tốt" là thay đổi theo từng phương pháp.

Thông điệp thứ ba là **các phương pháp có thể kết hợp với nhau**, và trong thực tế chúng thường được kết hợp. Thuật toán xấp xỉ hay được thiết kế theo kiểu tham lam, như với Vertex Cover và Knapsack, hoặc dùng một thuật toán tham lam làm bước con, như thuật toán Prim trong TSP. Thuật toán trực tuyến có thể dùng ngẫu nhiên hóa để cải thiện tỉ lệ cạnh tranh: trong bài thuê hay mua, chọn ngẫu nhiên thời điểm mua giúp hạ $CR$ từ 1.9 xuống không quá $e/(e-1) \approx 1.58$. Bài toán thư ký vừa là bài toán trực tuyến vừa được phân tích bằng xác suất. Vì vậy, nên xem bốn phương pháp như bốn công cụ có thể phối hợp, chứ không phải bốn lựa chọn loại trừ nhau.

### Một số câu hỏi có thể gặp khi trình bày

Phần này tập hợp các câu hỏi mà nhóm dự kiến có thể được hỏi khi trình bày, kèm gợi ý trả lời và chỉ dẫn tới mục có lập luận đầy đủ.

**Khi nào tham lam cho kết quả tối ưu?** Tham lam cho kết quả tối ưu khi bài toán có đồng thời hai tính chất: tính chất lựa chọn tham lam (một lựa chọn tối ưu cục bộ luôn có thể mở rộng thành một nghiệm tối ưu) và tính chất cấu trúc con tối ưu (sau khi chọn, phần còn lại là một bài toán con cùng dạng mà nghiệm tối ưu của nó kết hợp với lựa chọn vừa rồi cho nghiệm tối ưu của bài toán ban đầu). Về mặt hình thức, các bài toán có cấu trúc matroid hoặc greedoid đều thỏa mãn điều này. Ví dụ đổi tiền ở mục 1.3 cho thấy cùng một chiến lược có thể đúng với hệ mệnh giá này nhưng sai với hệ mệnh giá khác.

**Vì sao trong bài thuê hay mua lại xét trường hợp người chơi dừng ngay sau khi mua?** Nếu người chơi chơi ít hơn $t$ lần, thuật toán chỉ thuê và tốn đúng bằng chi phí tối ưu, nên tỉ lệ bằng 1. Nếu chơi từ $t$ lần trở lên, chi phí của thuật toán là cố định, còn chi phí tối ưu không giảm khi số lần chơi tăng. Tỉ lệ giữa hai chi phí vì thế lớn nhất khi chi phí tối ưu nhỏ nhất, tức là khi người chơi dừng ngay sau lần mua (mục 2.4).

**Chiến lược mua ở lần thứ 10 có phải là tốt nhất không?** Có, nếu chỉ xét các thuật toán tất định. Lập luận đối thủ ở mục 2.4 chứng minh rằng mọi thuật toán tất định đều có $CR \ge 2 - r/B$, và chiến lược mua ở lần thứ $B/r$ đạt đúng giá trị này. Nếu cho phép thuật toán dùng yếu tố ngẫu nhiên thì có thể làm tốt hơn, với tỉ lệ cạnh tranh kỳ vọng xấp xỉ 1.58.

**Trong bài thư ký, tại sao lại chọn pha thử gồm $n/e$ người?** Xác suất chọn được người tốt nhất khi pha thử gồm $t$ người xấp xỉ bằng $P(t) \approx \frac{t}{n}\ln\frac{n}{t}$. Đặt $x = t/n$ và lấy đạo hàm của $-x\ln x$, ta được giá trị cực đại tại $x = 1/e$, tức là $t = n/e$, và xác suất tương ứng là $1/e \approx 37\%$ (mục 2.5.1).

**Monte Carlo khác Las Vegas thế nào?** Thuật toán Monte Carlo có thời gian chạy cố định nhưng kết quả có thể sai với một xác suất nhỏ, và xác suất này giảm theo hàm mũ khi lặp lại nhiều lần. Thuật toán Las Vegas thì ngược lại: kết quả luôn đúng, nhưng thời gian chạy là một đại lượng ngẫu nhiên, được đánh giá qua kỳ vọng.

**"Kỳ vọng $O(n\log n)$" của QuickSort ngẫu nhiên khác "trung bình $O(n\log n)$" của QuickSort tất định thế nào?** Với QuickSort tất định, "trung bình" được lấy theo phân bố của dữ liệu vào: thuật toán chỉ nhanh khi dữ liệu ngẫu nhiên, và vẫn có những dữ liệu cố định, như dãy đã sắp, làm nó chạy $O(n^2)$. Với QuickSort ngẫu nhiên, "kỳ vọng" được lấy theo các lựa chọn chốt ngẫu nhiên của chính thuật toán, nên bảo đảm $O(n\log n)$ đúng với **mọi** dữ liệu vào, kể cả dãy đã sắp (mục 3.1 và 3.4).

**Vì sao thuật toán Freivalds sai với xác suất không quá 1/2 ở mỗi lần thử?** Khi $AB \ne C$, ma trận hiệu $D = AB - C$ có ít nhất một phần tử $d_{ij} \ne 0$. Nếu cố định mọi thành phần $r_l$ với $l \ne j$, thì trong hai giá trị có thể của $r_j \in \{0, 1\}$ chỉ có nhiều nhất một giá trị làm dòng $i$ của $Dr$ bằng 0. Vì vậy xác suất thuật toán không phát hiện được sai khác là không quá $1/2$ (mục 3.3).

**Không biết nghiệm tối ưu thì làm sao biết thuật toán xấp xỉ tốt đến đâu?** Ta không so sánh trực tiếp với nghiệm tối ưu, mà so sánh với một cận của nó: cận dưới với bài toán cực tiểu, cận trên với bài toán cực đại. Cận này phải dễ tính hoặc dễ lập luận, chẳng hạn kích thước một matching trong Vertex Cover, hay trọng số cây khung nhỏ nhất trong TSP (mục 4.3 và 4.4).

**Vì sao thuật toán Vertex Cover lấy cả hai đầu mút của cạnh?** Để phủ cạnh $(u, v)$, nghiệm tối ưu chắc chắn chứa ít nhất một trong hai đỉnh $u, v$, nhưng ta không biết là đỉnh nào. Lấy cả hai thì chắc chắn trúng ít nhất một đỉnh của nghiệm tối ưu, và số đỉnh thừa ra không quá bằng số đỉnh trúng. Đó là lý do nghiệm tìm được không lớn hơn hai lần nghiệm tối ưu (mục 4.4).
