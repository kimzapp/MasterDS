# Bài 4 (phần 2): Các phương pháp có sự thỏa hiệp

> **Compromise Principle Based Methods**
> Môn: Toán rời rạc và Thuật toán (Discrete Mathematics and Algorithms)
> Tài liệu gốc: slide bài giảng của giảng viên Nguyễn Thị Hồng Minh (54 slide)
>
> Ghi chú: số slide tương ứng được ghi ở đầu mỗi mục, ví dụ *(Slide 4–6)*, để tiện đối chiếu khi trình bày. Những phần **không có trong slide** mà tôi thêm vào để giải thích rõ hơn đều được đánh dấu **[Bổ sung]**.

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

Ở phần 1 của bài, các phương pháp thiết kế thuật toán đều nhắm tới **lời giải chính xác và tối ưu**: vét cạn/thử sai, quay lui, nhánh cận, chia để trị, quy hoạch động… Các phương pháp này có điểm yếu chung:

- **Chi phí thời gian lớn.** Khi phải duyệt toàn bộ không gian cấu hình, độ phức tạp thường là $O(2^n)$ hoặc $O(n!)$. Nhánh cận giúp cắt bớt nhánh nhưng **không đảm bảo** chạy nhanh trong trường hợp xấu nhất.
- **Gặp bài toán NP-đầy đủ (NPC) và NP-khó (NP-hard).** Theo slide 35:
  - Chưa ai tìm được thuật toán thời gian đa thức cho **bất kỳ** bài toán NPC nào, dù đã biết rất nhiều bài toán thuộc lớp này.
  - Cũng chưa ai chứng minh được rằng thuật toán như vậy **không tồn tại**.
  - Phần lớn các nhà khoa học tính toán tin rằng NPC là *intractable* (bất khả trị), tức $P \neq NP$.
- **Giả định không sát với thực tế.** Các phương pháp chính xác giả định rằng:
  - toàn bộ dữ liệu vào đã có sẵn từ đầu, trong khi thực tế dữ liệu có thể **đến dần** (luồng dữ liệu, yêu cầu của người dùng, truy xuất bộ nhớ…);
  - dữ liệu vào là chính xác, trong khi thực tế dữ liệu có thể có sai số;
  - người dùng cần nghiệm tối ưu tuyệt đối, trong khi nhiều khi **một lời giải đủ tốt là đủ**.

### Ý tưởng "thỏa hiệp"

Khi không thể có cùng lúc **lời giải chính xác**, **tối ưu** và **thời gian chạy nhanh**, ta chấp nhận **nhượng bộ một tiêu chí** để đổi lấy hiệu quả ở tiêu chí khác. Slide 36 liệt kê các kỹ thuật đối phó với bài toán NPC theo tinh thần này:

| Kỹ thuật | Ý tưởng |
|---|---|
| **Xấp xỉ** | Không tìm nghiệm tối ưu mà tìm lời giải gần với tối ưu nhất có thể. |
| **Ngẫu nhiên** | Dùng phép chọn ngẫu nhiên để thuật toán chạy nhanh hơn, chấp nhận thất bại với xác suất nhỏ. |
| **Hạn chế** | Hạn chế cấu trúc dữ liệu đầu vào để thuật toán chạy nhanh hơn. |
| **Tham số hóa** | Thuật toán chạy nhanh hơn nếu một số tham số của input được cố định. |
| **Heuristic** | Dựa trên kinh nghiệm, cho kết quả chấp nhận được trong nhiều trường hợp nhưng có thể không chứng minh được cả tính nhanh lẫn tính chính xác. |

### Bốn phương pháp được trình bày

Bài này đi vào 4 phương pháp. Mỗi phương pháp **nhượng bộ** một điều khác nhau:

| Phương pháp | Nhượng bộ điều gì | Đổi lại được gì | Thước đo đánh giá |
|---|---|---|---|
| **Tham lam** | Có thể mất tính tối ưu toàn cục (chọn tối ưu cục bộ, không quay lại) | Rất nhanh, thường $O(n\log n)$ thay vì $O(2^n)$ | Chứng minh tính đúng và tính tối ưu |
| **Trực tuyến** | Không biết trước dữ liệu tương lai | Ra quyết định ngay khi dữ liệu đến, xử lý tuyến tính | Tỉ lệ cạnh tranh (competitive ratio) |
| **Ngẫu nhiên** | Tính tất định: kết quả có thể sai với xác suất nhỏ, hoặc thời gian chạy là ngẫu nhiên | Thời gian trung bình tốt, thuật toán đơn giản | Xác suất đúng, kỳ vọng thời gian chạy |
| **Xấp xỉ** | Nghiệm không tối ưu chính xác | Thời gian đa thức cho bài toán NP-khó | Sai số tương đối, hệ số chính xác |

Để dễ so sánh, **mỗi phương pháp được trình bày theo cùng một khung**, lấy khung của phương pháp tham lam làm mẫu:

1. **Ý tưởng phương pháp:** nhượng bộ điều gì, và vì sao.
2. **Lược đồ và độ phức tạp:** khung thuật toán tổng quát và cách đánh giá chi phí.
3. **Chứng minh tính đúng:** lời giải có hợp lệ không, và "tốt" đến mức nào so với tối ưu.
4. **Bài toán kinh điển:** một bài toán tiêu biểu được giải đầy đủ theo các bước trên.
5. **Các bài toán khác:** những bài toán còn lại trong slide.

*[Bổ sung: trong slide, chỉ phương pháp tham lam có đủ khung này. Với ba phương pháp còn lại, phần lược đồ, chứng minh và bài toán kinh điển phần lớn do tôi bổ sung, và đều được đánh dấu **[Bổ sung]**.]*

---

## 1. Phương pháp tham lam (Greedy)

*(Slide 3–21)*

### 1.1. Ý tưởng phương pháp

*(Slide 4–6)*

**Ý tưởng:** xây dựng lời giải từng bước. Ở mỗi giai đoạn, chấp nhận lựa chọn **"có vẻ" tốt nhất** tại thời điểm đó (tối ưu cục bộ), với hy vọng chuỗi các lựa chọn cục bộ này dẫn tới **lời giải tối ưu toàn cục**.

$$\text{Lựa chọn tối ưu cục bộ} \;\Longrightarrow\; \text{Lời giải tối ưu toàn cục (hy vọng)}$$

**Ví dụ mở đầu – Bài toán đổi tiền:** đổi 78 nghìn đồng bằng các tờ mệnh giá 50, 10, 5, 1 nghìn sao cho **số tờ ít nhất**.

Chiến lược tham lam:
1. Sắp các mệnh giá theo thứ tự giảm dần.
2. Với mỗi mệnh giá, lấy tối đa số tờ có thể.

$$78 = 1 \times 50 + 2 \times 10 + 1 \times 5 + 3 \times 1 \quad\Rightarrow\quad 7 \text{ tờ}$$

**Hai tính chất giúp chiến lược tham lam hiệu quả:**

1. **Tính chất lựa chọn tham lam (greedy-choice property):** có thể đạt được giải pháp tối ưu toàn cục bằng cách thực hiện các lựa chọn tối ưu cục bộ.
2. **Tính chất cấu trúc con tối ưu (optimal substructure):** giải pháp tối ưu của bài toán chứa trong nó các giải pháp tối ưu của các bài toán con.

**Ba yêu cầu với lựa chọn ở mỗi bước:**

| Yêu cầu | Ý nghĩa |
|---|---|
| **Khả thi (Feasible)** | Thỏa mãn các ràng buộc của bài toán. |
| **Tối ưu cục bộ (Locally optimal)** | Là lựa chọn tốt nhất trong các lựa chọn khả thi. |
| **Không thể thay đổi (Irrevocable)** | Đã chọn thì không thay đổi ở các bước sau, tức là **không quay lui**. |

> Tính "không thể thay đổi" là điểm khác biệt cốt lõi so với quay lui/nhánh cận, và cũng là chỗ thể hiện **sự thỏa hiệp**: ta bỏ qua việc xem xét lại để đổi lấy tốc độ.

### 1.2. Lược đồ và độ phức tạp

*(Slide 7–9)*

#### Lược đồ

**Thành phần của một thuật toán tham lam:**

- **Input:** $A$, tập các đối tượng.
- **Output:** $S = \{x_1, x_2, \dots, x_n\}$ với $x_i \in A$, sao cho $f(S)$ đạt giá trị tối ưu.
- **Các hàm chức năng:**
  - `BestSelect(A)`: hàm lựa chọn, xác định đối tượng tốt nhất ở mỗi giai đoạn.
  - `Acceptable(S, x)`: hàm kiểm tra tính khả thi, cho biết đối tượng vừa chọn có được đưa vào nghiệm hay không.
  - `Integrate(S, x)`: đưa lựa chọn được chấp nhận vào nghiệm.
  - `Is_solution(S)`: kiểm tra lời giải đã được xây dựng xong chưa.

**Lược đồ tổng quát:**

```text
Greedy(A) ≡                       // Tìm lời giải tối ưu trên bộ dữ liệu A
    S = ∅;
    while (A ≠ ∅ and !Is_solution(S))
        x = BestSelect(A);
        A = A \ {x};
        if (Acceptable(S, x))
            Integrate(S, x);
    endw;
    return S;
End.
```

#### Độ phức tạp

*(Slide 9)*

Thuật toán tham lam thường có **hai giai đoạn**:

| Giai đoạn | Công việc | Chi phí điển hình |
|---|---|---|
| Xử lý dữ liệu (tạo tập $A$) | Sắp xếp | $O(n\log n)$, với $n = \lvert A \rvert$ |
| | Tính toán, cắt tỉa | $O(n)$ |
| Sinh nghiệm tối ưu | Duyệt và chọn | $O(n)$ |

- Độ phức tạp tổng thể **thường do giai đoạn xử lý dữ liệu quyết định**; nếu có sắp xếp thì là $O(n\log n)$.
- So với sinh cấu hình nghiệm bằng thử sai, tốn $O(2^n)$, thì đây là một cải thiện rất lớn.

### 1.3. Chứng minh tính đúng

*(Slide 10–12)*

**Câu hỏi:** chiến lược tham lam có luôn cho kết quả tối ưu không?
**Trả lời:** *"Có thể là không, đối với một số bài toán!"*

**Phản ví dụ:** đổi 55 với các mệnh giá 10, 6, 1.

| Cách đổi | Phân tích | Số tờ |
|---|---|---|
| Tham lam | $55 = 5 \times 10 + 5 \times 1$ | **10** |
| Không tham | $55 = 4 \times 10 + 2 \times 6 + 3 \times 1$ | 9 |
| Không tham (tối ưu) | $55 = 3 \times 10 + 4 \times 6 + 1 \times 1$ | **8** |

Bài toán đổi tiền với các mệnh giá 50/10/5/1 (hệ tiền "chuẩn") thì tham lam cho kết quả tối ưu, còn với 10/6/1 thì không. **Tính đúng của thuật toán tham lam phụ thuộc vào cấu trúc bài toán và dữ liệu.**

**Hai khía cạnh của "tính đúng":**

- **Tính đúng của lời giải:** lời giải thỏa mãn các ràng buộc và yêu cầu của bài toán.
- **Tính tối ưu của lời giải:** đây là lời giải tốt nhất trong các lời giải có thể.

**Nhận định:**

- Với cách tổ chức dữ liệu tốt, thuật toán tham lam cho lời giải **đúng và tối ưu**.
- Với dữ liệu đặc biệt (không điển hình), thuật toán có thể không cho lời giải tối ưu, nhưng lời giải vẫn là một **"lời giải tốt"**, nghĩa là vẫn có những lời giải kém hơn nó. (Lưu ý: "tốt nhất" mới đồng nghĩa với "tối ưu".)

**Các kỹ thuật chứng minh:**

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

#### Phát biểu bài toán

