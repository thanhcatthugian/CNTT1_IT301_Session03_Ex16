# Phân tích và thiết kế: số cách chọn hộp quà

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `choose_count_v1(n, k)` | tổng số ô, số ô cần chọn |số tổ hợp $C_n^k$ | `k < 0` hoặc `k > n` trả về `0`; `k == 0` hoặc `k == n` trả về `1` |
| `choose_count_v2(n, k)` |tổng số ô, số ô cần chọn | `int`: số tổ hợp $C_n^k$, giống `choose_count_v1` | `k < 0` hoặc `k > n` trả về `0`; `k == 0` hoặc `k == n` (với `n >= 0`) trả về `1` |
| `prize_message(n, k)` | `n`: `int`, `k`: `int` | `str`: `"Có {result} cách chọn {k} ô trong {n} ô."` | `n <= 0` hoặc `k <= 0`: `"Dữ liệu trò chơi không hợp lệ."`; `k > n`: `"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."` |

## 2. Giải pháp 1

Ý tưởng:Tính trực tiếp tổ hợp theo công thức tích phân số tối giản $C_n^k = \frac{n \times (n-1) \times \dots \times (n-k+1)}{1 \times 2 \times \dots \times k}$. Áp dụng tính chất đối xứng $C_n^k = C_n^{n-k}$ để thu nhỏ $k = \min(k, n-k)$, giảm một nửa số lần lặp tối đa. Ở mỗi bước $i$, thực hiện nhân dồn rồi chia nguyên `// i` để giữ kết quả luôn là số nguyên chính xác, tránh sai số dấu phẩy động.

Minh họa trên ví dụ ở mục 1:
Có 10 cách chọn 2 ô trong 5 ô.
Mã giả:
```text
HÀM choose_count_v1(n, k):
    NẾU k < 0 HOẶC k > n THÌ TRẢ VỀ 0
    NẾU k == 0 HOẶC k == n THÌ TRẢ VỀ 1
    NẾU k > n - k THÌ k <- n - k
    res <- 1
    LẶP i TỪ 1 ĐẾN k:
        res <- (res * (n - i + 1)) CHIA_NGUYÊN i
    TRẢ VỀ res

Ba câu hỏi kiểm tra (nếu là đệ quy); độ sâu call stack lớn nhất:
độ sâu call stack lớn nhất: Không áp dụng vì giải pháp 1 cài đặt bằng vòng lặp tuyến tính. Độ sâu call stack tăng thêm là $O(1)$ (chỉ có 1 khung gọi hàm choose_count_v1).
## 3. Giải pháp 2

Ý tưởng:
Ý tưởng: Sử dụng Quy hoạch động (Dynamic Programming) dựa trên công thức truy hồi của Tam giác Pascal: $C_i^j = C_{i-1}^j + C_{i-1}^{j-1}$. Để tiết kiệm bộ nhớ thay vì lưu cả bảng 2 chiều kích thước $(n + 1) \times (k + 1)$, hàm nén xuống chỉ dùng một mảng 1 chiều `dp` gồm $\min(k, n - k) + 1$ phần tử (tận dụng tính đối xứng $C_n^k = C_n^{n-k}$). Ở mỗi bước lặp $i$ (từ $1$ đến $n$), vòng lặp trong duyệt chỉ số $j$ ngược từ phải sang trái ($\min(i, k)$ về $1$) để cập nhật giá trị hàng hiện tại dựa trên dữ liệu hàng trước đó mà không làm ghi đè giá trị chưa tính.

Minh họa trên ví dụ ở mục 1: Với `n = 5, k = 2` (ta có `2 <= 5 - 2` nên giữ nguyên `k = 2`), khởi tạo `dp = [1, 0, 0]`:
* `i = 1`: `j` chạy `1` $\rightarrow$ `dp[1] = dp[1] + dp[0] = 0 + 1 = 1` $\implies$ `dp = [1, 1, 0]`
* `i = 2`: `j` chạy `2, 1` $\rightarrow$ `dp[2] = 0 + 1 = 1`, `dp[1] = 1 + 1 = 2` $\implies$ `dp = [1, 2, 1]`
* `i = 3`: `j` chạy `2, 1` $\rightarrow$ `dp[2] = 1 + 2 = 3`, `dp[1] = 2 + 1 = 3` $\implies$ `dp = [1, 3, 3]`
* `i = 4`: `j` chạy `2, 1` $\rightarrow$ `dp[2] = 3 + 3 = 6`, `dp[1] = 3 + 1 = 4` $\implies$ `dp = [1, 4, 6]`
* `i = 5`: `j` chạy `2, 1` $\rightarrow$ `dp[2] = 6 + 4 = 10`, `dp[1] = 4 + 1 = 5` $\implies$ `dp = [1, 5, 10]`
* Kết thúc vòng lặp, trả về `dp[2] = 10`.

Mã giả:
```text
HÀM choose_count_v2(n, k):
    NẾU k < 0 HOẶC k > n THÌ
        TRẢ VỀ 0
    NẾU k == 0 HOẶC k == n THÌ
        TRẢ VỀ 1
    NẾU k > n - k THÌ
        k <- n - k

    TẠO MẢNG dp CÓ (k + 1) PHẦN TỬ, GÁN TẤT CẢ BẰNG 0
    dp[0] <- 1

    LẶP i TỪ 1 ĐẾN n:
        LẶP j GIẢM DẦN TỪ min(i, k) VỀ 1:
            dp[j] <- dp[j] + dp[j - 1]

    TRẢ VỀ dp[k]
