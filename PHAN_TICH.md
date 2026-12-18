# Phân tích lỗi: dải Giá tốt

## 1. Chạy tay k = 3

Danh sách ban đầu (9 giá, chỉ số `0..8`):
`[259, 99, 149, 389, 129, 99, 459, 75, 199]`

| Lượt | `min_index` | List sau lượt |
|---|---|---|
| Ban đầu | — | `[259, 99, 149, 389, 129, 99, 459, 75, 199]` |
| Lượt 1 (`i = 0`) | `7` (giá `75`, đổi `prices[0]` ↔ `prices[7]`) | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` |
| Lượt 2 (`i = 1`) | `1` (giá `99`, điều kiện `<` nghiêm ngặt nên giữ vị trí `1`, đổi `prices[1]` ↔ `prices[1]`) | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` |
| Lượt 3 (`i = 2`) | `5` (giá `99`, đổi `prices[2]` ↔ `prices[5]`) | `[75, 99, 99, 389, 129, 149, 459, 259, 199]` |

**Vì sao kết quả `[75, 99, 99]` đúng mà trang shop vẫn bị lỗi?**
- Sau 3 lượt Selection sort, 3 phần tử nhỏ nhất đã được đưa về `prices[0..2]` theo thứ tự tăng dần nên `prices[:3]` trả về đúng `[75, 99, 99]`.
- Tuy nhiên, hàm thao tác hoán đổi **trực tiếp tại chỗ (in-place)** lên chính đối tượng `list` `prices` truyền vào. Vì trang shop vẫn tái sử dụng biến `prices` đó để hiển thị các món theo thứ tự đăng bán ban đầu, thứ tự sản phẩm trên toàn trang shop bị xáo trộn thành `[75, 99, 99, 389, 129, 149, 459, 259, 199]`.

## 2. Lỗi đổi list gốc

- **Dòng gây lỗi:** Dòng 9 của mã gốc:
  ```python
  prices[i], prices[min_index] = prices[min_index], prices[i]
  ```
  Dòng này gán/hoán đổi trực tiếp phần tử của tham số `prices` (tham chiếu tới list gốc của trang shop).
- **Cách sửa mà vẫn giữ đúng giải thuật:** Tạo một bản sao nông của list trước khi chạy Selection sort (`copied_prices = list(prices)`), rồi thực hiện mọi thao tác tìm `min_index` và hoán đổi trên `copied_prices`, cuối cùng trả về `copied_prices[:limit]`. Khi đó `prices` ban đầu được bảo toàn nguyên vẹn.

## 3. Lỗi với k âm

- Với `k = -2`: `range(-2)` là dãy rỗng nên vòng `for i in range(k):` chạy **0 lượt**.
- Sau vòng lặp, biểu thức `prices[:k]` trở thành `prices[:-2]`. Trong Python, chỉ số cắt âm `-2` nghĩa là **lấy từ đầu danh sách đến vị trí cách cuối 2 phần tử** (bỏ 2 phần tử cuối), **không phải** list rỗng.
  - Trên list 9 giá (đã bị hoán đổi ở lần gọi trước), `prices[:-2]` trả về 7 phần tử `[75, 99, 99, 389, 129, 149, 459]`, khiến dải Giá tốt vẫn hiện gần hết danh sách sản phẩm dù marketing muốn tắt.
- **Vì sao `k = 0` lại tình cờ đúng?**
  - Với `k = 0`, `range(0)` chạy **0 lượt** và lát cắt `prices[:0]` trả về đúng list rỗng `[]`, tình cờ trùng khớp với đặc tả tắt dải Giá tốt.
- **Cách sửa:** Kiểm tra điều kiện biên ngay đầu hàm: `if k <= 0 or not prices: return []`.

## 4. Lỗi khi k lớn hơn số món

- Với list 4 món `[120, 80, 95, 60]` (độ dài `n = 4`, chỉ số hợp lệ `0..3`) và `k = 10`:
  - Các lượt `i = 0, 1, 2, 3` chạy hợp lệ (`min_index` đều nằm trong `0..3`).
  - Sang **lượt thứ 5 (`i = 4`)**, `min_index` được gán bằng `4`, vòng lặp trong `range(5, 4)` không chạy, sau đó đến **dòng 9**:
    ```python
    prices[i], prices[min_index] = prices[min_index], prices[i]
    ```
    lệnh truy cập `prices[4]` vượt quá chỉ số lớn nhất (`3`) của list độ dài 4 → ném ra ngoại lệ `IndexError: list index out of range`, làm sập trang shop nhỏ.
- **Cách sửa:** Giới hạn số lượt chạy bằng `limit = min(k, len(copied_prices))` (chỉ chạy tối đa `n` lượt và trả về `copied_prices[:limit]`).