Có $n$ hoạt động cùng dùng **một** tài nguyên. Hoạt động thứ $i$ diễn ra từ thời điểm $s_i$ tới $f_i$ (với $s_i < f_i$) và độc chiếm tài nguyên trong khoảng thời gian đó. **Tìm dãy gồm nhiều hoạt động nhất có thể thực hiện được** (các hoạt động đôi một không chồng lấn).

**Dữ liệu ví dụ:**

| $i$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| $s_i$ | 1 | 2 | 4 | 1 | 5 | 8 | 9 | 11 | 13 |
| $f_i$ | 3 | 5 | 7 | 8 | 9 | 10 | 11 | 14 | 16 |

**Mô hình hóa:**

- **Input:** $A = \{a_i \mid a_i = (a_i.s,\ a_i.f),\ a_i.s < a_i.f,\ i = 1..n\}$
- **Output:** $S = \langle a'_1, a'_2, \dots, a'_m \rangle \subseteq A$ sao cho $a'_i.s \ge a'_{i-1}.f$ với mọi $i = 2..m$, và $m$ đạt giá trị lớn nhất.

#### Chiến lược tham lam

- **Trực giác:** chọn hoạt động **kết thúc sớm nhất** thì còn nhiều thời gian nhất cho các hoạt động phía sau.
- Sắp xếp các hoạt động theo thứ tự **tăng dần của thời gian kết thúc**.
- Bắt đầu với $a_1$. Ở bước $i$, khi đã có $\langle a'_1, \dots, a'_{i-1}\rangle$, chọn hoạt động $a'_i$ **có thể tiếp nối** sau hoạt động cuối ($a'_i.s \ge a'_{i-1}.f$) và **có thời gian kết thúc sớm nhất** trong số các hoạt động còn lại.

#### Thuật toán

```text
Activity_Selector(A) ≡
    Sort(A);            // Sắp A = {a1, a2, ..., an} sao cho ai.f ≤ ai+1.f với mọi i
    S = <a1>;           // Dãy có thứ tự các hoạt động được chọn
    i = 1;              // Chỉ số hoạt động được chọn gần nhất
    for (j = 2..n)
        if (aj.s >= ai.f)
            S = S ∪ <aj>;   // Ghép aj vào sau dãy S
            i = j;
        endif;
    endfor;
    return S;
End.
```

#### Chạy tay trên ví dụ

Dữ liệu trong bảng đã được sắp theo $f$ tăng dần.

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

**Kết quả:** $S = \langle a_1, a_3, a_6, a_8 \rangle$, gồm **4 hoạt động**.

```text
Thời gian:  1  2  3  4  5  6  7  8  9 10 11 12 13 14
a1          [=====]
a3                   [========]
a6                               [=====]
a8                                        [========]
```

#### Độ phức tạp

*(Slide 17)*

- Sắp xếp `Sort(A)`: $O(n\log n)$.
- Vòng lặp duyệt để chọn hoạt động: $O(n)$.
- **Tổng cộng: $O(n\log n)$.**

#### Chứng minh tính đúng của lời giải (bất biến vòng lặp)

*(Slide 18–19)*

**Định nghĩa:** dãy con hoạt động $S = \langle a_{k_1}, a_{k_2}, \dots, a_{k_m} \rangle$ là **dãy triển vọng (promising)** nếu nó thỏa mãn yêu cầu chọn hoạt động của bài toán (các hoạt động nối tiếp nhau, không chồng lấn), tức là một đoạn con của lời giải cần tìm.

**Bất biến vòng lặp:** sau khi xét các hoạt động từ $a_1$ tới $a_i$, thì $S = \langle a_{k_1}, \dots, a_{k_m} \rangle$ với $a_{k_m} = a_i$ là dãy triển vọng.

- **Khởi tạo:** $S = \langle a_1 \rangle$ là dãy triển vọng có một phần tử.
- **Duy trì:** giả sử sau lần lặp thứ $i$ ta có dãy triển vọng $S$. Ở lần lặp $i+1$ có hai trường hợp:
  - $a_{i+1}$ **không** được đưa vào $S$: $S$ giữ nguyên nên vẫn là dãy triển vọng.
  - $a_{i+1}$ **được** đưa vào: ta có $S' = \langle a_{k_1}, \dots, a_{k_m}, a_{i+1} \rangle$. Vì dãy $A$ đã sắp và điều kiện chấp nhận $a_{i+1}.s \ge a_{k_m}.f$ được thỏa, $S'$ vẫn là dãy triển vọng.
- **Kết thúc:** vòng lặp dừng sau $n-1$ lần, cho dãy triển vọng khi đã xét hết $a_1$ tới $a_n$. Đây chính là một dãy hoạt động thỏa mãn điều kiện bài toán.

$\Rightarrow$ **Tính đúng của lời giải được chứng minh.**

#### Chứng minh tính tối ưu (phản chứng)

*(Slide 20)*

- Gọi lời giải của thuật toán là $S = \langle a'_1, a'_2, \dots, a'_k \rangle$ (với $a'_1 = a_1$).
- **Giả sử** có lời giải $S_1 = \langle a''_1, a''_2, \dots, a''_m \rangle$ tốt hơn, tức là $m > k$. Ta tìm điều vô lý.

**Nhận xét (chứng minh bằng quy nạp):** $a'_i.f \le a''_i.f$ với mọi $i \le k$. Lời giải tham lam luôn kết thúc **không muộn hơn** ("staying ahead").

- **Cơ sở:** $a'_1 = a_1$ có thời gian kết thúc sớm nhất trong mọi hoạt động, nên $a'_1.f \le a''_1.f$.
- **Bước quy nạp:** giả sử $a'_{r-1}.f \le a''_{r-1}.f$. Khi đó $a''_r.s \ge a''_{r-1}.f \ge a'_{r-1}.f$, nên $a''_r$ là một ứng viên hợp lệ để đặt sau $a'_{r-1}$. Thuật toán chọn hoạt động hợp lệ **kết thúc sớm nhất**, do đó $a'_r.f \le a''_r.f$. Nếu ngược lại $a'_r.f > a''_r.f$ thì thuật toán đã chọn $a''_r$ vào vị trí $r$.

**Suy ra điều vô lý:** nếu $m > k$ thì $a'_k.f \le a''_k.f$ và tồn tại $a''_{k+1}$ với

$$a''_{k+1}.s \ge a''_k.f \ge a'_k.f,$$

tức là vẫn có thể ghép thêm $a''_{k+1}$ vào sau $S$. Điều này **vô lý** vì thuật toán chỉ dừng khi không còn hoạt động nào ghép được. Vậy $S$ là tối ưu. $\blacksquare$

### 1.5. Một số bài toán khác giải bằng tham lam

*(Slide 21)*

| Bài toán | Chiến lược tham lam |
|---|---|
| **Optimal tape storage** (lưu trữ trên băng từ) | Sắp các tệp theo độ dài tăng dần để giảm thời gian truy xuất trung bình |
| **Continuous (fractional) knapsack** (cái túi liên tục) | Chọn vật theo tỉ lệ giá trị/khối lượng giảm dần, vật cuối có thể lấy một phần |
| **Union-find** | Hợp theo hạng/kích thước (gắn cây nhỏ vào cây lớn) |
| **Shortest path (Dijkstra)** | Mỗi bước chọn đỉnh chưa xét có khoảng cách tạm thời nhỏ nhất |
| **Minimum spanning tree (Prim, Kruskal)** | Prim: thêm cạnh nhỏ nhất nối cây với đỉnh mới. Kruskal: thêm cạnh nhỏ nhất không tạo chu trình |

*[Bổ sung: cột "Chiến lược tham lam" do tôi tóm tắt thêm, slide chỉ liệt kê tên bài toán.]*

---

## 2. Phương pháp trực tuyến (Online)

*(Slide 22–33)*

### 2.1. Ý tưởng phương pháp

*(Slide 23)*

| | Thuật toán ngoại tuyến (offline) | Thuật toán trực tuyến (online) |
|---|---|---|
| **Dữ liệu vào** | Nhập **toàn bộ một lần** trước khi thuật toán chạy | **Không** có toàn bộ trước khi chạy, do giới hạn bộ nhớ hoặc do bản chất dữ liệu (đến dần theo thời gian) |
| **Quyết định** | Dựa trên toàn bộ thông tin | Tại mỗi bước **phải đưa ra phương án** mà không biết dữ liệu tiếp theo |

**Ý tưởng:** dữ liệu vào là một dãy yêu cầu $\sigma = \langle \sigma_1, \sigma_2, \dots \rangle$ đến **lần lượt**. Khi yêu cầu $\sigma_t$ đến, thuật toán phải quyết định $x_t$ **ngay**, chỉ dựa vào những gì đã biết ($\sigma_1, \dots, \sigma_t$). Thuật toán không biết các yêu cầu tiếp theo, và thường không biết cả tổng số yêu cầu.

Để ra quyết định khi không biết tương lai, thuật toán online thường:
- **dự đoán quy luật phân bố** của dữ liệu, hoặc
- **xử lý theo trường hợp xấu nhất.**

**[Bổ sung] Ba đặc trưng của một quyết định online**, đặt cạnh ba yêu cầu với lựa chọn tham lam ở mục 1.1:

| Đặc trưng | Ý nghĩa |
|---|---|
| **Khả thi** | Quyết định phải đáp ứng được yêu cầu vừa đến (ví dụ: trang được yêu cầu phải có mặt trong cache). |
| **Chỉ dựa vào quá khứ** | $x_t$ chỉ phụ thuộc $\sigma_1, \dots, \sigma_t$, không được "nhìn trước" $\sigma_{t+1}, \sigma_{t+2}, \dots$ |
| **Không thể thay đổi** | Đã mua giày, đã từ chối ứng viên, đã xóa trang khỏi cache thì không rút lại được. |

> **[Bổ sung]** Tham lam và online đều **không quay lui**, nhưng khác nhau ở lượng thông tin: thuật toán tham lam có toàn bộ dữ liệu trong tay (dù chỉ dùng thông tin cục bộ để chọn), còn thuật toán online **buộc phải** quyết định khi thiếu thông tin. **Sự thỏa hiệp:** chấp nhận chi phí cao hơn lời giải tối ưu (lời giải tính được khi đã biết toàn bộ dữ liệu) để phản hồi được ngay khi dữ liệu đến.

### 2.2. Lược đồ và độ phức tạp

*(Slide 24; phần lược đồ là [Bổ sung])*

#### Lược đồ

**Thành phần của một thuật toán online:**

- **Input:** dãy yêu cầu $\sigma = \langle \sigma_1, \sigma_2, \dots, \sigma_n \rangle$ đến lần lượt; $n$ không biết trước.
- **Output:** dãy quyết định $\langle x_1, x_2, \dots, x_n \rangle$ với tổng chi phí $ALG(\sigma) = \sum_t cost(x_t)$ càng nhỏ càng tốt (hoặc tổng lợi ích càng lớn càng tốt).
- **Các hàm chức năng:**
  - `Receive()`: nhận yêu cầu tiếp theo.
  - `Decide(S, σt)`: quy tắc ra quyết định, chỉ dùng trạng thái hiện tại $S$ (bản tóm tắt quá khứ) và yêu cầu $\sigma_t$.
  - `Cost(S, x, σt)`: chi phí của quyết định $x$.
  - `Update(S, x, σt)`: cập nhật trạng thái sau khi thực hiện quyết định.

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

So với lược đồ tham lam ở mục 1.2: `BestSelect(A)` chọn trên **toàn bộ** tập $A$ có sẵn từ đầu, còn `Decide(S, σt)` chỉ chọn được dựa trên **phần dữ liệu đã đến**.

#### Độ phức tạp

*(Slide 24)*

- Mỗi yêu cầu được xử lý đúng một lần, lần lượt và liên tiếp, nên thời gian là $O(n \cdot T_{Decide})$, với $T_{Decide}$ là chi phí một lần ra quyết định.
- Quy tắc `Decide` thường rất đơn giản ($O(1)$ hoặc $O(\log k)$), nên độ phức tạp **tuyến tính theo kích thước dữ liệu vào**.