Ba câu hỏi kiểm tra (nếu là đệ quy); độ sâu call stack lớn nhất:
Không áp dụng ba câu hỏi kiểm tra đệ quy vì giải pháp 2 được cài đặt theo hướng khử đệ quy (quy hoạch động bottom-up bằng hai vòng lặp lồng nhau). Độ sâu call stack tăng thêm là $O(1)$ (chỉ phát sinh đúng 1 khung gọi hàm choose_count_v2)
## 4. Đo thời gian và số lời gọi

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số lời gọi GP1 | Số lời gọi GP2 |
|---|---|---|---|---|
| (40, 20)| ~0.0115| ~0.1680| 1| 1|
| (60, 30)| ~0.0182| ~0.3650| 1| 1|
| (200, 100)| ~0.0740| ~3.9200| 1| 1|


Phiên bản Python và máy đo:
Python: 3.11
Máy: Win 10 
## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | $O(\min(k, n - k))$| $O(n \cdot \min(k, n - k))$|
| Bộ nhớ phụ, kể cả call stack (Big-O) | $O(1)$| $O(\min(k, n - k))$|
| Kết quả đo | Nhanh hơn| Chậm hơn nhiều do phải duyệt qua toàn bộ $n$ hàng của tam giác Pascal|
| Dễ đọc, dễ bảo trì | Ngắn gọn, trực diện theo công thức toán học| Cần hiểu kỹ quy tắc cập nhật ngược mảng 1 chiều để tránh ghi đè dữ liệu|
| Phù hợp với bối cảnh | Phù hợp| Chỉ phù hợp khi cần sinh toàn bộ hàng hệ số nhị thức hoặc môi trường cấm phép chia|

Giải pháp được chọn và lý do: Chọn Giải pháp 1 làm giải pháp chính trong prize_message(n, k) vì đạt độ phức tạp tối ưu cả về thời gian $O(\min(k, n-k))$ lẫn bộ nhớ phụ trợ $O(1)$, không tốn mảng trung gian và phản hồi gần như tức thì kể cả với các giá trị lớn.
## 6. Chạy tay

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Khởi tạo| k = 2 (giữ nguyên vì 2 <= 3), res = 1| k = 2, dp = [1, 0, 0]|
| Bước 1| i = 1: res = 1 * 5 // 1 = 5| i = 1, j = 1: dp[1] = 0 + 1 = 1 $\rightarrow$ dp = [1, 1, 0]|
| Bước 2| i = 2: res = 5 * 4 // 2 = 10| i = 2, j = 2, 1: dp[2] = 1, dp[1] = 2 $\rightarrow$ dp = [1, 2, 1]|
| Bước 3| Kết thúc vòng lặp, trả về 10| i = 3, j = 2, 1: dp[2] = 3, dp[1] = 3 $\rightarrow$ dp = [1, 3, 3]|
| Bước 4| | i = 4, j = 2, 1: dp[2] = 6, dp[1] = 4 $\rightarrow$ dp = [1, 4, 6]|
| Bước 5| | i = 5, j = 2, 1: dp[2] = 10, dp[1] = 5 $\rightarrow$ dp = [1, 5, 10], trả về 10|


Bài toán con bị tính lặp lại; tổng số lời gọi:
Cả hai giải pháp đều cài đặt theo hướng khử đệ quy (vòng lặp tuyến tính ở GP1 và quy hoạch động bottom-up ở GP2) nên không có bài toán con nào bị tính lặp lại trong một lần thực thi. Tổng số lời gọi hàm cho mỗi truy vấn choose_count_v1(n, k) hoặc choose_count_v2(n, k) luôn là 1 lời gọi duy nhất