## 5. Số phép so sánh của k lượt

Sau khi sửa (với `n` là số món và chạy `limit = min(k, n)` lượt Selection sort):
- Lượt `i = 0`: so sánh `n - 1` lần.
- Lượt `i = 1`: so sánh `n - 2` lần.
- ...
- Lượt `i = k - 1`: so sánh `n - k` lần (khi `k <= n`).

Tổng số phép so sánh khi `k <= n`:
$$C(n, k) = (n - 1) + (n - 2) + \dots + (n - k) = \frac{k \cdot (2n - k - 1)}{2}$$
*(Nếu `k >= n`, số phép so sánh bão hòa ở $\frac{n(n - 1)}{2}$.)*

**Tính cho `n = 2.000`, `k = 5`:**
- Chạy `k = 5` lượt:
  $$1999 + 1998 + 1997 + 1996 + 1995 = \frac{5 \times (4000 - 5 - 1)}{2} = 9.985 \text{ phép so sánh.}$$
- Xếp cả list bằng Selection sort (`n - 1 = 1.999` lượt):
  $$\frac{2000 \times 1999}{2} = 1.999.000 \text{ phép so sánh.}$$
- **So sánh:** Chạy `k = 5` lượt thực hiện ít hơn khoảng **200,2 lần** (chỉ bằng **0,5%** lượng phép so sánh so với xếp toàn bộ danh sách).

## 6. Khi nào chạy k lượt

- **Nên chạy `k` lượt** khi `k` rất nhỏ so với `n` ($k \ll n$, chẳng hạn lấy 3–6 món rẻ nhất từ shop có hàng trăm hoặc hàng nghìn món). Khi đó độ phức tạp là $O(n \cdot k)$, gần tuyến tính $O(n)$, nhanh hơn rất nhiều so với xếp toàn bộ bằng Selection sort $O(n^2)$ (và thậm chí nhanh hơn $O(n \log n)$ khi $k < \log_2 n$).
- **Khi nào hai cách tốn như nhau?** Khi `k >= n - 1` (tức `k = n - 1` hoặc `k >= n`): số lượt chạy chạm mức tối đa của Selection sort toàn phần, cả hai đều tốn đúng $\frac{n(n - 1)}{2}$ phép so sánh (độ phức tạp $O(n^2)$).

## 7. Bộ nhớ phụ

- **Bộ nhớ phụ sau khi sửa:** $O(n)$, vì hàm tạo bản sao `copied_prices = list(prices)` có kích thước $n$ (và lát cắt kết quả độ dài tối đa $k \le n$) để không sửa list gốc.
- **Ý tưởng giữ list gốc mà không chép cả list:**
  - Duy trì một cấu trúc phụ kích thước tối đa `k` (ví dụ mảng nhỏ đã xếp tăng dần kích thước `k` hoặc **max-heap** kích thước `k`) chứa `k` giá nhỏ nhất tìm thấy tính đến hiện tại.
  - Duyệt qua `prices` ở chế độ chỉ đọc (không chỉnh sửa phần tử nào của `prices`): nếu chưa đủ `k` phần tử thì đưa vào; nếu đã đủ `k` phần tử và gặp giá nhỏ hơn phần tử lớn nhất đang giữ thì thay thế phần tử lớn nhất đó.
  - Bộ nhớ phụ giảm từ $O(n)$ xuống chỉ còn **$O(k)$**, rất tiết kiệm khi $n$ lớn và $k$ nhỏ.

## 8. Bộ dữ liệu thử

Tất cả các bộ dữ liệu dưới đây đã được kiểm chứng trực tiếp bằng `python3 gia_tot.py` và kiểm tra tính bất biến của list gốc (`prices` không đổi sau mỗi lần gọi):

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| List rỗng: `prices = []`, `k = 3` | `[]` (list gốc vẫn `[]`) | `[]` (list gốc vẫn `[]`) |
| Tắt dải Giá tốt (`k = 0`): `prices = [259, 99, 149]`, `k = 0` | `[]` (list gốc không đổi) | `[]` (list gốc không đổi) |
| Lỗi cấu hình `k` âm: `prices = [259, 99, 149, 75]`, `k = -2` | `[]` (list gốc không đổi) | `[]` (list gốc không đổi) |
| `k` lớn hơn số món: `prices = [120, 80, 95, 60]`, `k = 10` | `[60, 80, 95, 120]` (list gốc không đổi) | `[60, 80, 95, 120]` (list gốc không đổi) |
| Giá trùng nhau: `prices = [150, 99, 99, 75, 99, 200]`, `k = 4` | `[75, 99, 99, 99]` (list gốc không đổi) | `[75, 99, 99, 99]` (list gốc không đổi) |