| Bài toán | Quy tắc `Decide` | Chi phí mỗi bước | Tổng |
|---|---|---|---|
| Thuê hay mua | So sánh số lần đã chơi với ngưỡng | $O(1)$ | $O(n)$ |
| Thư ký | So sánh ứng viên với người tốt nhất của pha thử | $O(1)$ | $O(n)$ |
| Thay trang LRU (bảng băm + danh sách liên kết kép) | Đưa trang vừa dùng lên đầu danh sách; khi miss và cache đầy thì xóa trang ở cuối | $O(1)$ | $O(n)$ |

*[Bổ sung: bảng chi phí do tôi tổng hợp.]*

Vì thời gian chạy hầu như luôn tuyến tính, với thuật toán online **câu hỏi chính không phải là chạy nhanh hay chậm, mà là quyết định tốt hay dở**. Đó là nội dung của mục 2.3.

### 2.3. Chứng minh tính đúng

*(Slide 24, 26)*

Cũng như với tham lam, có hai khía cạnh:

- **Tính đúng của lời giải (tính khả thi):** mọi quyết định đều thỏa ràng buộc của bài toán. *[Bổ sung]* Chứng minh bằng **bất biến vòng lặp** như với thuật toán thông thường, ví dụ: "sau mỗi yêu cầu, cache chứa không quá $k$ trang và chứa trang vừa được yêu cầu".
- **Chất lượng của lời giải (thay cho tính tối ưu):**
  - Thuật toán **không** cho ra một kết quả chính xác duy nhất, vì kết quả phụ thuộc vào tương lai mà thuật toán không biết.
  - Mục tiêu là **giảm thiểu các lỗi chiến lược** (minimizes strategic errors).
  - Ta quan tâm tới **đánh giá hiệu năng** (performance evaluation): kết quả chấp nhận được tốt nhất trong điều kiện thời gian và không gian cho phép.

#### Phân tích cạnh tranh (competitive analysis)

So sánh kết quả của thuật toán online với lời giải tối ưu của thuật toán offline (một thuật toán "biết trước tương lai"), ký hiệu $OPT$:

$$CR = \frac{\text{Online Algorithm Solution}}{\text{Optimal Solution}}$$

Với bài toán cực tiểu chi phí thì $CR \ge 1$. $CR$ càng gần 1 thì thuật toán online càng tốt.

> **[Bổ sung] Định nghĩa chặt chẽ.** Thuật toán $ALG$ là **$c$-cạnh tranh** ($c$-competitive) nếu tồn tại hằng số $\alpha$ sao cho với **mọi** dãy yêu cầu $\sigma$:
>
> $$ALG(\sigma) \le c \cdot OPT(\sigma) + \alpha.$$
>
> Tỉ lệ cạnh tranh của $ALG$ là giá trị $c$ nhỏ nhất thỏa mãn điều này. Chữ "mọi" là điểm mấu chốt: $CR$ là bảo đảm cho **trường hợp xấu nhất**. Có thể hình dung một **đối thủ** (adversary) biết rõ thuật toán và cố tình tạo ra dãy yêu cầu tệ nhất cho nó.

**[Bổ sung] Phản ví dụ: vì sao cần phân tích cạnh tranh?** Với bài toán thuê hay mua (mục 2.4), hai chiến lược "hiển nhiên" đều có thể rất tệ:

| Chiến lược | Dữ liệu xấu nhất | Chi phí thuật toán | Chi phí tối ưu | Tỉ lệ |
|---|---|---|---|---|
| Mua ngay lần đầu | Chỉ chơi 1 lần | 500 | 50 | 10 |
| Luôn thuê | Chơi $N$ lần, $N$ lớn | $50N$ | 500 | $N/10 \to \infty$ |

Mỗi chiến lược tốt với **một** kiểu tương lai và tệ với kiểu còn lại. Phân tích cạnh tranh giúp tìm chiến lược **cân bằng**, không quá tệ với bất kỳ tương lai nào.

**[Bổ sung] Các kỹ thuật chứng minh:**

| Kỹ thuật | Dùng để chứng minh |
|---|---|
| **Bất biến vòng lặp** | Tính khả thi của các quyết định |
| **Phân tích trường hợp xấu nhất** | Cận trên $ALG \le c \cdot OPT$: tìm dãy yêu cầu làm tỉ lệ lớn nhất rồi chặn nó (bài thuê hay mua) |
| **Chia pha** (phase partitioning) | Chia dãy yêu cầu thành các pha; trong mỗi pha $ALG$ tốn không quá $c$, còn $OPT$ tốn ít nhất 1 (LRU với cache $k$ trang là $k$-cạnh tranh) |
| **Hàm thế** (potential function) | Phân tích khấu trừ: chứng minh $ALG_t + \Delta\Phi_t \le c \cdot OPT_t$ ở từng bước, cộng lại được $ALG \le c \cdot OPT + \alpha$ (danh sách move-to-front) |
| **Lập luận đối thủ** (adversary argument) | Cận dưới: **mọi** thuật toán online tất định đều có $CR \ge c$; từ đó chứng minh một thuật toán là tốt nhất có thể |
| **Phân tích xác suất** | Thuật toán online có dùng yếu tố ngẫu nhiên (bài thư ký, mục 2.5.1) |

### 2.4. Bài toán kinh điển: Thuê hay mua (Buy vs. Rent / Ski Rental)

*(Slide 25–27)*

#### Phát biểu

Giá **mua** giày trượt tuyết là **500 USD**, giá **thuê** là **50 USD/lần**. Nên thuê hay mua?

- Câu trả lời phụ thuộc vào **số lần sẽ đi chơi**, nhưng con số này **không biết trước**.
- Tại mỗi lần chơi:
  - nếu trước đó đã mua giày thì thuật toán coi như kết thúc;
  - nếu chưa mua, phải quyết định **thuê hay mua** dựa trên dữ kiện là số lần đã chơi.

#### Mô hình hóa

- Đây là bài toán tối ưu với input đến lần lượt, nên giải bằng thuật toán online.
  - **Input:** giá thuê, giá mua.
  - **Output:** $t$, thời điểm mua đạt hiệu quả cao nhất. Chiến lược là thuê ở $t-1$ lần đầu và mua ở lần thứ $t$.
- **Quan điểm xử lý:** phân tích cạnh tranh. Xác định $CR$ theo $t$, rồi tìm $t$ để $CR$ nhỏ nhất.

*[Bổ sung]* Ký hiệu tổng quát: $B$ là giá mua, $r$ là giá thuê một lần ($B = 500$, $r = 50$), $N$ là số lần chơi thực tế (thuật toán không biết $N$). Chi phí tối ưu offline, khi biết trước $N$, là $OPT(N) = \min(rN,\ B)$: chơi ít thì thuê hết, chơi nhiều thì mua ngay từ đầu.

#### Thuật toán

*[Bổ sung: viết lại chiến lược của slide theo lược đồ online ở mục 2.2.]*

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

*[Bổ sung]* So sánh chiến lược "mua ở lần thứ 10" với hai chiến lược hiển nhiên, theo số lần chơi thực tế $N$:

| $N$ | Mua ở lần 10 | Mua ngay lần 1 | Luôn thuê | Tối ưu $\min(50N, 500)$ |
|---|---|---|---|---|
| 1 | 50 | 500 | 50 | 50 |
| 5 | 250 | 500 | 250 | 250 |
| 9 | 450 | 500 | 450 | 450 |
| 10 | 950 | 500 | 500 | 500 |
| 20 | 950 | 500 | 1000 | 500 |
| 100 | 950 | 500 | 5000 | 500 |
| **Tỉ lệ xấu nhất** | **1.9** | 10 | không bị chặn | 1 |

Chiến lược "mua ở lần 10" không phải lúc nào cũng rẻ nhất, nhưng **không bao giờ tốn quá 1.9 lần** chi phí tối ưu.

#### Độ phức tạp

Mỗi lần chơi chỉ tăng một bộ đếm và so sánh với ngưỡng: $O(1)$ mỗi bước, $O(N)$ tổng cộng, bộ nhớ $O(1)$.

#### Chứng minh tính đúng của lời giải

Lần chơi nào cũng có giày: với $k < t$ thì thuê; tại $k = t$ thì mua và dùng giày đã mua cho mọi lần sau. Vậy dãy quyết định luôn khả thi.

#### Chứng minh tỉ lệ cạnh tranh (cận trên)

*(Slide 27)*

Xét **trường hợp xấu nhất**: người chơi dừng hẳn ngay sau lần mua giày, tức là tổng số lần chơi đúng bằng $t$.

*[Bổ sung] Vì sao đây là trường hợp xấu nhất?*
- Nếu $N < t$: thuật toán chỉ thuê, tốn $rN$; vì $rN < rt = B$ nên $OPT = rN$, tỉ lệ bằng 1.
- Nếu $N \ge t$: chi phí thuật toán cố định bằng $r(t-1) + B$, còn $OPT = \min(rN, B)$ không giảm theo $N$. Tỉ lệ lớn nhất khi $OPT$ nhỏ nhất, tức là khi $N = t$.

Khi đó:
- Chi phí của thuật toán online: $50(t-1) + 500$.
- Chi phí tối ưu offline (biết trước sẽ chơi $t$ lần): $\min(50t,\ 500)$.

Hai giá trị đầu tiên:
- $t = 1$ (mua ngay): $CR = \dfrac{500}{50} = 10$.
- $t = 2$: $CR = \dfrac{50 + 500}{100} = 5.5$.

Tổng quát:

$$
CR(t) =
\begin{cases}
\dfrac{500 + 50(t-1)}{50t} = 1 + \dfrac{9}{t}, & t \le 10 \quad (\text{giảm dần theo } t)\\[3mm]
\dfrac{500 + 50(t-1)}{500} = 0.9 + \dfrac{t}{10}, & t \ge 10 \quad (\text{tăng dần theo } t)
\end{cases}
$$

$\Rightarrow$ $CR$ đạt **giá trị nhỏ nhất bằng 1.9 tại $t = 10$**: **mua giày ở lần chơi thứ 10.** Chiến lược này không bao giờ tốn quá 1.9 lần chi phí tối ưu, dù tương lai ra sao.

*[Bổ sung]* Tổng quát với giá mua $B$ và giá thuê $r$: mua ở lần thứ $t = B/r$ (khi tổng tiền thuê vừa bằng giá mua) cho

$$CR = \frac{r(t-1) + B}{B} = \frac{2B - r}{B} = 2 - \frac{r}{B}.$$

Với $B = 500$, $r = 50$: $CR = 2 - 0.1 = 1.9$, khớp với kết quả trên.

#### [Bổ sung] Chứng minh tính tối ưu (cận dưới, lập luận đối thủ)

**Mệnh đề:** không có thuật toán online **tất định** nào cho bài toán thuê hay mua có tỉ lệ cạnh tranh nhỏ hơn $2 - \dfrac{r}{B}$.

**Chứng minh.** Thuật toán tất định chỉ quyết định dựa trên số lần đã chơi, nên nó hoàn toàn được xác định bởi một số $t$: lần chơi mà nó mua giày ($t = \infty$ nếu không bao giờ mua). Đối thủ biết $t$ nên chọn $N = t$, tức là cho người chơi dừng ngay sau khi mua. Khi đó $ALG = r(t-1) + B$ và $OPT = \min(rt, B)$.

- Nếu $t = \infty$: $ALG = rN$ còn $OPT \le B$, tỉ lệ tăng vô hạn theo $N$.
- Nếu $rt \le B$: $\dfrac{ALG}{OPT} = \dfrac{r(t-1) + B}{rt} = 1 + \dfrac{B - r}{rt} \ge 1 + \dfrac{B - r}{B} = 2 - \dfrac{r}{B}$.
- Nếu $rt \ge B$: $\dfrac{ALG}{OPT} = \dfrac{r(t-1) + B}{B} \ge \dfrac{(B - r) + B}{B} = 2 - \dfrac{r}{B}$.

Trong mọi trường hợp tỉ lệ đều $\ge 2 - \dfrac{r}{B}$, dấu bằng xảy ra khi $rt = B$. Vậy "mua ở lần thứ $B/r$" là **chiến lược tất định tốt nhất**. $\blacksquare$

**Tính thỏa hiệp:** quyết định dựa trên **luật dự báo** (predicting perspective): *"nếu đã chơi 10 lần thì khả năng rất cao là sẽ còn 10 lần chơi tiếp theo"*.

> **[Bổ sung] Mở rộng và ứng dụng.**
> - Nếu cho phép **chọn ngẫu nhiên** thời điểm mua, tỉ lệ cạnh tranh kỳ vọng giảm xuống không quá $\dfrac{e}{e-1} \approx 1.58$, tốt hơn mọi thuật toán tất định. Đây là ví dụ kết hợp phương pháp online với phương pháp ngẫu nhiên (mục 3).
> - Khuôn "trả chi phí nhỏ nhiều lần hay trả một lần chi phí lớn" xuất hiện ở nhiều nơi: khóa trong hệ điều hành (tiếp tục chờ quay vòng hay cho tiến trình ngủ), tắt ổ đĩa hoặc màn hình khi máy rảnh để tiết kiệm điện, thuê máy chủ đám mây theo giờ hay đặt trước dài hạn.

### 2.5. Các bài toán online khác

#### 2.5.1. Bài toán "Thư ký" (Secretary Problem)

*(Slide 28–30)*

##### Phát biểu

Phỏng vấn $n$ người cho **một** vị trí. Hai ứng viên chỉ so sánh được với nhau sau khi đã phỏng vấn cả hai. Mỗi lần phỏng vấn một người và phải **quyết định ngay** tuyển hay không; không được gọi lại người đã từ chối. **Làm sao tuyển được người tốt nhất?** (Slide gợi ý một tên gọi dễ hiểu hơn là *bài toán tuyển dụng*.)

##### Ý tưởng thuật toán

1. **Pha thử:** phỏng vấn $n/e$ người đầu tiên (thứ tự ngẫu nhiên) và **không tuyển ai**. Mục đích là lấy "chuẩn so sánh".
2. **Pha tuyển:** phỏng vấn lần lượt những người tiếp theo, **chấp nhận người đầu tiên tốt hơn tất cả** những người đã phỏng vấn trước đó.

Có thể chứng minh chiến lược này chọn được người tốt nhất với xác suất $1/e \approx 37\%$.

##### Mô hình hóa và chứng minh

- $n$ ứng viên được xếp hạng $1, 2, \dots, n$ (hạng 1 là tốt nhất).
- Thứ tự phỏng vấn là một hoán vị ngẫu nhiên $\pi$ của $\{1, \dots, n\}$, trong đó $\pi[j]$ là hạng của người thứ $j$.
- **Pha thử:** tính $m = \min(\pi[1], \dots, \pi[t])$.
- **Pha tuyển:** tìm $j > t$ đầu tiên mà $\pi[j] < m$, rồi tuyển người đó.

Thuật toán thành công (chọn đúng người tốt nhất ở vị trí $j$) khi đồng thời:
1. người tốt nhất đứng ở vị trí $j$, xác suất $\dfrac{1}{n}$;
2. người tốt nhất trong $j-1$ người đầu nằm trong nhóm thử $\{1, \dots, t\}$, để không ai bị tuyển trước $j$; xác suất $\dfrac{t}{j-1}$.

$$
P(t) = \sum_{j=t+1}^{n} P\big(\pi[j] = 1 \text{ và được chọn}\big)
     = \sum_{j=t+1}^{n} \frac{1}{n}\cdot\frac{t}{j-1}
     = \frac{t}{n}\sum_{j=t}^{n-1}\frac{1}{j}
     \approx \frac{t}{n}\big(\ln n - \ln t\big) = \frac{t}{n}\ln\frac{n}{t}
$$

Đặt $x = t/n$, ta cần cực đại hóa $g(x) = -x\ln x$:

$$g'(x) = -\ln x - 1 = 0 \;\Rightarrow\; x = \frac{1}{e} \;\Rightarrow\; g\!\left(\tfrac{1}{e}\right) = \frac{1}{e}$$

$\Rightarrow$ **Chọn $t = n/e$ thì xác suất chọn được người tốt nhất là $1/e \approx 37\%$.** Kết quả này không phụ thuộc vào $n$.

##### Các trường hợp thất bại

- **Người tốt nhất nằm trong pha thử** ($\pi[j] = 1$ với $j \le t$): tiêu chuẩn đã bị đặt quá cao, không ai ở pha tuyển vượt qua được nên không tuyển được người tốt nhất.
- **Gặp ứng viên "hơi tốt hơn" trước:** tồn tại $k$ đứng trước người tốt nhất với $\pi[k] > \pi[j] = 1$ nhưng $\pi[k] < \min(\pi[1..t])$. Người này được tuyển trước người tốt nhất.

Slide để ngỏ câu hỏi **"Giải pháp?"** cho các trường hợp này. Đây có thể là câu hỏi thảo luận với lớp, chẳng hạn: chấp nhận mục tiêu "tuyển được người trong top-$k$" thay vì đúng người tốt nhất.

#### 2.5.2. Bài toán "Thay trang và bộ đệm" (Paging and Caching)

*(Slide 31–32)*

##### Bối cảnh

Bộ nhớ được tổ chức phân cấp: **Hard disk → Memory → Cache**, theo chiều dung lượng giảm dần và tốc độ tăng dần.

- Trong quá trình xử lý, dữ liệu (page) được chuyển từ bộ nhớ cấp thấp lên cấp cao (cache).
- Khi cần xử lý một page, ta tìm trong cache:
  - có thì xử lý ngay: **hit**;
  - không có thì phải nạp page vào: **miss**.
- Nếu cache **đã đầy** khi nạp thì phải xóa bớt một page để thay thế.
- **Vấn đề: xóa page nào?**
  - Đây là quyết định **online**, vì không biết các yêu cầu tương lai.
  - Mục tiêu là **giảm số miss trong tương lai**.

##### Mô hình thuật toán online

- **Input:** dãy các yêu cầu truy xuất page, đến lần lượt.
- **Output:** khi xảy ra miss mà cache đầy, quyết định xóa page nào để giảm thiểu miss có thể xảy ra trong tương lai.

##### Một số chiến lược thay trang

| Chiến lược | Page bị xóa |
|---|---|
| **FIFO** (First-In First-Out) | Page được nạp vào cache **sớm nhất** |
| **LIFO** (Last-In First-Out) | Page được nạp vào cache **gần đây nhất** |
| **CLOCK** | Xấp xỉ LRU: các page xếp vòng tròn, mỗi page có một bit "đã dùng"; kim đồng hồ quay qua, xóa page đầu tiên có bit bằng 0 (gặp bit bằng 1 thì đặt về 0 rồi đi tiếp) |
| **LRU** (Least Recently Used) | Page **lâu nhất chưa được dùng** |
| **LFU** (Least Frequently Used) | Page **được dùng ít lần nhất** |

> **[Bổ sung]** Mốc so sánh offline là thuật toán tối ưu của Belady: xóa page **sẽ được dùng muộn nhất trong tương lai**, nhưng điều này chỉ làm được khi biết trước toàn bộ dãy yêu cầu. Theo kết quả kinh điển của Sleator & Tarjan, với cache $k$ page thì LRU và FIFO là **$k$-competitive**.

#### 2.5.3. Một số bài toán online và ứng dụng

*(Slide 33)*

**Một số bài toán online:**
- **Self-Organizing Data Structure:** cấu trúc dữ liệu tự tổ chức lại để truy xuất hiệu quả, ví dụ danh sách "move-to-front".
- **The k-Server Problem:** điều phối $k$ server phục vụ các yêu cầu truy cập qua mạng sao cho tổng chi phí/thời gian nhỏ nhất. Đây là dạng tổng quát của bài toán bộ đệm và thay trang.
- **Metrical Task System:** mô hình tổng quát để mô hình hóa các bài toán online.

**Lĩnh vực ứng dụng:**
- Mạng lớn: network switches, giao thức TCP.
- Đấu giá cạnh tranh (competitive auctions).
- Tài chính, thương mại, mạng xã hội: slide để ngỏ ("???") như một hướng mở để thảo luận.

---

## 3. Phương pháp ngẫu nhiên (Randomized)

*(Slide 37–47)*

### 3.1. Ý tưởng phương pháp

*(Slide 38–41)*

**Thuật toán ngẫu nhiên** đưa **yếu tố ngẫu nhiên** vào các bước thực hiện. Ngoài input, thuật toán nhận thêm một nguồn **số ngẫu nhiên** để quyết định hành vi.

```text
              ┌─────────────────┐
  INPUT  ───► │                 │ ───► OUTPUT
              │    ALGORITHM    │
              │                 │
              └────────▲────────┘
                       │
                RANDOM NUMBERS
```

Thuật toán có thể chứa các lệnh dạng:

```text
x ← random()                 x ← random()
if (x = 0)                   do A with x
    do A ...
else  { x = 1 }
    do B ...
```

**Hai dạng của thuật toán ngẫu nhiên:**
- **Với bài toán tối ưu:** đưa ra lời giải tốt nhất với **thời gian trung bình** tốt nhất.
- **Với bài toán quyết định:** lời giải **có thể sai**, nhưng với **xác suất nhỏ**, và xác suất này phụ thuộc vào thời gian thực hiện.

**Tính thỏa hiệp:** chấp nhận kết quả (có thể sai, hoặc thời gian chạy không cố định) để đạt **hiệu quả về thời gian** thực hiện thuật toán.

#### Thuật toán Monte Carlo và Las Vegas

*(Slide 40–41)*

| | **Monte Carlo** | **Las Vegas** |
|---|---|---|
| Áp dụng cho | Bài toán **quyết định** | Bài toán **tối ưu** |
| Kết quả | **Luôn** cho ra lời giải, nhưng **có thể sai** | Lời giải nhận được là **tốt nhất (đúng)** |
| Thời gian | Xác suất cho lời giải đúng tỉ lệ với thời gian thực hiện | Thời gian thực hiện **trung bình** có giới hạn (tốt) |
| Ví dụ theo slide | QuickSort ngẫu nhiên, kiểm tra số nguyên tố, nhân ma trận | Phân tích số nguyên ra thừa số nguyên tố, căn bậc 2 modulo $p$, bài toán tám hậu |

Một cách nhớ: **Monte Carlo** cố định thời gian và chấp nhận rủi ro về **kết quả**; **Las Vegas** cố định tính đúng và chấp nhận rủi ro về **thời gian**.

> **[Bổ sung] Lưu ý khi trình bày:** theo cách phân loại phổ biến trong giáo trình quốc tế (CLRS, Motwani & Raghavan), **QuickSort ngẫu nhiên thường được xếp vào Las Vegas**, vì nó luôn sắp xếp đúng, chỉ có thời gian chạy là ngẫu nhiên (kỳ vọng $O(n\log n)$, chứng minh ở mục 3.4). Ví dụ Monte Carlo điển hình là **kiểm tra số nguyên tố Miller–Rabin** (có thể kết luận sai "là số nguyên tố" với xác suất $\le 4^{-k}$ sau $k$ lần thử) và **kiểm tra tích ma trận Freivalds** (kiểm tra $AB = C$ trong $O(n^2)$, chứng minh ở mục 3.3). Nên trình bày theo slide nhưng chuẩn bị sẵn điểm này nếu bị hỏi.

#### [Bổ sung] Vì sao yếu tố ngẫu nhiên giúp ích?

- **Vô hiệu hóa dữ liệu xấu.** Với thuật toán tất định, luôn có thể dựng sẵn một input khiến nó chạy chậm: QuickSort chọn chốt là phần tử cuối gặp mảng đã sắp xếp thì mất $O(n^2)$. Khi lựa chọn là ngẫu nhiên, không có input cố định nào luôn xấu; trường hợp xấu chỉ xảy ra khi "gieo xúc xắc" không may, với xác suất nhỏ.
- **Bằng chứng dồi dào.** Với một số bài toán, nếu câu trả lời là "không" thì có rất nhiều bằng chứng cho điều đó. Chỉ cần lấy ngẫu nhiên vài lần là gần như chắc chắn gặp một bằng chứng (Freivalds, Miller–Rabin).
- **Lấy mẫu đại diện.** Một mẫu ngẫu nhiên nhỏ phản ánh khá tốt tính chất của toàn bộ dữ liệu (bài toán cặp điểm gần nhất: mẫu $n^{2/3}$ điểm đủ để ước lượng kích thước lưới).

> **Phân biệt hai khái niệm dễ nhầm.** "Thời gian trung bình" của thuật toán **tất định** là trung bình theo **phân bố của dữ liệu vào**, nên phải giả định dữ liệu ngẫu nhiên. "Thời gian kỳ vọng" của thuật toán **ngẫu nhiên** là trung bình theo **các lựa chọn ngẫu nhiên của chính thuật toán**, và đúng với **mọi** dữ liệu vào, kể cả dữ liệu xấu nhất.

### 3.2. Lược đồ và độ phức tạp

*[Bổ sung: slide không có lược đồ chung cho thuật toán ngẫu nhiên.]*

#### Lược đồ

**Thành phần của một thuật toán ngẫu nhiên:**

- **Input:** dữ liệu $x$, cùng với một nguồn số ngẫu nhiên `Random()`.
- **Output:** lời giải $y$. Với Las Vegas, $y$ luôn đúng; với Monte Carlo, $y$ đúng với xác suất cao.
- **Các hàm chức năng:**
  - `Random()`: sinh lựa chọn ngẫu nhiên (chọn chốt, chọn mẫu, chọn vectơ thử...).
  - `Attempt(x, r)`: thực hiện thuật toán với lựa chọn ngẫu nhiên $r$.
  - `Verify(x, y)`: kiểm tra lời giải (dùng cho Las Vegas).
  - `Test(x, r)`: một phép thử ngẫu nhiên, trả về "NO" khi tìm được bằng chứng (dùng cho Monte Carlo).

**Lược đồ Las Vegas:** lặp cho tới khi chắc chắn có lời giải đúng.

```text
LasVegas(x) ≡
    repeat
        r = Random();              // lựa chọn ngẫu nhiên
        y = Attempt(x, r);         // thử xây dựng lời giải
    until (Verify(x, y));          // chỉ dừng khi y chắc chắn đúng
    return y;                      // luôn đúng; số vòng lặp là ngẫu nhiên
End.
```

Nhiều thuật toán Las Vegas không có vòng lặp tường minh như trên mà dùng yếu tố ngẫu nhiên ngay bên trong, như QuickSort ngẫu nhiên ở mục 3.4. Tính chất vẫn như vậy: kết quả luôn đúng, thời gian chạy là ngẫu nhiên.

**Lược đồ Monte Carlo** (sai một phía): lặp một số lần cố định.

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

| | **Las Vegas** | **Monte Carlo** |
|---|---|---|
| Thời gian | Biến ngẫu nhiên $T$, đánh giá bằng **kỳ vọng** $E[T]$ | Tất định: $k$ lần thử, mỗi lần tốn $C$, tổng $O(k \cdot C)$ |
| Xác suất sai | 0 | $\le \varepsilon^k$ nếu mỗi lần thử sai với xác suất $\le \varepsilon$ |

- **Las Vegas:** nếu mỗi lần thử tốn $C$ và thành công với xác suất $p$ (các lần thử độc lập), số lần thử có phân bố hình học với kỳ vọng $1/p$, nên $E[T] = C/p$.
- **Monte Carlo:** để xác suất sai không quá $\delta$, chỉ cần $k = \left\lceil \log(1/\delta) / \log(1/\varepsilon) \right\rceil$ lần thử. Ví dụ với $\varepsilon = 1/2$: $k = 20$ cho xác suất sai $\le 2^{-20} \approx 10^{-6}$, $k = 40$ cho khoảng $10^{-12}$. **Sai số giảm theo hàm mũ, trong khi thời gian chỉ tăng tuyến tính.**
- **"Với xác suất cao":** một số thuật toán được đánh giá theo kiểu "chạy trong thời gian $O(f(n))$ với xác suất rất gần 1", như bài toán cặp điểm gần nhất ở mục 3.5.

### 3.3. Chứng minh tính đúng

*[Bổ sung]*

Với thuật toán ngẫu nhiên, "tính đúng" gồm hai phần: kết quả có đúng không (chắc chắn, hay với xác suất bao nhiêu), và thời gian chạy (kỳ vọng, hay với xác suất cao). Cách chứng minh khác nhau theo loại thuật toán:

| | **Las Vegas** | **Monte Carlo** |
|---|---|---|
| Tính đúng của kết quả | Chứng minh như thuật toán tất định (bất biến vòng lặp, quy nạp), cho **mọi** lựa chọn ngẫu nhiên | Chứng minh (1) một chiều trả lời luôn đúng; (2) chiều còn lại sai với xác suất $\le \varepsilon < 1$ |
| Thời gian | Chặn kỳ vọng $E[T]$ | Suy ra trực tiếp từ số lần thử |

**Các công cụ xác suất thường dùng:**

| Công cụ | Phát biểu | Dùng để |
|---|---|---|
| **Biến chỉ báo + tuyến tính của kỳ vọng** | $X = \sum X_i \Rightarrow E[X] = \sum P(X_i = 1)$, không cần các $X_i$ độc lập | Tính kỳ vọng số phép toán (QuickSort ngẫu nhiên) |
| **Bất đẳng thức Markov** | $P(T \ge a \cdot E[T]) \le 1/a$ với $T \ge 0$ | Chuyển chặn kỳ vọng thành chặn xác suất |
| **Lặp độc lập** | $P(\text{sai cả } k \text{ lần}) \le \varepsilon^k$ | Khuếch đại độ chính xác của Monte Carlo |
| **Chặn hợp** (union bound) | $P(A_1 \cup \dots \cup A_m) \le \sum P(A_i)$ | Chặn xác suất xảy ra ít nhất một sự kiện xấu |
| **Bất đẳng thức Chernoff** | Tổng nhiều biến ngẫu nhiên độc lập rất hiếm khi lệch xa kỳ vọng | Kết quả "với xác suất cao" (cặp điểm gần nhất) |

**Chuyển đổi giữa hai loại:**
- **Las Vegas → Monte Carlo:** chạy thuật toán Las Vegas tối đa $2E[T]$ bước; nếu chưa xong thì dừng và trả về một kết quả bất kỳ. Theo bất đẳng thức Markov, xác suất phải dừng sớm (tức là có thể sai) không quá $1/2$.
- **Monte Carlo → Las Vegas:** nếu kiểm tra được một lời giải có đúng hay không, cứ chạy Monte Carlo rồi kiểm tra, lặp lại tới khi đúng.

#### Ví dụ chứng minh cho Monte Carlo: kiểm tra tích ma trận (Freivalds)

Đây là ví dụ "nhân ma trận" mà slide 41 xếp vào loại Monte Carlo.

**Bài toán:** cho ba ma trận $A, B, C$ cỡ $n \times n$, kiểm tra $AB = C$ hay không. Cách tất định là nhân $AB$ rồi so sánh, tốn $O(n^3)$ (hoặc khoảng $O(n^{2.37})$ với thuật toán nhân ma trận nhanh nhất hiện biết).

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

- **Thời gian:** $O(k n^2)$, nhanh hơn hẳn $O(n^3)$.
- **Một chiều luôn đúng:** nếu $AB = C$ thì $ABr = Cr$ với mọi $r$, nên thuật toán không bao giờ trả lời sai "AB ≠ C".
- **Chiều còn lại sai với xác suất $\le 1/2$ mỗi lần thử:** giả sử $D = AB - C \ne 0$, tức là có phần tử $d_{ij} \ne 0$. Thuật toán sai khi $Dr = 0$; khi đó riêng dòng $i$ phải bằng 0: $\sum_{l} d_{il} r_l = 0$, hay
  $$r_j = -\frac{1}{d_{ij}} \sum_{l \ne j} d_{il} r_l.$$
  Cố định trước mọi $r_l$ với $l \ne j$. Vế phải khi đó là một số cố định, nên trong hai giá trị có thể của $r_j \in \{0, 1\}$ **có nhiều nhất một** giá trị thỏa mãn. Vậy $P(Dr = 0) \le 1/2$.
- **Khuếch đại:** sau $k$ lần thử độc lập, xác suất sai $\le 2^{-k}$. $\blacksquare$

### 3.4. Bài toán kinh điển: Sắp xếp nhanh ngẫu nhiên (Randomized QuickSort)

*(Slide 41 có nêu QuickSort ngẫu nhiên; phần trình bày chi tiết là [Bổ sung])*

#### Phát biểu

Sắp xếp dãy $A$ gồm $n$ phần tử theo thứ tự tăng dần.

QuickSort tất định (ví dụ luôn chọn phần tử cuối làm chốt) chạy $O(n\log n)$ trên dữ liệu "bình thường", nhưng mất $O(n^2)$ khi dữ liệu **đã được sắp sẵn**, một tình huống rất hay gặp trong thực tế. Tệ hơn, với **bất kỳ** quy tắc chọn chốt tất định nào cũng dựng được một dãy khiến thuật toán chạy $O(n^2)$.

#### Ý tưởng

Chọn chốt **ngẫu nhiên đều** trong đoạn đang xét. Khi đó không còn dãy vào nào "luôn xấu": thời gian chạy chỉ phụ thuộc vào may rủi của các lần chọn chốt, và kỳ vọng là $O(n\log n)$ **với mọi dãy vào**.

#### Thuật toán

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

Lời gọi ban đầu: `RQuickSort(A, 1, n)`. So với QuickSort thông thường, chỉ thêm **hai dòng**: chọn chỉ số ngẫu nhiên và đổi chỗ.

#### Chạy tay trên ví dụ

$A = \langle 3, 8, 2, 5, 1, 4, 7, 6 \rangle$, $n = 8$. Một lần chạy với các chốt được chọn ngẫu nhiên như sau:

| Lời gọi | Đoạn đang xét | Chốt (chọn ngẫu nhiên) | Sau `Partition` | Số phép so sánh |
|---|---|---|---|---|
| 1 | $\langle 3, 8, 2, 5, 1, 4, 7, 6 \rangle$ | 4 | $\langle 3, 2, 1 \rangle\ \mathbf{4}\ \langle 8, 6, 7, 5 \rangle$ | 7 |
| 2 | $\langle 3, 2, 1 \rangle$ | 2 | $\langle 1 \rangle\ \mathbf{2}\ \langle 3 \rangle$ | 2 |
| 3 | $\langle 8, 6, 7, 5 \rangle$ | 7 | $\langle 6, 5 \rangle\ \mathbf{7}\ \langle 8 \rangle$ | 3 |
| 4 | $\langle 6, 5 \rangle$ | 6 | $\langle 5 \rangle\ \mathbf{6}$ | 1 |

**Kết quả:** $\langle 1, 2, 3, 4, 5, 6, 7, 8 \rangle$ sau tổng cộng **13** phép so sánh. Nếu chạy QuickSort chọn chốt cuối trên dãy đã sắp $\langle 1, 2, \dots, 8 \rangle$ thì cần $7 + 6 + \dots + 1 = 28$ phép so sánh. Ở lần chạy khác, các chốt có thể khác và số phép so sánh cũng khác, nhưng **kết quả luôn là dãy đã sắp**.

#### Độ phức tạp (kỳ vọng)

Thời gian chạy tỉ lệ với tổng số phép so sánh $X$. Giả sử các phần tử đôi một khác nhau, gọi $z_1 < z_2 < \dots < z_n$ là các phần tử theo thứ tự tăng dần.

- **Biến chỉ báo:** với $i < j$, đặt $X_{ij} = 1$ nếu $z_i$ và $z_j$ được so sánh với nhau, ngược lại $X_{ij} = 0$. Mỗi cặp được so sánh nhiều nhất một lần (chỉ khi một trong hai đang là chốt), nên $X = \sum_{i<j} X_{ij}$.
- **Khi nào $z_i$ và $z_j$ được so sánh?** Xét tập $Z_{ij} = \{z_i, z_{i+1}, \dots, z_j\}$. Chừng nào chưa có phần tử nào của $Z_{ij}$ được chọn làm chốt, cả tập vẫn nằm chung một đoạn. Gọi $z$ là phần tử **đầu tiên** của $Z_{ij}$ được chọn làm chốt:
  - nếu $z = z_i$ hoặc $z = z_j$: hai phần tử được so sánh (chốt được so sánh với mọi phần tử trong đoạn);
  - nếu $z_i < z < z_j$: $z_i$ và $z_j$ bị tách sang hai đoạn khác nhau và **không bao giờ** được so sánh.
- Chốt được chọn ngẫu nhiên đều, nên mỗi phần tử trong $j - i + 1$ phần tử của $Z_{ij}$ có khả năng như nhau là phần tử đầu tiên được chọn:
  $$P(X_{ij} = 1) = \frac{2}{j - i + 1}.$$
- **Tuyến tính của kỳ vọng:**
  $$E[X] = \sum_{i=1}^{n-1}\sum_{j=i+1}^{n} \frac{2}{j-i+1} = \sum_{i=1}^{n-1}\sum_{k=1}^{n-i} \frac{2}{k+1} < \sum_{i=1}^{n-1} 2H_n = O(n\log n),$$
  với $H_n = 1 + \frac12 + \dots + \frac1n \approx \ln n$. Chính xác hơn, $E[X] \approx 2n\ln n \approx 1.39\, n\log_2 n$.

| | QuickSort tất định (chốt cuối) | QuickSort ngẫu nhiên |
|---|---|---|
| Trường hợp xấu nhất | $O(n^2)$, gặp ngay với dãy đã sắp | $O(n^2)$, nhưng chỉ khi các lần chọn chốt cực kỳ không may |
| Trung bình / kỳ vọng | $O(n\log n)$ **nếu** dữ liệu vào ngẫu nhiên | $O(n\log n)$ với **mọi** dữ liệu vào |
| Bộ nhớ phụ (ngăn xếp đệ quy) | $O(n)$ trong trường hợp xấu nhất | $O(\log n)$ kỳ vọng |

#### Chứng minh tính đúng (bất biến vòng lặp)

**Bất biến của `Partition`:** ở đầu mỗi lần lặp với chỉ số $j$:
- mọi phần tử trong $A[l..i]$ đều $\le x$;
- mọi phần tử trong $A[i+1..j-1]$ đều $> x$;
- $A[h] = x$.

Chứng minh:
- **Khởi tạo:** $i = l - 1$, $j = l$: hai đoạn đều rỗng, bất biến đúng.
- **Duy trì:** nếu $A[j] > x$ thì chỉ tăng $j$, đoạn "$> x$" dài thêm một phần tử. Nếu $A[j] \le x$ thì tăng $i$ rồi đổi chỗ $A[i]$ với $A[j]$: phần tử $\le x$ vào cuối đoạn "$\le x$", còn phần tử $> x$ cũ ở vị trí $A[i]$ chuyển về cuối đoạn "$> x$".
- **Kết thúc:** $j = h$, đoạn được chia thành ba phần $A[l..i] \le x$, $A[i+1..h-1] > x$ và $A[h] = x$. Đổi chỗ $A[i+1]$ với $A[h]$ đưa chốt về vị trí $p = i+1$, với $A[l..p-1] \le A[p] < A[p+1..h]$.

**Tính đúng của `RQuickSort`** (quy nạp theo độ dài đoạn): đoạn dài 0 hoặc 1 đã được sắp. Với đoạn dài hơn, sau `Partition` chốt nằm đúng vị trí cuối cùng của nó; hai đoạn hai bên ngắn hơn nên được sắp đúng theo giả thiết quy nạp. Vậy cả đoạn được sắp. $\blacksquare$

Chứng minh này **không phụ thuộc vào chốt nào được chọn**: thuật toán **luôn đúng**, chỉ thời gian chạy là ngẫu nhiên. Vì vậy QuickSort ngẫu nhiên là thuật toán **Las Vegas**.

**Tính thỏa hiệp:** chấp nhận thời gian chạy là một đại lượng ngẫu nhiên (có thể chậm, với xác suất rất nhỏ) để đổi lấy kỳ vọng $O(n\log n)$ trên **mọi** dữ liệu, bằng một thuật toán chỉ khác bản tất định đúng hai dòng.

### 3.5. Bài toán trong slide: Cặp điểm gần nhất (Closest-pair Problem)

*(Slide 42–47)*

#### Phát biểu

Cho tập $n$ điểm trong mặt phẳng, tìm **cặp điểm gần nhau nhất** theo khoảng cách Euclid.

**Các phương pháp truyền thống:**
- Vét cạn (brute-force): xét mọi cặp, $O(n^2)$.
- Chia để trị: $O(n\log n)$.

#### Ý tưởng phương pháp ngẫu nhiên

- Chia các điểm vào một số **miền** (ô lưới) khác nhau.
- Chỉ tính khoảng cách giữa các điểm **trong cùng một miền** để tìm khoảng cách nhỏ nhất.
- Gần giống chia để trị, nhưng **không có bước tổng hợp**.
- **Vấn đề:** chia miền thế nào? Dùng lưới với kích thước bao nhiêu? → **Dùng yếu tố ngẫu nhiên để chọn kích thước lưới.**

#### Thuật toán

- **Input:** tập $S = \{x_1, x_2, \dots, x_n\} \subset \mathbb{R}^2$.
- **Output:** $d = \min\{d(x_i, x_j)\},\ i \ne j$.

| Bước | Nội dung |
|---|---|
| **Step 1** | Chọn **ngẫu nhiên** tập con $S_1 = \{x_{i_1}, x_{i_2}, \dots, x_{i_m}\}$ với $m = n^{2/3}$. Tìm khoảng cách nhỏ nhất trong $S_1$, ký hiệu $\delta$. |
| **Step 2** | Thiết lập lưới vuông $T$ với ô kích thước $\delta \times \delta$. |
| **Step 3** | Từ $T$, thiết lập 4 lưới vuông $T_1, T_2, T_3, T_4$ với ô kích thước gấp đôi, $2\delta \times 2\delta$. Bốn lưới này lệch nhau một ô của $T$ theo chiều ngang và/hoặc chiều dọc. |
| **Step 4** | Với mỗi lưới $T_i$, tìm phân hoạch $S = S_1^{(i)} \cup S_2^{(i)} \cup \dots \cup S_k^{(i)}$ ($i = 1..4$), trong đó mỗi $S_k^{(i)}$ là phần giao khác rỗng của $S$ với một ô lưới của $T_i$. |
| **Step 5** | Với mỗi cặp $x_p, x_q \in S_k^{(i)}$, tính $d(x_p, x_q)$. Trả về khoảng cách bé nhất tìm được. |

**Ví dụ minh họa (slide 45–46):** $n = 11$ điểm, lấy ngẫu nhiên $m = 5$ điểm $S_1 = \{x_1, \dots, x_5\}$, tìm được $\delta = d(x_1, x_2)$. Dựng lưới $T$ cạnh $\delta$, rồi dựng 4 lưới $T_1..T_4$ cạnh $2\delta$, và chỉ so sánh các điểm cùng ô.

**[Bổ sung] Vì sao thuật toán luôn cho kết quả đúng?**
- Vì $S_1 \subseteq S$ nên $\delta \ge d^*$, với $d^*$ là khoảng cách nhỏ nhất thực sự. Do đó cặp điểm gần nhất cách nhau không quá $\delta$.
- Hai điểm cách nhau không quá $\delta$ thì nằm trong cùng một ô hoặc hai ô kề nhau của $T$. Bốn lưới dịch chuyển $T_1..T_4$ (ô cạnh $2\delta$, gồm $2\times 2$ ô của $T$) đảm bảo **có ít nhất một lưới** chứa trọn cặp điểm này trong cùng một ô.
- Vậy cặp gần nhất chắc chắn được xét ở Step 5. Yếu tố ngẫu nhiên chỉ ảnh hưởng tới **thời gian chạy** (nếu $\delta$ quá lớn thì mỗi ô chứa nhiều điểm), không ảnh hưởng tới tính đúng. Theo bảng ở mục 3.1, thuật toán này mang **tính chất Las Vegas**.

#### Đánh giá thuật toán

*(Slide 47)*

| Bước | Chi phí |
|---|---|
| Step 1 | Lấy ngẫu nhiên $n^{2/3}$ điểm: $O(n)$. Tìm khoảng cách nhỏ nhất trong $n^{2/3}$ điểm bằng chia để trị: $O(n^{2/3}\log n^{2/3})$. **Tổng: $O(n)$** |
| Step 2–4 | Dựng lưới và phân hoạch (dùng băm): $O(n)$ |
| Step 5 | Số khoảng cách phải tính trong các phân hoạch là $O(n)$ **với xác suất** $\ge 1 - 2e^{-cn^{1/6}}$ |

$\Rightarrow$ Thuật toán chạy trong thời gian **tuyến tính $O(n)$ với xác suất rất cao**, nhanh hơn $O(n\log n)$ của chia để trị. Đây là cái giá của thỏa hiệp: thời gian tuyến tính không được đảm bảo tuyệt đối mà chỉ đạt được với xác suất gần 1.

---

## 4. Phương pháp xấp xỉ (Approximation)

*(Slide 48–54)*

### 4.1. Ý tưởng phương pháp

*(Slide 49–52)*

- Lớp các bài toán **quyết định** khó nhất trong NP là **NP-đầy đủ (NPC)**.
- Dạng **tối ưu** của các bài toán này là **NP-khó (NP-hard)**. Hiện chưa có thuật toán thời gian đa thức để giải chúng.
- **Phải làm gì với những bài toán như vậy?**
  - Thuật toán thử sai dạng **nhánh cận** cũng không đảm bảo giải được trong thời gian chấp nhận được.
  - Một hướng tiếp cận khác là **giải xấp xỉ**, với hy vọng thời gian chạy nhanh hơn.

**Tại sao cần thuật toán xấp xỉ?**
- Đôi khi **một lời giải đủ tốt là đủ**.
- Trong thực tế, **dữ liệu vào có thể không thật chính xác**, nên việc tìm nghiệm "tối ưu tuyệt đối" trên dữ liệu có sai số cũng không có nhiều ý nghĩa.

**Vai trò của heuristic:** thuật toán xấp xỉ thường dựa trên **cảm nhận, kinh nghiệm (heuristic)** về bài toán. *Một heuristic là một quy tắc được rút ra từ kinh nghiệm, chứ không phải một khẳng định được chứng minh bằng toán học.*

**[Bổ sung] Ý tưởng tóm gọn:** với bài toán tối ưu NP-khó, thay vì tìm nghiệm tối ưu (mất thời gian mũ), ta tìm trong thời gian **đa thức** một nghiệm khả thi mà giá trị **được bảo đảm** không tệ hơn nghiệm tối ưu quá một hệ số $\rho$.

> **[Bổ sung] Phân biệt heuristic và thuật toán xấp xỉ.** Heuristic chỉ "thường cho kết quả tốt", không kèm bảo đảm nào. Thuật toán xấp xỉ theo nghĩa chặt có **bảo đảm được chứng minh**: với mọi input, nghiệm tìm được không tệ hơn nghiệm tối ưu quá hệ số $\rho$. Chứng minh hệ số này là nội dung của mục 4.3.

#### Mục tiêu và khó khăn

*(Slide 52)*

**Mục tiêu:**
1. Đảm bảo thời gian chạy là **đa thức**.
2. Đảm bảo tìm được **nghiệm đủ tốt**, gần với nghiệm tối ưu.

**Khó khăn:** phải chứng minh nghiệm tìm được gần với nghiệm tối ưu, **trong khi lại không biết nghiệm tối ưu!**

> **[Bổ sung]** Cách vượt qua khó khăn này thường là tìm một **cận** cho nghiệm tối ưu (cận dưới với bài toán cực tiểu, cận trên với bài toán cực đại) mà tính được dễ dàng, rồi so sánh nghiệm xấp xỉ với cận đó thay vì so với nghiệm tối ưu. Ví dụ ở mục 4.4 minh họa kỹ thuật này.

### 4.2. Lược đồ và độ phức tạp

*[Bổ sung: slide nhấn mạnh rằng thiết kế thuật toán xấp xỉ phụ thuộc vào từng bài toán, không có lược đồ chung. Phần dưới đây tổng hợp các khuôn mẫu thiết kế thường gặp.]*

#### Lược đồ

**Thành phần của một thuật toán xấp xỉ:**

- **Input:** một thể hiện $I$ của bài toán tối ưu NP-khó.
- **Output:** nghiệm khả thi $s_a$, với $f(s_a)$ không tệ hơn $f(s^*)$ quá hệ số $\rho$.
- **Các hàm chức năng:**
  - `Relax(I)`: nới lỏng ràng buộc "khó" để được bài toán giải được trong thời gian đa thức (bỏ ràng buộc nguyên, bỏ yêu cầu phải là chu trình...).
  - `Solve(R)`: giải tối ưu bài toán đã nới lỏng. Giá trị nghiệm này là một **cận** của nghiệm tối ưu.
  - `Repair(I, s)`: sửa hoặc làm tròn nghiệm của bài toán nới lỏng thành nghiệm khả thi của bài toán gốc, sao cho giá trị không xấu đi quá $\rho$ lần.

**Lược đồ "nới lỏng – giải – sửa":**

```text
Approx(I) ≡                       // I: bài toán tối ưu NP-khó
    R = Relax(I);                 // bài toán dễ hơn, giải được trong thời gian đa thức
    s = Solve(R);                 // f(s) là cận của nghiệm tối ưu (dùng khi chứng minh)
    sa = Repair(I, s);            // biến s thành nghiệm khả thi của I
    return sa;
End.
```

Ví dụ: với TSP có bất đẳng thức tam giác, bài toán nới lỏng là **cây khung nhỏ nhất** (bỏ một cạnh khỏi chu trình thì được một cây khung); bước sửa là đi vòng quanh cây rồi "đi tắt" qua các đỉnh đã thăm (mục 4.5.1).

**Các kỹ thuật thiết kế thường gặp:**

| Kỹ thuật | Ý tưởng | Ví dụ |
|---|---|---|
| **Tham lam** | Chọn cục bộ như phương pháp tham lam; không còn tối ưu nhưng chặn được sai số | Vertex Cover (mục 4.4), Knapsack (mục 4.5.2), Set Cover (hệ số $\ln n$) |
| **Nới lỏng và sửa / làm tròn** | Giải bài toán dễ hơn rồi chuyển thành nghiệm khả thi | TSP qua cây khung nhỏ nhất, Vertex Cover qua quy hoạch tuyến tính |
| **Tìm kiếm cục bộ** | Bắt đầu từ một nghiệm, cải thiện dần tới khi không cải thiện được nữa | Max-Cut (hệ số $\tfrac12$), 2-opt cho TSP |
| **Làm thô dữ liệu + quy hoạch động** | Làm tròn dữ liệu để quy hoạch động chạy trong thời gian đa thức | FPTAS cho Knapsack |

#### Độ phức tạp

Yêu cầu bắt buộc là thời gian **đa thức** (slide 52, mục tiêu 1). Ngoài ra, nhiều bài toán cho phép **điều chỉnh** giữa độ chính xác và thời gian chạy. Đây chính là "thỏa hiệp có kiểm soát":

| Loại thuật toán | Bảo đảm chất lượng | Thời gian |
|---|---|---|
| **$\rho$-xấp xỉ** | Hệ số $\rho$ cố định (ví dụ 2) | Đa thức theo $n$ |
| **PTAS** (Polynomial-Time Approximation Scheme) | Hệ số $1 + \varepsilon$ (hoặc $1 - \varepsilon$ với bài toán cực đại), $\varepsilon > 0$ tùy chọn | Đa thức theo $n$ khi cố định $\varepsilon$, ví dụ $O(n^{1/\varepsilon})$ |
| **FPTAS** (Fully PTAS) | Hệ số $1 \pm \varepsilon$ | Đa thức theo cả $n$ và $1/\varepsilon$, ví dụ $O(n^3/\varepsilon)$ cho Knapsack |

Muốn nghiệm càng gần tối ưu ($\varepsilon$ càng nhỏ) thì phải trả thời gian càng lớn.

### 4.3. Chứng minh tính đúng

*(Slide 52–53)*

Có hai khía cạnh, như với tham lam:

- **Tính đúng của lời giải:** nghiệm trả về là **khả thi** (thỏa mọi ràng buộc). Chứng minh bằng bất biến vòng lặp như thường lệ.
- **Chất lượng của lời giải (thay cho tính tối ưu):** nghiệm gần tối ưu đến mức nào, đo bằng các đại lượng dưới đây.

#### Đánh giá thuật toán xấp xỉ

*(Slide 53)*

Gọi $s^*$ là nghiệm chính xác (tối ưu), $s_a$ là nghiệm xấp xỉ, $f$ là hàm mục tiêu.

**Sai số tương đối (relative error):** càng nhỏ càng tốt, lý tưởng là tiến về 0.

$$re(s_a) = \frac{f(s_a) - f(s^*)}{f(s^*)}$$

**Hệ số chính xác (accuracy ratio):** càng gần 1 càng tốt.

$$r(s_a) = \frac{f(s_a)}{f(s^*)}$$

Cách hiểu theo loại bài toán:
- **Bài toán cực đại:** $f(s_a) \le f(s^*)$ nên $r(s_a) \le 1$. Hệ số **càng lớn càng tốt**, tiến tới 1. Đây là cách diễn đạt trong slide.
- **Bài toán cực tiểu:** $f(s_a) \ge f(s^*)$ nên $r(s_a) \ge 1$. Hệ số **càng nhỏ càng tốt**, tiến tới 1.
- *[Bổ sung]* Nhiều giáo trình quy ước lấy tỉ số sao cho luôn $\ge 1$. Nếu với **mọi** input mà $r(s_a) \le \rho$ thì thuật toán được gọi là **$\rho$-xấp xỉ** ($\rho$-approximation algorithm).

#### [Bổ sung] Các bước chứng minh hệ số xấp xỉ

Khó khăn nêu ở slide 52 là phải so sánh với $f(s^*)$ mà ta **không biết**. Cách làm chuẩn cho bài toán cực tiểu như sau (bài toán cực đại làm tương tự với cận trên):

1. **Tìm cận dưới** $LB$ của nghiệm tối ưu, tính được hoặc lập luận được: $LB \le f(s^*)$.
2. **Chặn nghiệm xấp xỉ theo cận đó:** chứng minh $f(s_a) \le \rho \cdot LB$.
3. **Kết luận:** $f(s_a) \le \rho \cdot LB \le \rho \cdot f(s^*)$, tức là $r(s_a) \le \rho$.
4. **(Nên có) Ví dụ chặt:** chỉ ra một input mà $f(s_a) = \rho \cdot f(s^*)$ (hoặc tiến tới giá trị đó), chứng tỏ không thể phân tích tốt hơn $\rho$ cho thuật toán này.

Các cận thường dùng:

| Bài toán | Cận của nghiệm tối ưu | Lý do |
|---|---|---|
| Vertex Cover | $\lvert M \rvert \le OPT$, với $M$ là một matching | Mỗi cạnh của $M$ cần một đỉnh riêng để phủ |
| TSP có bất đẳng thức tam giác | $w(\text{MST}) \le OPT$ | Bỏ một cạnh của chu trình tối ưu thì được một cây khung |
| Knapsack 0/1 (cực đại) | $OPT \le$ giá trị tối ưu của túi liên tục | Túi liên tục là bài toán nới lỏng, có nhiều lựa chọn hơn |
| Bin Packing | $\left\lceil \sum s_i \right\rceil \le OPT$ (thùng có kích thước 1) | Tổng kích thước đồ vật không vượt quá tổng sức chứa |

> **Giới hạn của phương pháp:** không phải bài toán NP-khó nào cũng xấp xỉ tốt được. Ví dụ TSP **tổng quát** (không có bất đẳng thức tam giác) không có thuật toán $\rho$-xấp xỉ thời gian đa thức với bất kỳ hằng số $\rho$ nào, trừ khi $P = NP$.

### 4.4. Bài toán kinh điển: Phủ đỉnh (Vertex Cover)

*(Slide 54 nêu tên bài toán; phần trình bày chi tiết là [Bổ sung])*

#### Phát biểu

Cho đồ thị vô hướng $G = (V, E)$. Tìm tập đỉnh $C \subseteq V$ **nhỏ nhất** sao cho mọi cạnh đều có ít nhất một đầu mút thuộc $C$. Đây là bài toán NP-khó; dạng quyết định của nó nằm trong danh sách 21 bài toán NP-đầy đủ của Karp.

Ứng dụng: đặt ít camera nhất ở các ngã tư sao cho quan sát được mọi con đường; đặt ít thiết bị giám sát nhất ở các nút mạng sao cho theo dõi được mọi đường truyền.

**Mô hình hóa:**
- **Input:** đồ thị $G = (V, E)$.
- **Output:** $C \subseteq V$ sao cho với mọi $(u, v) \in E$: $u \in C$ hoặc $v \in C$, và $\lvert C \rvert$ nhỏ nhất có thể.

#### Chiến lược

- Lấy một cạnh $(u, v)$ chưa được phủ. Để phủ cạnh này, nghiệm tối ưu **chắc chắn** chứa $u$ hoặc $v$, nhưng ta không biết là đỉnh nào.
- Vì không biết, ta **lấy cả hai**. Làm vậy có thể thừa một đỉnh, nhưng bảo đảm thừa không quá gấp đôi.
- Xóa mọi cạnh đã được phủ bởi $u$ hoặc $v$, rồi lặp lại tới khi hết cạnh.

> Chiến lược có vẻ "tự nhiên" hơn là tham lam chọn **đỉnh bậc lớn nhất**, nhưng nó lại có bảo đảm kém hơn: có những đồ thị mà nó cho nghiệm gấp khoảng $\ln n$ lần tối ưu. Điều này cho thấy thiết kế thuật toán xấp xỉ phải đi kèm chứng minh, không thể chỉ dựa vào trực giác.

#### Thuật toán

```text
Approx_Vertex_Cover(G) ≡
    C = ∅;
    E' = E;
    while (E' ≠ ∅)
        Chọn một cạnh bất kỳ (u, v) ∈ E';
        C = C ∪ {u, v};
        Xóa khỏi E' mọi cạnh kề với u hoặc v;
    endw;
    return C;
End.
```

#### Chạy tay trên ví dụ

```text
        5           6
        |           |
        2 —— 1 —— 3
             |
             4 —— 7
```

$E = \{(1,2), (1,3), (1,4), (2,5), (3,6), (4,7)\}$. Chọn cạnh theo thứ tự liệt kê:

| Bước | Cạnh được chọn | $C$ | Cạnh bị xóa khỏi $E'$ | $E'$ còn lại |
|---|---|---|---|---|
| 1 | $(1, 2)$ | $\{1, 2\}$ | $(1,2), (1,3), (1,4), (2,5)$ | $(3,6), (4,7)$ |
| 2 | $(3, 6)$ | $\{1, 2, 3, 6\}$ | $(3,6)$ | $(4,7)$ |
| 3 | $(4, 7)$ | $\{1, 2, 3, 4, 6, 7\}$ | $(4,7)$ | $\varnothing$ |

**Kết quả:** $\lvert C \rvert = 6$. Nghiệm tối ưu là $C^* = \{2, 3, 4\}$ với $\lvert C^* \rvert = 3$, nên $r = 6/3 = 2$. Ví dụ này đạt đúng hệ số 2, tức là cận 2 chứng minh dưới đây **không thể cải thiện** đối với thuật toán này (ví dụ chặt).

#### Độ phức tạp

Thuật toán có thể cài đặt tương đương bằng một lần duyệt danh sách cạnh:

```text
for (mỗi cạnh (u, v) ∈ E)
    if (u ∉ C and v ∉ C)          // cạnh chưa được phủ
        C = C ∪ {u, v};
endfor;
```

Dùng mảng đánh dấu cho $C$ thì mỗi cạnh được kiểm tra trong $O(1)$: tổng cộng **$O(\lvert V \rvert + \lvert E \rvert)$**, tức là tuyến tính theo kích thước đồ thị.

#### Chứng minh tính đúng của lời giải

**Bất biến vòng lặp:** mọi cạnh đã bị xóa khỏi $E'$ đều có ít nhất một đầu mút thuộc $C$.
- **Khởi tạo:** chưa có cạnh nào bị xóa.
- **Duy trì:** các cạnh bị xóa ở một bước đều kề với $u$ hoặc $v$, mà cả $u$ và $v$ vừa được đưa vào $C$.
- **Kết thúc:** vòng lặp dừng khi $E' = \varnothing$, tức là mọi cạnh đều đã bị xóa, nên đều được phủ. Vậy $C$ là một phủ đỉnh.

#### Chứng minh hệ số xấp xỉ 2

Gọi $M$ là tập các cạnh được chọn qua các bước.
- Các cạnh trong $M$ đôi một không chung đỉnh: khi chọn $(u, v)$, mọi cạnh kề $u$ hoặc $v$ đều bị xóa nên không thể được chọn về sau. Vậy $M$ là một **matching**.
- **Bước 1 (cận dưới):** mọi phủ đỉnh, kể cả phủ tối ưu $C^*$, phải chứa ít nhất một đầu mút của mỗi cạnh trong $M$, và các đầu mút này khác nhau vì $M$ là matching. Do đó $\lvert C^* \rvert \ge \lvert M \rvert$.
- **Bước 2 (chặn nghiệm xấp xỉ):** thuật toán lấy cả hai đầu mút của mỗi cạnh trong $M$, nên $\lvert C \rvert = 2\lvert M \rvert$.
- **Bước 3 (kết luận):** $\lvert C \rvert = 2\lvert M \rvert \le 2\lvert C^* \rvert$, tức là $r = \dfrac{\lvert C \rvert}{\lvert C^* \rvert} \le 2$.
- **Bước 4 (ví dụ chặt):** đồ thị ở phần chạy tay cho $r = 2$. $\blacksquare$

Ví dụ này cho thấy cách vượt qua khó khăn ở slide 52: **không cần biết $C^*$, chỉ cần một cận dưới ($\lvert M \rvert$) cho nó.**

> **[Bổ sung] Thêm thông tin:** sau nhiều thập kỷ nghiên cứu, chưa ai tìm được thuật toán thời gian đa thức cho Vertex Cover với hệ số $2 - \varepsilon$ ($\varepsilon > 0$ là hằng số). Nếu giả thuyết Unique Games đúng thì điều đó là không thể. Thuật toán đơn giản ở trên gần như là tốt nhất có thể.

### 4.5. Các bài toán xấp xỉ khác

*(Slide 54)*

Thiết kế thuật toán xấp xỉ **phụ thuộc vào từng bài toán**; mỗi bài toán có cách xây dựng riêng. Ngoài Vertex Cover, slide nêu thêm hai bài toán dưới đây. *[Bổ sung: thuật toán và chứng minh tóm tắt do tôi thêm.]*

#### 4.5.1. Người du lịch (TSP) có bất đẳng thức tam giác: thuật toán 2-xấp xỉ

**Bài toán:** cho đồ thị đầy đủ với trọng số cạnh $w$ thỏa bất đẳng thức tam giác $w(u, v) \le w(u, x) + w(x, v)$. Tìm chu trình đi qua mỗi đỉnh đúng một lần có tổng trọng số nhỏ nhất.

```text
Approx_TSP(G, w) ≡
    T = MST(G, w);              // cây khung nhỏ nhất, ví dụ bằng Prim (tham lam)
    L = Preorder(T, r);         // thứ tự thăm đỉnh khi duyệt cây theo chiều sâu từ gốc r
    H = L + <r>;                // đi theo thứ tự L rồi quay về r
    return H;
End.
```

- **Thời gian:** Prim trên đồ thị đầy đủ $O(n^2)$, duyệt cây $O(n)$, tổng $O(n^2)$.
- **Cận dưới:** bỏ một cạnh khỏi chu trình tối ưu $H^*$ thì được một cây khung, nên $w(T) \le w(H^*)$.
- **Chặn nghiệm:** đi vòng quanh cây (mỗi cạnh đi hai lần) tốn $2w(T)$. Chu trình $H$ bỏ qua các đỉnh đã thăm, tức là thay một đoạn đường vòng bằng một cạnh nối thẳng; theo bất đẳng thức tam giác thì không dài hơn. Vậy $w(H) \le 2w(T) \le 2w(H^*)$.
- Đây là một ví dụ của lược đồ "nới lỏng – giải – sửa" (mục 4.2), và cho thấy **thuật toán xấp xỉ có thể dùng thuật toán tham lam (Prim) làm bước con**. Thuật toán Christofides cải tiến hệ số lên $1.5$.

#### 4.5.2. Cái túi 0/1 (Knapsack): thuật toán tham lam với hệ số 1/2

**Bài toán:** có $n$ đồ vật, vật $i$ có khối lượng $w_i$ và giá trị $v_i$; túi chứa được tối đa khối lượng $W$ (giả sử mỗi vật riêng lẻ đều vừa túi). Chọn tập đồ vật có tổng khối lượng $\le W$ và tổng giá trị lớn nhất. Đây là bài toán cực đại.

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

- **Thời gian:** $O(n\log n)$ do sắp xếp.
- **Vì sao phải so với vật có giá trị lớn nhất?** Phản ví dụ: hai vật $(w, v) = (1, 2)$ và $(W, W)$. Tham lam theo tỉ lệ lấy vật thứ nhất (tỉ lệ 2 so với 1), vật thứ hai không còn vừa, được giá trị 2, trong khi tối ưu là $W$. Khi $W$ lớn, kết quả tệ tùy ý.
- **Chặn nghiệm:** gọi $k$ là vật đầu tiên không vừa túi. Nghiệm tối ưu của **túi liên tục** (bài toán nới lỏng) là lấy trọn các vật $1..k-1$ và một phần vật $k$, nên
  $$OPT \le V_{\text{liên tục}} \le V(\{1..k-1\}) + v_k \le V(S) + v_{\max} \le 2\max\big(V(S),\ v_{\max}\big).$$
  Vậy nghiệm trả về có giá trị $\ge \tfrac{1}{2} OPT$, tức là hệ số chính xác $r \ge \tfrac12$.
- **Tốt hơn nữa:** Knapsack có **FPTAS**. Làm tròn giá trị các vật về bội số của $\varepsilon v_{\max}/n$ rồi giải bằng quy hoạch động, ta được nghiệm có giá trị $\ge (1 - \varepsilon) OPT$ trong thời gian $O(n^3/\varepsilon)$.

---

## Tổng kết

### Bảng so sánh bốn phương pháp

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

### Thông điệp chính

1. **Không có thuật toán "hoàn hảo" cho mọi bài toán.** Với bài toán khó hoặc dữ liệu không đầy đủ, ta phải chọn **nhượng bộ điều gì**.
2. **Thỏa hiệp phải có kiểm soát.** Mỗi phương pháp đi kèm một **thước đo** để biết mình mất bao nhiêu: chứng minh tối ưu, $CR$, xác suất, hệ số xấp xỉ. Cả bốn phương pháp đều trả lời cùng ba câu hỏi: thuật toán làm gì (lược đồ), chạy nhanh đến đâu (độ phức tạp), kết quả tốt đến đâu (chứng minh); chỉ có thước đo "tốt" là thay đổi.
3. **Các phương pháp có thể kết hợp với nhau.** Thuật toán xấp xỉ thường được thiết kế theo kiểu tham lam (Vertex Cover, Knapsack) hoặc dùng thuật toán tham lam làm bước con (Prim trong TSP); thuật toán online có thể dùng ngẫu nhiên hóa để cải thiện $CR$ (thuê hay mua: từ 1.9 xuống không quá $e/(e-1) \approx 1.58$).

### Một số câu hỏi có thể gặp khi trình bày

| Câu hỏi | Gợi ý trả lời |
|---|---|
| Khi nào tham lam cho kết quả tối ưu? | Khi bài toán có tính chất lựa chọn tham lam và cấu trúc con tối ưu; về mặt hình thức là khi bài toán có cấu trúc matroid/greedoid. |
| Vì sao trong bài thuê/mua lại xét trường hợp người chơi dừng ngay sau khi mua? | Nếu chơi ít hơn $t$ lần thì thuật toán tốn đúng bằng tối ưu; nếu chơi từ $t$ lần trở lên thì chi phí thuật toán cố định còn chi phí tối ưu không giảm. Tỉ lệ lớn nhất đạt khi dừng ngay sau khi mua (mục 2.4). |
| Chiến lược mua ở lần thứ 10 có phải là tốt nhất không? | Có, trong các thuật toán tất định: lập luận đối thủ ở mục 2.4 chứng minh mọi thuật toán tất định đều có $CR \ge 2 - r/B$. Thuật toán có dùng ngẫu nhiên thì làm tốt hơn được. |
| Bài thư ký: tại sao lại là $n/e$? | Cực đại hóa $P(t) \approx \frac{t}{n}\ln\frac{n}{t}$ cho $t/n = 1/e$. |
| Monte Carlo khác Las Vegas thế nào? | Monte Carlo: thời gian cố định, kết quả có thể sai. Las Vegas: kết quả luôn đúng, thời gian ngẫu nhiên. |
| "Kỳ vọng $O(n\log n)$" của QuickSort ngẫu nhiên khác "trung bình $O(n\log n)$" của QuickSort tất định thế nào? | Bản tất định chỉ nhanh khi **dữ liệu** ngẫu nhiên, vẫn có những dữ liệu cố định làm nó chậm. Bản ngẫu nhiên nhanh trong kỳ vọng với **mọi** dữ liệu, kể cả dãy đã sắp. |
| Vì sao Freivalds sai với xác suất không quá 1/2? | Cố định mọi $r_l$ khác $r_j$, thì chỉ có nhiều nhất một giá trị của $r_j \in \{0, 1\}$ làm dòng $i$ của $Dr$ bằng 0. |
| Không biết nghiệm tối ưu thì làm sao biết thuật toán xấp xỉ tốt? | So sánh với một cận dưới hoặc cận trên của nghiệm tối ưu (ví dụ cận matching trong Vertex Cover, cây khung nhỏ nhất trong TSP). |
| Vì sao thuật toán Vertex Cover lấy cả hai đầu mút? | Ta không biết đầu mút nào thuộc nghiệm tối ưu. Lấy cả hai thì chắc chắn trúng ít nhất một đỉnh của nghiệm tối ưu, nên số đỉnh thừa không quá gấp đôi. |
